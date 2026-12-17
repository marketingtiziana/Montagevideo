#!/bin/bash
# Rendu final de la vidéo « Comptes à l'étranger : ce que voit vraiment le fisc » (même chaîne que youtube/llc).
# Pré-requis déjà produits : build/lines.json + build/media/voice_proc.wav (tts.py --voice kael), words_flat.json (align_words.py).
# usage : bash render.sh            (≈ même durée de calcul que la LLC : graphismes 3 en parallèle puis compositing image par image)
set -e
cd "$(dirname "$0")"
OUT=Fynovates_comptes_bancaires_1080p.mp4
[ -s build/media/$OUT ] && [ "$1" != "--force" ] && { echo "déjà rendu : build/media/$OUT"; exit 0; }
for f in build/lines.json build/media/voice_proc.wav words_flat.json; do [ -s "$f" ] || { echo "manque $f : lancer d'abord python3 tts.py --voice kael puis align_words.py"; exit 1; }; done
# 1. pages HTML des graphismes + manifeste
python3 gfx.py > build/gfx.log 2>&1; head -1 build/gfx.log
# 2. séquences PNG (3 en parallèle), puis repères de chapitre (image fixe)
nice bash render_all.sh > build/render.log 2>&1
for d in build/gfx/hud_*; do node assets/render.js $d/index.html $d 0.04 25 > /dev/null 2>&1; done
if grep -q FAILED build/render.log; then grep FAILED build/render.log; exit 1; fi
echo "graphismes rendus : $(grep -c '^rendered' build/render.log)"
# 3. son : voix + nappe calme + bruitages, -14 LUFS
python3 mix.py 2>&1 | tail -1
# 4. sous-titres (texte du script, temps mot à mot) -> build/sous-titres_FR.srt + build/subs.ass
python3 subs.py 2>&1 | head -1
cp build/sous-titres_FR.srt livrables/Fynovates_comptes_bancaires_sous-titres_FR.srt
# 5. compositing image par image (plateau navy + graphismes + caméra virtuelle + HUD + sous-titres incrustés) + encodage
nice python3 composite.py --out build/media/$OUT > build/final.log 2>&1
tail -1 build/final.log
ffprobe -v error -show_entries format=duration -of csv=p=0 build/media/$OUT
echo "RENDU_OK build/media/$OUT"
