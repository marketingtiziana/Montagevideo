# Remontage des 14 shorts facecam

Reprend les 14 shorts du podcast (PR 27) avec un montage différent : accroche
déplacée au début, ordre et durée revus, cadrages alternés, nouveaux sous-titres,
pas de musique. Les originaux ne sont pas modifiés.

À lancer depuis un dossier de travail contenant ces fichiers et :

- `src/source.mp4` : le podcast en 4K, sans sous-titres incrustés
- `a48.wav` (48 kHz stéréo), `a16.wav` et `a16s.wav` (16 kHz mono, le second avec `atempo=0.625`)
- `fonts/Inter.ttf` (variable), `models/` (modèles publiés dans les releases de k2-fsa/sherpa-onnx)
- `old/output/tiziana_shorts/` : sous-titres et rapport des premiers shorts (pour `align.py`)

| Étape | Commande | Rôle |
|---|---|---|
| 1 | `align.py`, `falign.py` | place chaque mot sur le son (`ref.json`, `fa.json`) |
| 2 | `face.py` | position du visage (`faces.json`) |
| 3 | `plan.py` | coupes et cadrages, à partir de `edl.json` |
| 4 | `audio.py` | son de chaque short dans `tmp/`, à -14 LUFS |
| 5 | `render.py 1 2 3` | vidéos dans `out/` (`render.py st 1 0.8,2.6` pour des images de contrôle) |
| 6 | `qc_audio.py v 1 2 3`, `srt.py dossier` | retranscription de contrôle, fichiers SRT |

`falign.py` recalcule les débuts de mots, car ceux du premier modèle arrivent environ 0,25 s trop tard.
Les vidéos ne sont pas dans le dépôt.
