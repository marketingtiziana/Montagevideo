#!/bin/bash
# Rend les shorts (2 en parallèle). usage : bash render_all_shorts.sh [--final]
cd "$(dirname "$0")"
MODE=${1:-}
echo short_01 short_02 short_03 short_04 short_05 short_06 short_07 short_08 short_09 short_10 short_11 | tr ' ' '\n' | xargs -P 2 -I{} bash -c "python3 engine.py {} $MODE > build/{}.log 2>&1 && echo DONE {} || echo FAILED {}"
echo ALLDONE
