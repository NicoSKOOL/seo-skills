#!/bin/bash
# side by side: reference | old edit | new Glass edit (voice from new)
REF=${REF:?set REF=/path/to/reference.mp4 (optional comparison)}
OLD=${OLD:-src/old_edit.mp4}
NEW=${1:?usage: REF=ref.mp4 bash sbs.sh out/<new>.mp4}
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$NEW")
ffmpeg -y -v error -i "$REF" -i "$OLD" -i "$NEW" -filter_complex "\
[0:v]scale=540:960,fps=30,tpad=stop_mode=clone:stop_duration=30,drawtext=text='REFERENCE':x=20:y=20:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=8[a];\
[1:v]scale=540:960,fps=30,drawtext=text='OLD EDIT':x=20:y=20:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=8[b];\
[2:v]scale=540:960,fps=30,drawtext=text='NEW GLASS':x=20:y=20:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=8[c];\
[a][b][c]hstack=inputs=3,format=yuv420p[v]" -map "[v]" -map 2:a -t "$DUR" -c:v libx264 -crf 22 -preset veryfast -c:a aac out/side_by_side.mp4
