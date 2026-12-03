#!/bin/bash
# usage: avfix.sh in.mp4  -> avance le son de 25 ms (latence du traitement voix), image copiée
set -e
in="$1"; tmp="${in%.mp4}.avfix.mp4"
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
nice -n 5 ffmpeg -nostdin -v error -y -i "$in" -map 0:v -map 0:a -c:v copy -af "atrim=start=0.025,asetpts=PTS-STARTPTS,apad" -c:a aac -b:a 320k -t "$d" -movflags +faststart "$tmp"
mv "$tmp" "$in"; echo "OK $in"
