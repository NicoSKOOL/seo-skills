#!/usr/bin/env python3
"""Master the first audio track of a local MP4 and copy its video streams."""

import argparse
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


TARGET_I = -14.0
MAX_TP = -1.0
TARGET_LRA = 11.0
LOUDNESS_TOLERANCE = 0.2
STEREO = "aformat=channel_layouts=stereo,aresample=48000:async=1"
METER_FIELDS = {
    "integrated_lufs": "input_i",
    "true_peak_dbtp": "input_tp",
    "lra_lu": "input_lra",
}


def ffmpeg(input_path, args):
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostdin", "-nostats", "-i", str(input_path), *args],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
        text=True,
    )
    if result.returncode:
        raise ValueError(f"FFmpeg failed:\n{result.stderr.strip()}")
    return result.stderr


def measure(input_path, peak_target):
    target = f"I={TARGET_I}:TP={peak_target}:LRA={TARGET_LRA}"
    log = ffmpeg(input_path, [
        "-map", "0:a:0", "-af", f"{STEREO},loudnorm={target}:print_format=json",
        "-f", "null", "-",
    ])
    match = re.search(r'\{\s*"input_i"[^{}]*\}', log)
    if not match:
        raise ValueError("FFmpeg did not return loudnorm measurements.")
    stats = {key: float(value) for key, value in json.loads(match[0]).items()
             if key.startswith("input_") or key == "target_offset"}
    if not all(math.isfinite(value) for value in stats.values()):
        raise ValueError("The audio has no measurable program loudness.")
    return stats


def render(input_path, output_path, peak_target, stats):
    loudnorm = (
        f"loudnorm=I={TARGET_I}:TP={peak_target}:LRA={TARGET_LRA}"
        f":measured_I={stats['input_i']}:measured_TP={stats['input_tp']}"
        f":measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}"
        f":offset={stats['target_offset']}:linear=true"
    )
    # Keep the start offset but clock the mastered audio by sample count.
    # Loudnorm can introduce a timestamp gap when flushing its last blocks.
    continuous_audio = "aresample=48000,asetpts=N/SR/TB+STARTPTS"
    ffmpeg(input_path, [
        "-map", "0:v", "-map", "0:a:0", "-c:v", "copy",
        "-af", f"{STEREO},{loudnorm},{continuous_audio}", "-c:a", "aac",
        "-b:a", "320k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", "-y", str(output_path),
    ])


def master(input_path, output_path):
    if input_path.suffix.lower() != ".mp4" or not input_path.is_file():
        raise ValueError("Input must be an existing local MP4.")
    if output_path.suffix.lower() != ".mp4":
        raise ValueError("Output must have an .mp4 extension.")
    report_path = output_path.with_suffix(".json")
    for path in (output_path, report_path):
        if path.exists() or path.is_symlink():
            raise FileExistsError(f"Refusing to overwrite {path}")

    # AAC can raise the decoded true peak above the limiter setting.
    peak_target = MAX_TP - 0.4
    with tempfile.TemporaryDirectory(prefix=".master-audio-", dir=output_path.parent) as work:
        staged_video = Path(work) / "output.mp4"
        staged_report = Path(work) / "output.json"
        for attempt in range(1, 4):
            before = measure(input_path, peak_target)
            render(input_path, staged_video, peak_target, before)
            after = measure(staged_video, peak_target)
            if after["input_tp"] <= MAX_TP:
                break
            peak_target -= round(after["input_tp"] - MAX_TP + 0.2, 2)
        if (after["input_tp"] > MAX_TP
                or abs(after["input_i"] - TARGET_I) > LOUDNESS_TOLERANCE):
            raise ValueError(
                f"Encoded audio missed target ({after['input_i']:.2f} LUFS, "
                f"{after['input_tp']:.2f} dBTP). No output was saved."
            )

        report = {
            "input": str(input_path),
            "output": str(output_path),
            "target_integrated_lufs": TARGET_I,
            "integrated_tolerance_lu": LOUDNESS_TOLERANCE,
            "max_true_peak_dbtp": MAX_TP,
            "audio_encoder_target_bps": 320000,
            "filter_true_peak_dbtp": round(peak_target, 2),
            "encoding_attempts": attempt,
            "before": {name: before[key] for name, key in METER_FIELDS.items()},
            "after": {name: after[key] for name, key in METER_FIELDS.items()},
        }
        staged_report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        # Publish complete files without replacing a destination created mid-run.
        os.link(staged_report, report_path)
        try:
            os.link(staged_video, output_path)
        except OSError:
            report_path.unlink()
            raise
    return report_path, report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Source MP4")
    parser.add_argument("-o", "--output", type=Path, help="Output MP4 (default: INPUT_mastered.mp4)")
    args = parser.parse_args()
    input_path = args.input.absolute()
    output_path = (args.output or input_path.with_stem(f"{input_path.stem}_mastered")).absolute()
    try:
        report_path, report = master(input_path, output_path)
    except (OSError, ValueError) as error:
        parser.exit(1, f"master_audio: {error}\n")

    for phase in ("before", "after"):
        stats = report[phase]
        print(f"{phase.title():6} {stats['integrated_lufs']:6.2f} LUFS, "
              f"{stats['true_peak_dbtp']:5.2f} dBTP, LRA {stats['lra_lu']:.2f} LU")
    print(f"Video: {output_path}\nReport: {report_path}")


if __name__ == "__main__":
    main()
