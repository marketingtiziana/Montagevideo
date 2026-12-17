"""Génère les tableurs du playbook (xlsx + csv) : CRM 100 relations, calendrier opérationnel, tableau de bord KPI."""
import csv, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

OUT = os.path.join(os.path.dirname(__file__), '..', 'tableurs')
os.makedirs(OUT, exist_ok=True)
HEAD = PatternFill('solid', fgColor='22180F')
TIER = {1: 'D9C7B2', 2: 'E9DCCB', 3: 'F1E9DF', 4: 'F8F4EE'}


def sheet(wb, title, header, rows, widths=None, first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = title
    ws.append(header)
    for c in ws[1]:
        c.font = Font(bold=True, color='FFFFFF'); c.fill = HEAD; c.alignment = Alignment(wrap_text=True, vertical='center')
    for r in rows:
        ws.append(r)
    for i, w in enumerate(widths or [18] * len(header)):
        ws.column_dimensions[chr(65 + i) if i < 26 else 'A' + chr(65 + i - 26)].width = w
    ws.freeze_panes = 'A2'
    return ws


def to_csv(name, header, rows):
    with open(os.path.join(OUT, name), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f, delimiter=';'); w.writerow(header); w.writerows(rows)


# ---------- CRM ----------
CRM = ['ID', 'Nom', 'Organisation', 'Domaine', 'Audience', 'Niveau stratégique', 'Intérêt mutuel', 'Dernier contact', 'Relation actuelle', 'Collaboration possible', 'Prochaine action', 'Date prochaine action', 'Responsable du suivi',
       'Score pertinence (0-3)', 'Score autorité/audience (0-3)', 'Score proximité (0-3)', 'Score intérêt mutuel (0-3)', 'Score facilité (0-3)', 'Score total', 'Priorité', 'Source (opportunités)', 'Notes']
tiers = [1] * 10 + [2] * 25 + [3] * 35 + [4] * 30
labels = {1: 'Tier 1 · Proximité', 2: 'Tier 2 · Autorité', 3: 'Tier 3 · Diffuseurs', 4: 'Tier 4 · Prescripteurs'}
rows = []
for i, t in enumerate(tiers, start=2):
    rows.append([f'R{i-1:03d}', '', '', '', '', labels[t], '', '', 'Identifiée', '', '', '', '', '', '', '', '', '', f'=SUM(N{i}:R{i})', f'=IF(S{i}>=12,"A",IF(S{i}>=8,"B",IF(S{i}>=4,"C","Hors liste")))', '', ''])
wb = Workbook()
ws = sheet(wb, 'CRM 100 relations', CRM, rows, [7, 20, 20, 16, 18, 20, 26, 14, 18, 20, 28, 14, 20, 10, 10, 10, 10, 10, 9, 10, 18, 30], first=True)
for r in range(2, 102):
    for c in ws[r]:
        c.fill = PatternFill('solid', fgColor=TIER[tiers[r - 2]])
lists = {'D': 'Fiscalité,Droit,Expertise comptable,Finance / CFO,Banque / fintech,Conseil international,Entrepreneur,Média,Podcast,Newsletter,Communauté,Événement,Association,Réseau d’affaires,Client',
         'F': ','.join(labels.values()), 'I': 'Identifiée,Familière,Valeur créée,Activée',
         'J': 'Two Perspectives,The Roundtable,The Real Case,Guest Exchange,Circle,Whole Picture Room,International Business Reality,Interview / média,Recommandation',
         'M': 'Tiziana,Personal Brand Director,PR & Partnerships Manager,Content Lead,Community & Distribution Manager,Business Development',
         'U': 'Contenu,Événement,Recommandation,Média,Collaboration,Autre'}
for col, vals in lists.items():
    dv = DataValidation(type='list', formula1='"' + vals + '"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'{col}2:{col}101')
for col in 'NOPQR':
    dv = DataValidation(type='whole', operator='between', formula1='0', formula2='3', allow_blank=True); ws.add_data_validation(dv); dv.add(f'{col}2:{col}101')
sheet(wb, 'Cartographie', ['Niveau', 'Nombre cible', 'Profils', 'Rythme de contact', 'Relations identifiées', 'Familières', 'Valeur créée', 'Activées'],
      [[labels[t], n, p, r, f'=COUNTIFS(\'CRM 100 relations\'!F:F,"{labels[t]}",\'CRM 100 relations\'!B:B,"<>")', f'=COUNTIFS(\'CRM 100 relations\'!F:F,"{labels[t]}",\'CRM 100 relations\'!I:I,"Familière")', f'=COUNTIFS(\'CRM 100 relations\'!F:F,"{labels[t]}",\'CRM 100 relations\'!I:I,"Valeur créée")', f'=COUNTIFS(\'CRM 100 relations\'!F:F,"{labels[t]}",\'CRM 100 relations\'!I:I,"Activée")']
       for t, n, p, r in [(1, 10, 'Dirigeants, experts, collaborateurs, partenaires proches', 'Toutes les 2-3 semaines'), (2, 25, 'Fiscalistes, avocats, experts-comptables, CFO, banque, consultants, entrepreneurs reconnus', 'Mensuel'), (3, 35, 'Créateurs business, podcasts, médias, newsletters, communautés, organisateurs', 'Toutes les 6 semaines'), (4, 30, 'Clients satisfaits, entrepreneurs influents, associations, réseaux, partenaires de recommandation', 'Trimestriel')]],
      [24, 12, 60, 22, 18, 12, 12, 12])
sheet(wb, 'Scoring', ['Critère', 'Note', 'Définition'], [['Pertinence pour The Whole Picture', '0-3', 'Le domaine couvre une des 5 dimensions'], ['Autorité ou audience qualifiée', '0-3', 'Reconnaissance professionnelle ou audience d’entrepreneurs'], ['Proximité actuelle avec Tiziana', '0-3', '0 inconnu · 3 relation de confiance'], ['Intérêt mutuel évident', '0-3', 'Chacun gagne quelque chose de concret'], ['Facilité d’une première collaboration', '0-3', 'Format simple possible sous 60 jours'], ['', '', ''], ['12-15', 'A', 'Contacter ce mois'], ['8-11', 'B', 'Ce trimestre'], ['4-7', 'C', 'Veille active'], ['0-3', '—', 'Hors liste']], [36, 8, 60])
sheet(wb, 'Données personnelles', ['Règle'], [['Finalité : gestion des relations professionnelles et partenariats de Tiziana / Fynovates.'], ['Données limitées au nécessaire : pas de données privées ou sensibles.'], ['Information des personnes et droit d’opposition dans chaque message.'], ['Base légale : intérêt légitime documenté (test de mise en balance), selon les recommandations de la CNIL.'], ['Accès restreint à l’équipe ; revue annuelle et suppression des contacts inactifs.'], ['Aucune extraction automatique massive de profils ; aucune automatisation des messages.']], [110])
wb.save(os.path.join(OUT, 'crm-100-relations.xlsx'))
to_csv('crm-100-relations.csv', CRM[:13] + ['Score total', 'Priorité'], [r[:13] + ['', ''] for r in rows])

# ---------- Calendrier ----------
C90 = [('S1', 'J1-7', 'Atelier positionnement ; recenser le réseau existant', 'Brand Dir., Tiziana', 'Note de décision'),
       ('S2', 'J8-14', 'Bios validées ; création du CRM ; scoring des premiers contacts', 'Brand Dir., PR', 'CRM v1'),
       ('S3', 'J15-21', 'Cartographie 100 ; profil Speaker ; 3 contenus signatures en préparation', 'PR, Content', 'Profil Speaker'),
       ('S4', 'J22-30', 'Priorisation des 25 contacts ; 15 podcasts/médias vérifiés ; offres de collaboration ; liste Circle', 'PR', 'Liste PR, offres'),
       ('S5', 'J31-37', 'Collaboration 1 ; propositions PR ; entretiens Circle', 'Content, PR, Tiziana', 'Session 1'),
       ('S6', 'J38-44', 'Lancement Whole Picture Method (carrousel, fiche)', 'Content', 'Kit méthode'),
       ('S7', 'J45-51', 'Collaboration 2 ; distribution partenariale (kits)', 'Content, Community', 'Session 2, kit partage'),
       ('S8', 'J52-60', 'Discussion multi-experts ; collaboration 3 ; relations communautés', 'Content, PR', 'Roundtable'),
       ('S9', 'J61-67', 'Collaboration 4 ; invitations Room pilote', 'Content, PR, Tiziana', 'Invitations'),
       ('S10', 'J68-74', 'Collaboration 5 ; préparation Room ; analyse de référence', 'Content, PR', 'Brief Room'),
       ('S11', 'J75-81', 'Whole Picture Room pilote ; synthèse J+3', 'Tous', 'Synthèse Room'),
       ('S12', 'J82-88', 'Collaboration 6 ; publication analyse de référence', 'Content', 'Analyse'),
       ('S13', 'J89-90', 'Bilan 90 jours ; opportunités ; plan T2', 'Brand Dir., Biz Dev, Tiziana', 'Bilan + plan T2')]
H90 = ['Semaine', 'Jours', 'Actions', 'Responsables', 'Livrable', 'Statut', 'Commentaire']
Y = [('T1', 'Mois 1-3', 'Positionnement et réseau initial', 'Fiche positionnement, CRM 100, kit méthode, profil speaker, Room pilote', 'Brand Dir., Tiziana', 'Relations cartographiées, contenus signatures'),
     ('T2', 'Mois 4-6', 'Collaborations et visibilité externe', 'Campagne International Business Reality, 6 collaborations, 3 interventions, Circle fondé', 'PR, Content', 'Invitations, collaborations, audience externe'),
     ('T3', 'Mois 7-9', 'Reconnaissance et événement propriétaire', 'Room T3, 2 Roundtables du Circle, analyse de référence', 'Brand Dir., PR, Tiziana', 'Mentions spontanées, association à la méthode'),
     ('T4', 'Mois 10-12', 'Consolidation et amplification', 'Whole Picture Report, bilan annuel, plan année 2', 'Brand Dir., Biz Dev', 'Recommandations, opportunités attribuées')]
HY = ['Trimestre', 'Période', 'Priorité', 'Livrables', 'Responsables', 'Indicateurs', 'Statut']
WK = [('Lundi', 'Veille, cartographie, planification', 'Équipe', '30 min'), ('Mardi', 'Relations et prises de contact', 'PR', '1 h 30'), ('Mercredi', 'Tournage et collaborations', 'Content', '3 h'), ('Jeudi', 'Diffusion et amplification', 'Community', '30 min'), ('Vendredi', 'Suivi relationnel et analyse', 'PR, Community', '30 min')]
D14 = [('J0', 'Publication + kit de partage'), ('J0', 'Partage participants (volontaire)'), ('J1', 'Story extrait + questions'), ('J2', 'Point de vue expert Fynovates'), ('J3', 'Envoi personnalisé 10 contacts'), ('J4', 'Extrait vidéo n°2'), ('J5', 'Proposition newsletters / communautés'), ('J7', 'Carrousel 3 enseignements'), ('J8', 'Réponse aux questions'), ('J10', 'Extrait pour partenaires'), ('J12', 'Article de fond'), ('J14', 'Bilan → CRM')]
wb = Workbook()
sheet(wb, '90 jours', H90, [list(r) + ['À faire', ''] for r in C90], [9, 10, 70, 26, 22, 12, 30], first=True)
sheet(wb, '12 mois', HY, [list(r) + ['À faire'] for r in Y], [10, 12, 36, 60, 24, 40, 12])
sheet(wb, 'Semaine type', ['Jour', 'Thème', 'Responsable', 'Temps de Tiziana'], WK, [12, 40, 20, 18])
sheet(wb, 'Diffusion 14 jours', ['Jour', 'Action', 'Fait (oui/non)'], [list(r) + [''] for r in D14], [8, 50, 14])
sheet(wb, 'Sessions (24 par an)', ['Mois', 'Format', 'Sujet', 'Invité(s)', 'Date enregistrement', 'Date publication', 'Statut'], [[f'M{m}', f, '', '', '', '', 'À planifier'] for m in range(1, 13) for f in ['Session 1', 'Session 2']], [8, 18, 40, 30, 16, 16, 14])
wb.save(os.path.join(OUT, 'calendrier-operationnel.xlsx'))
to_csv('calendrier-90-jours.csv', H90, [list(r) + ['À faire', ''] for r in C90])
to_csv('plan-12-mois.csv', HY, [list(r) + ['À faire'] for r in Y])

# ---------- KPI ----------
K = [('Reconnaissance', 'Mentions spontanées'), ('Reconnaissance', 'Recherches de son nom'), ('Reconnaissance', 'Reconnaissance de ses formats (test semestriel)'), ('Reconnaissance', 'Association à The Whole Picture'),
     ('Autorité', 'Invitations à des événements'), ('Autorité', 'Invitations à des podcasts'), ('Autorité', 'Citations par des professionnels'), ('Autorité', 'Publications reprises par des tiers'),
     ('Relations', 'Contacts qualifiés'), ('Relations', 'Collaborations réalisées'), ('Relations', 'Partenariats actifs'), ('Relations', 'Recommandations reçues'), ('Relations', 'Participation aux événements'),
     ('Distribution', 'Partages par les partenaires'), ('Distribution', 'Audience externe touchée'), ('Distribution', 'Visites du profil'), ('Distribution', 'Trafic de référence'),
     ('Commercial', 'Messages entrants qualifiés'), ('Commercial', 'Rendez-vous attribuables aux contenus'), ('Commercial', 'Recommandations commerciales'), ('Commercial', 'Opportunités générées pour Fynovates')]
HK = ['Famille', 'Indicateur', 'Source', 'Cible T1', 'Cible T4'] + [f'M{m}' for m in range(1, 13)] + ['Total']
src = {'Reconnaissance': 'Veille / test', 'Autorité': 'CRM', 'Relations': 'CRM', 'Distribution': 'Plateformes / partenaires', 'Commercial': 'CRM Fynovates'}
rk = [[f, i, src[f], '', ''] + [''] * 12 + [f'=SUM(F{n}:Q{n})'] for n, (f, i) in enumerate(K, start=2)]
wb = Workbook()
sheet(wb, 'KPI 12 mois', HK, rk, [16, 42, 22, 10, 10] + [7] * 12 + [9], first=True)
sheet(wb, 'Reporting mensuel', ['Rubrique', 'Contenu'], [['1 · Faits marquants', ''], ['2 · Indicateurs (5 familles)', ''], ['3 · Relations (étapes, top 5)', ''], ['4 · Ce qui a circulé', ''], ['5 · Opportunités et sources', ''], ['6 · Ce qu’on arrête / renforce', ''], ['7 · Priorités du mois suivant', '']], [36, 90])
wb.save(os.path.join(OUT, 'kpi-dashboard.xlsx'))
to_csv('kpi-dashboard.csv', HK[:-1], [r[:-1] for r in rk])
print('ok', sorted(os.listdir(OUT)))
