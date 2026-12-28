#!/bin/bash
# Recalcule le mix audio (voix + fond sonore) et le remplace dans le short déjà rendu, sans re-rendre l'image.
cd "$(dirname "$0")"
for id in "$@"; do
  python3 engine.py $id --stage audio > build/${id}_audio.log 2>&1 || { echo "FAIL $id"; continue; }
  f=output/shorts/$id.mp4
  ffmpeg -nostdin -v error -y -i $f -i build/$id/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest build/$id/remux.mp4 && mv build/$id/remux.mp4 $f && echo "REMUX $id"
done
