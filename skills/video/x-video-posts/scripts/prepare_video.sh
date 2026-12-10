#!/bin/bash
# Usage: prepare_video.sh <youtube_id> [out_root]
# Downloads one of YOUR OWN published YouTube videos, converts it for X (H.264, under 500 MB)
# and transcribes it with Whisper.
# out_root defaults to ./x_posts/videos (relative to where you run it).
# Needs: yt-dlp, ffmpeg/ffprobe, openai-whisper (the `whisper` command).
set -euo pipefail
ID="$1"; ROOT="${2:-./x_posts/videos}"
D="$ROOT/$ID"; mkdir -p "$D"; cd "$D"
if [ ! -f x.mp4 ]; then
  yt-dlp -q --no-warnings -f "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[ext=mp4]" --merge-output-format mp4 -o src.mp4 "https://www.youtube.com/watch?v=$ID"
  DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 src.mp4 | cut -d. -f1)
  # target ~450 MB max: video kbps = 450*8192/dur - 128, capped at 5000
  VK=$(( 450*8192/DUR - 128 )); [ $VK -gt 5000 ] && VK=5000
  ffmpeg -v error -y -i src.mp4 -c:v libx264 -preset medium -b:v ${VK}k -maxrate ${VK}k -bufsize $((VK*2))k -pix_fmt yuv420p -r 30 -c:a aac -b:a 128k -movflags +faststart x.mp4
  rm -f src.mp4
fi
if [ ! -f transcript.txt ]; then
  ffmpeg -v error -y -i x.mp4 -ar 16000 -ac 1 audio.wav
  whisper audio.wav --model base.en --language en --output_format txt --output_dir . --fp16 False >/dev/null 2>&1
  mv audio.txt transcript.txt; rm -f audio.wav
fi
echo "$ID $(du -m x.mp4 | cut -f1)MB $(wc -w < transcript.txt) words"
