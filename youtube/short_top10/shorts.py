"""Shorts tirés de « Les 10 meilleurs pays pour s'expatrier en 2027 » (rush 260806, mêmes temps SOURCE que v9_top10/manifest.py).
Floats = temps source (s) ; entiers = coordonnées / tailles (page 1080x1920). Formulations et nuances reprises de la vidéo longue
(cartes et notes déjà vérifiées, aucune donnée nouvelle)."""
import os, sys, importlib.util
_spec = importlib.util.spec_from_file_location('v9_manifest', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'v9_top10', 'manifest.py'))
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)

def sk(src, els, **kw): return dict(tpl='sketch', src=src, els=els, **kw)
M = {'font': 'marker'}; VI = {'color': 'v'}; MV = {'font': 'marker', 'color': 'v'}; L = {'align': 'left'}; ML = {'font': 'marker', 'align': 'left'}

SHORTS = [
 dict(id='sh01_malte', src=(499.75, 565.2), hook_dur=3.2,
      hook=("N°4 · Top 10 pays 2027", "MALTE", "35 % d'impôt… ou 5 % ?"),
      end=(561.9, "Le <b>top 10 complet</b> est sur la chaîne"),
      skip=[(511.36, 511.84)],                                   # « les les »
      fix=_m.FIX_FULL + [(r"6 septièmes", "six septièmes"),
                         (r"Taux effectif final 5 ?% en UE avec libre circulation", "Taux effectif final : 5 %, en UE, avec libre circulation")],
      kw=['vraie architecture', 'réels et permanents', 'machine redoutable', 'costume sur mesure'],
      cards=[
        # 35 % sur le papier -> remboursement des 6/7
        sk((504.2, 515.7), [('text', 'Impôt sur les sociétés', 540, 360, 60, 504.3), ('text', '35 %', 540, 560, 210, 504.5, M),
            ('text', 'sur le papier', 540, 720, 52, 504.8, VI), ('strike', 360, 720, 575, 507.0),
            ('text', 'remboursement *maltais*', 540, 860, 62, 507.1),
            ('pie', 540, 1110, 170, 508.5, 512.0, 7, 6), ('text', '6/7 de l\'impôt rendus', 540, 1370, 58, 513.0, M)],
           note=('Source', "Deloitte Malta 2026 : remboursement jusqu'aux 6/7 sur les bénéfices d'exploitation, ouvert à tout actionnaire (5/7 pour les revenus passifs).", 508.0)),
        # compteur 35 -> 5 %
        sk((515.7, 522.6), dark=True, els=[('text', 'taux effectif final', 540, 500, 66, 515.8, M),
            ('count', 35, 5, 540, 790, 300, 516.4, 518.0, ' %'),
            ('icon', 'flag', 540, 1120, 170, 518.7), ('text', 'UE · libre circulation', 540, 1330, 58, 519.5, VI)],
           note=('Précision', "Taux effectif sur les bénéfices d'exploitation après remboursement des 6/7 ; revenus passifs : 5/7 remboursés.", 516.5)),
        # la vraie architecture : schéma vertical
        sk((529.8, 539.2), [('text', 'une vraie *architecture*', 540, 380, 76, 529.9, M),
            ('icon', 'brief', 270, 590, 120, 530.0), ('text', "société d'exploitation", 380, 590, 54, 530.1, L),
            ('icon', 'bank', 270, 765, 120, 532.5), ('text', 'holding', 380, 765, 54, 532.6, L),
            ('icon', 'doc', 270, 940, 120, 533.5), ('text', 'audits', 380, 940, 54, 533.6, L),
            ('icon', 'scale', 270, 1115, 120, 535.2), ('text', 'secrétariat juridique', 380, 1115, 54, 535.3, L),
            ('icon', 'house', 270, 1290, 120, 537.3), ('text', 'substance à maintenir', 380, 1290, 54, 537.4, ML)]),
        # le seuil de bénéfice
        sk((544.8, 556.6), [('text', 'tout dépend du *bénéfice*', 540, 380, 70, 544.9, M),
            ('box', 110, 520, 860, 330, 545.8), ('text', 'petit bénéfice', 540, 610, 58, 545.9, M),
            ('cross', 290, 760, 90, 548.5), ('text', 'coûte plus cher', 380, 760, 58, 548.6, L),
            ('box', 110, 930, 860, 330, 553.0), ('text', 'gros bénéfice', 540, 1020, 58, 553.1, M),
            ('check', 290, 1170, 90, 554.3), ('text', 'machine redoutable', 380, 1170, 58, 555.5, dict(MV, align='left'))]),
      ],
      broll=[(539.2, 544.8, 'bg_coins')]),                        # « les coûts de conformité sont réels et permanents »
]
