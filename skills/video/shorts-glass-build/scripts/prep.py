#!/usr/bin/env python3
"""Prep a Tella camera track for a Glass Canvas short.

  python3 prep.py scan <project_dir>            crop + transcribe + list retake candidates
  python3 prep.py cut  <project_dir> A-B [C-D]  remove ranges (seconds, original timeline), write cam.mp4 + voice.mp3

Expects <project_dir>/src/camera.mp4 (Tella export, granularity: tracks).
Writes src/cam.wav, src/cam.json (whisper words), src/crop.txt, then on cut: hf/assets/cam.mp4, hf/assets/voice.mp3, src/cuts.json.
"""
import json, os, re, subprocess, sys

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

def crop_of(src):
    # phone footage is pillarboxed inside 1920x1080: find the picture box
    out = sh(f'ffmpeg -ss 2 -t 4 -i "{src}" -vf cropdetect=24:2:0 -f null - 2>&1').stdout + sh(f'ffmpeg -ss 2 -t 4 -i "{src}" -vf cropdetect=24:2:0 -f null - 2>&1').stderr
    found = re.findall(r'crop=(\d+:\d+:\d+:\d+)', out)
    if not found:
        sys.exit("cropdetect found no picture box: check src/camera.mp4 and write src/crop.txt (w:h:x:y) by hand")
    w, h = map(int, found[-1].split(":")[:2])
    if w / h > 0.7:
        print(f"WARNING: picture is {w}x{h}, not a pillarboxed phone shot. The face window is 536x400 with object-fit cover, so a landscape webcam works, but check the framing in the snapshots.")
    return found[-1]

def scan(p):
    src = os.path.join(p, "src", "camera.mp4")
    crop = crop_of(src)
    open(os.path.join(p, "src", "crop.txt"), "w").write(crop)
    wav = os.path.join(p, "src", "cam.wav")
    sh(f'ffmpeg -v error -y -i "{src}" -ar 16000 -ac 1 "{wav}"')
    r = sh(f'whisper "{wav}" --model small.en --word_timestamps True --output_format json --output_dir "{os.path.join(p, "src")}"')
    if r.returncode:
        sys.exit("whisper failed: " + r.stderr[-400:])
    words = [(w["start"], w["end"], w["word"].strip()) for s in json.load(open(os.path.join(p, "src", "cam.json")))["segments"] for w in s["words"]]
    print(f"crop {crop}, {len(words)} words, {words[-1][1]:.2f}s spoken")
    # retake candidates: a 2-4 word phrase said twice within 8 s, or a long pause mid-sentence
    toks = [re.sub(r"[^a-z0-9']", "", w[2].lower()) for w in words]
    seen = set()
    for n in (4, 3, 2):
        for i in range(len(toks) - n):
            for j in range(i + 1, len(toks) - n + 1):
                if words[j][0] - words[i][0] > (4 if n >= 3 else 1.5): break
                if toks[i:i+n] == toks[j:j+n] and (i, n) not in seen and all(toks[i:i+n]):
                    seen.add((i, n))
                    print(f"  REPEAT '{' '.join(toks[i:i+n])}' at {words[i][0]:.2f} and {words[j][0]:.2f}  -> likely cut {words[i][0]-.02:.2f}-{words[j][0]-.02:.2f}")
    # a retake whisper merged leaves traces: a zero-length word, a low-confidence word, a short word stretched over ~1 s
    raw = [w for s in json.load(open(os.path.join(p, "src", "cam.json")))["segments"] for w in s["words"]]
    for w in raw:
        d = w["end"] - w["start"]; t = w["word"].strip()
        why = [x for x, c in (("zero-length", d < 0.01), ("low confidence", w.get("probability", 1) < 0.5), ("stretched", d > 0.9 and len(t) <= 5)) if c]
        if why:
            print(f"  ODD '{t}' {w['start']:.2f}-{w['end']:.2f} ({', '.join(why)}): listen / check RMS here for a doubled phrase")
    for a, b in zip(words, words[1:]):
        if b[0] - a[1] > 0.9:
            print(f"  PAUSE {a[1]:.2f}-{b[0]:.2f} after '{a[2]}'")
    print("Whisper can merge a retake into one word run: if a phrase sounds doubled but no REPEAT shows, check the audio level around it:")
    print("  ffmpeg -i src/cam.wav -ss T -t 2 -af astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level -f null - 2>&1 | grep RMS")

def cut(p, ranges):
    src = os.path.join(p, "src", "camera.mp4")
    crop = open(os.path.join(p, "src", "crop.txt")).read().strip()
    dur = float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{src}"').stdout)
    rm = sorted(tuple(map(float, r.split("-"))) for r in ranges)
    keep, t = [], 0.0
    for a, b in rm:
        if a > t: keep.append((t, a))
        t = b
    if t < dur: keep.append((t, dur))
    os.makedirs(os.path.join(p, "hf", "assets"), exist_ok=True)
    out = os.path.join(p, "hf", "assets", "cam.mp4")
    parts = "".join(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,crop={crop}[v{i}];[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(keep))
    fc = parts + "".join(f"[v{i}][a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=1:a=1[v][a]"
    r = sh(f'ffmpeg -v error -y -i "{src}" -filter_complex "{fc}" -map "[v]" -map "[a]" -r 30 -c:v libx264 -crf 18 -preset medium -c:a aac "{out}"')
    if r.returncode: sys.exit(r.stderr[-600:])
    sh(f'ffmpeg -v error -y -i "{out}" -vn -c:a libmp3lame -q:a 2 "{os.path.join(p, "hf", "assets", "voice.mp3")}"')
    json.dump({"removed": rm, "kept": keep}, open(os.path.join(p, "src", "cuts.json"), "w"))
    nd = float(sh(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{out}"').stdout)
    print(f"cam.mp4 {nd:.3f}s ({round(nd*30)} frames). Word times after a cut shift left by the removed length (see src/cuts.json).")

if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    {"scan": lambda: scan(sys.argv[2]), "cut": lambda: cut(sys.argv[2], sys.argv[3:])}[sys.argv[1]]()
