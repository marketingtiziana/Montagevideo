#!/bin/bash
cd "$(dirname "$0")"
for id in ${IDS:-$(python3 -c "import manifest;print(' '.join(s['id'] for s in manifest.SHORTS))")}; do
  st="cam,cards,audio,subs,compose"; [ -s build/$id/cam.mp4 ] && [ -z "$FORCE_CAM" ] && st="cards,audio,subs,compose"
  python3 engine.py $id --stage $st > build/$id.log 2>&1 && echo "DONE $id" || echo "FAIL $id"
  for c in build/$id/card0*; do [ -d "$c" ] && cp "$(ls "$c"/f*.png | tail -1)" "build/$id/last_$(basename $c).png"; done
  rm -rf build/$id/card0* build/$id/hook      # images intermédiaires (place disque)
done
echo ALLDONE
