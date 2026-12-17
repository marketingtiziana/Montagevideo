#!/bin/bash
# Construit output/Reels_0708_x11.zip (vidéos + .srt + LISEZMOI.txt)
cd "$(dirname "$0")/output"
{
echo "11 réels extraits du rush 08/07 · 1080x1920, sous-titres incrustés + .srt"
python3 - <<'PY'
import sys, subprocess
sys.path.insert(0, '..')
import manifest
for r in manifest.SHORTS:
    d = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f"shorts/{r['id']}.mp4"]))
    v, k, s = r['cta']
    print(f"{r['id']}  {r['topic']} ({int(d)//60}:{int(d)%60:02d}) · fin : {v} « {k} » {s}")
PY
cat <<'TXT'

Coupé au montage (non sourcé, inexact ou trop catégorique) :
- les « Réel n° X » prononcés (numérotation décalée à partir du R4)
- R1 : « en 30 minutes » et « comme si elle avait toujours été française » (création UK : l'écran indique « en général sous 24 h, Companies House »)
- R3 : passages non vérifiables sur les pays « sans impôt » pour les joueurs (la Suisse est présentée hors UE, sans promesse fiscale)
- R5 : « depuis l'Irlande » (taux de TVA cité à l'écran : 23 %, Irlande/Portugal)
- R7 : « le fisc se fiche de l'origine de l'argent » (faux)
- R8 : « 90 % », « à 30 % », « T'avais prévu 30 % », « c'est le fruit d'un investissement » (le PFU affiché est de 31,4 %)
- R9 : « dès le premier euro, c'est une activité professionnelle » (trop catégorique)
- R10 : « dès la première revente » (le seuil DAC7 affiché : 30 ventes ou 2 000 €, plateformes déclarantes depuis 2023)
- R11 : « ta TVA explose », « 20 TVA »
Gardé avec nuance à l'écran : contrôle « 3 à 10 ans, majoration jusqu'à 80 % » ; seuil TVA UE de 10 000 € ; mandat loi Sapin pour les cadeaux de marques ; donation entre non-parents taxée à 60 % ; présent d'usage (occasion précise, montant proportionné).
À confirmer avec la cliente :
- R7 (sugar dating) : sujet sensible, risque pénal et réputationnel. À valider avant publication.
- les anecdotes clients citées sont-elles réelles (anonymisées) ?
- le diagnostic est-il gratuit ou payant ?
Silences, bégaiements et reprises coupés. Chaque réel a été retranscrit après rendu pour vérifier qu'il ne reste ni trou ni répétition.
Contenu informatif, ne constitue pas un conseil fiscal personnalisé.
TXT
} > LISEZMOI.txt
rm -f Reels_0708_x11.zip
zip -q -0 Reels_0708_x11.zip LISEZMOI.txt shorts/*.mp4 subtitles/*.srt
ls -la Reels_0708_x11.zip
