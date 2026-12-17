#!/bin/bash
# Rend les shorts (2 en parallèle). usage : bash render_all_shorts.sh [--final]
cd "$(dirname "$0")"
MODE=${1:-}
echo $(cat ids.txt) | tr ' ' '\n' | xargs -P 2 -I{} bash -c "python3 engine.py {} $MODE > build/{}.log 2>&1 && echo DONE {} || echo FAILED {}"
echo ALLDONE
