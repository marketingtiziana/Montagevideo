#!/bin/bash
cd "$(dirname "$0")"
for id in ${IDS:-$(python3 -c "import manifest;print(' '.join(s['id'] for s in manifest.SHORTS))")}; do
  python3 engine.py $id > build/$id.log 2>&1 && echo "DONE $id" || echo "FAIL $id"
  rm -rf build/$id/card0* build/$id/hook      # images intermédiaires (place disque)
done
echo ALLDONE
