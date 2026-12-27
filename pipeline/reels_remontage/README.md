# Remontage des réels facecam 2 à 16

Repart des rushs du dossier Drive « RÉELS FACECAM » (un sujet par fichier, 1080p) et les
monte autrement que les versions existantes : accroche déplacée, ordre revu, 23 à 42 s au lieu
de 1 à 2 minutes, cadrages alternés, sous-titres mot à mot, pas de musique.
Les rushs et les versions montées ne sont pas modifiés.

Même principe que `../shorts_remontage/` (polices et modèles identiques), avec un rush par réel :
`rush/NN.mp4`, et dans `tmp/` : `rush_NN.wav` (16 kHz mono), `a16s_NN.wav` (idem, `atempo=0.625`),
`a48_NN.wav` (48 kHz stéréo).

| Étape | Commande | Rôle |
|---|---|---|
| 1 | `asr2.py 02 03` | transcription (`tmp/asr_NN.json`) |
| 2 | `falign2.py 02` | place chaque mot sur le son (`tmp/ref_02.json`, `tmp/fa_02.json`), à réunir dans `ref.json` et `fa.json` |
| 3 | `face.py` | position du visage (`faces.json`) |
| 4 | `mkedl.py` | écrit le montage (`edl.json`) |
| 5 | `plan.py`, `audio.py`, `render.py 02 03` | coupes, son à -14 LUFS, vidéos dans `out/` |
| 6 | `qc_audio.py v 02 03`, `srt.py dossier` | retranscription de contrôle, fichiers SRT |

Dans `mkedl.py`, `entendu=affiché` corrige un mot de la transcription, `@12.5` cherche la phrase
à partir de 12,5 s et `!` colle la coupe au premier mot.
