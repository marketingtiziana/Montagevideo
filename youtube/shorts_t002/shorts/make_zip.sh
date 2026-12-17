#!/bin/bash
# Construit output/Shorts_T002_x11.zip (vidéos + .srt + LISEZMOI.txt)
cd "$(dirname "$0")/output"
T=(
"short_01|25 000 \$ sans facture"
"short_02|Une pénalité automatique"
"short_03|Le piège à deux fronts"
"short_04|L'histoire de Marc"
"short_05|Le mauvais instrument de mesure"
"short_06|La transaction qui déclenche tout"
"short_07|Croire avoir déclaré"
"short_08|Marc et la cause raisonnable"
"short_09|Moins cher ailleurs ?"
"short_10|Pas de CRS, pas de risque ?"
"short_11|Est-ce légal ?")
{
echo "11 Shorts extraits du rush T002 « 25 000 \$ sans facture » · 1080x1920, sous-titres incrustés + .srt"
for x in "${T[@]}"; do id=${x%%|*}; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 shorts/$id.mp4); printf "%s  %s (%d:%02d)\n" "$id" "${x#*|}" $(( ${d%.*} / 60 )) $(( ${d%.*} % 60 )); done
cat <<'TXT'
Fin de chaque short : « Commentez DIAGNOSTIC pour recevoir votre diagnostic gratuit · le lien arrive en message privé ».

Coupé au montage (non sourcé ou inexact) :
- « 25 000 $ … par mois » : la règle est 25 000 $ par période de 30 jours, passé 90 jours après la notification de l'IRS (texte à l'écran corrigé)
- « le dossier peut tripler par trimestre » (invérifiable)
- « vos processeurs de paiement (Stripe, PayPal) transmettent vos flux » (invérifiable)
- « 9 entrepreneurs sur 10… » (aucune source)
- « une signature électronique est rejetée / réputée non déposée » et ses rappels (aucune règle trouvée)
- « toutes les LLC, même inactives, réalisent une transaction déclarable » (généralisation ; on garde « presque certainement » pour les frais payés depuis le compte perso)
Gardé avec nuance : majoration « qui peut atteindre 80 % » ; cause raisonnable « dans les bons cas, jamais automatique » ; convention France–États-Unis « en principe » ; « CPA agréé » (sans « par l'IRS »).
À confirmer avec la cliente : l'histoire de Marc (cas réel anonymisé ou illustratif ?). Le fil de forum à l'écran est marqué « illustration ».
Silences et reprises coupés ; chaque short a été retranscrit après rendu pour vérifier qu'il ne reste ni trou ni répétition.
Sources : irs.gov (Instructions for Form 5472, Treas. Reg. §1.6038A, PTIN, Ghost preparers, IRM 20.1.9) ; service-public.gouv.fr (formulaire 3916) ; art. 1728 CGI ; convention fiscale France–États-Unis (art. 5 et 7). Détail : VERIFICATIONS.md.
Contenu informatif, ne constitue pas un conseil fiscal personnalisé.
TXT
} > LISEZMOI.txt
cp ../../livrables/VERIFICATIONS.md . 2>/dev/null
rm -f Shorts_T002_x11.zip
zip -q -0 Shorts_T002_x11.zip LISEZMOI.txt VERIFICATIONS.md shorts/*.mp4 subtitles/*.srt
ls -la Shorts_T002_x11.zip
