# Mix, rendu final et assemblage des shorts du 25/12/2026. Usage : bash render13.sh <clé ...>
set -e
for k in "$@"; do
cd /home/user/a3; python3 mix3.py $k
cd /home/user/a3/p_$k; higgsedit render . --out renders/$k.mp4 --quality final --bitrate 8M > render.log 2>&1
ffmpeg -nostdin -v error -y -i renders/$k.mp4 -i /home/user/a3/mix_$k.wav -map 0:v -map 1:a -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest /home/user/a3/final_$k.mp4
echo "$k ok $(ffprobe -v error -show_entries format=duration -of csv=p=0 /home/user/a3/final_$k.mp4)"
done
