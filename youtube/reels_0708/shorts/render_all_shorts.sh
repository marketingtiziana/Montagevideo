#!/bin/bash
# Rend les shorts (2 en parallèle). usage : bash render_all_shorts.sh [--final]
cd "$(dirname "$0")"
MODE=${1:-}
echo reel_01 reel_02 reel_03 reel_04 reel_05 reel_06 reel_07 reel_08 reel_09 reel_10 reel_11 | tr ' ' '\n' | xargs -P 2 -I{} bash -c "python3 engine.py {} $MODE > build/{}.log 2>&1 && echo DONE {} || echo FAILED {}"
echo ALLDONE
