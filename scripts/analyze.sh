#!/usr/bin/env bash
# Pemakaian: scripts/analyze.sh video.mp4 [folder_keluar]
# Menampilkan info video, jeda sunyi, dan membuat lembar cuplikan frame (sheet.jpg).
set -euo pipefail
f="$1"; out="${2:-./analisis}"; mkdir -p "$out"
ffprobe -v error -show_entries format=duration,size:stream=codec_type,width,height,r_frame_rate -of compact "$f"
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
ffmpeg -v error -y -i "$f" -vf "fps=30/$d,scale=360:-1,tile=5x6" -frames:v 1 "$out/sheet.jpg"
ffmpeg -i "$f" -vn -af silencedetect=n=-30dB:d=0.4 -f null - 2>&1 | grep silence_ || true
echo "Lembar cuplikan: $out/sheet.jpg"
