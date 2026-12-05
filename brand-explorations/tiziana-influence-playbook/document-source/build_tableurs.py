"""CRM vierge des 100 relations, calendrier 90 jours, tableau de bord mensuel (xlsx + csv)."""
import csv, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

OUT = os.path.join(os.path.dirname(__file__), '..', 'tableurs')
os.makedirs(OUT, exist_ok=True)
HEAD = PatternFill('solid', fgColor='22180F')


def ws_new(wb, title, header, rows, widths, first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = title
    ws.append(header)
    for c in ws[1]:
        c.font = Font(bold=True, color='FFFFFF'); c.fill = HEAD; c.alignment = Alignment(wrap_text=True, vertical='center')
    for r in rows:
        ws.append(r)
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = 'A2'
    return ws


def to_csv(name, header, rows):
    with open(os.path.join(OUT, name), 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f, delimiter=';'); w.writerow(header); w.writerows(rows)


# CRM
cats = ['Relations proches'] * 10 + ['Partenaires d’autorité'] * 25 + ['Diffuseurs'] * 35 + ['Prescripteurs'] * 30
fill = {'Relations proches': 'D9C7B2', 'Partenaires d’autorité': 'E9DCCB', 'Diffuseurs': 'F1E9DF', 'Prescripteurs': 'F8F4EE'}
H = ['N°', 'Nom', 'Organisation', 'Catégorie', 'Intérêt mutuel', 'Dernier contact', 'Collaboration possible', 'Prochaine action', 'Étape', 'Responsable']
rows = [[i + 1, '', '', c, '', '', '', '', 'Identifier', ''] for i, c in enumerate(cats)]
wb = Workbook()
ws = ws_new(wb, 'CRM 100 relations', H, rows, [6, 22, 22, 22, 30, 14, 24, 32, 20, 22], first=True)
for r in range(2, 102):
    for c in ws[r]:
        c.fill = PatternFill('solid', fgColor=fill[cats[r - 2]])
for col, vals in {'D': ','.join(fill), 'G': 'Two Perspectives,The Roundtable,The Real Case,Guest Exchange,Circle,Whole Picture Room,International Business Reality,Interview / média',
                  'I': 'Identifier,Approcher,Créer de la valeur,Développer la confiance,Collaborer,Recommander',
                  'J': 'Tiziana,Personal Brand Director,PR & Partnerships,Content Lead,Community & Distribution,Business Development'}.items():
    dv = DataValidation(type='list', formula1='"' + vals + '"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'{col}2:{col}101')
ws_new(wb, 'Synthèse', ['Catégorie', 'Cible', 'Renseignés', 'Collaborer', 'Recommander'],
       [[c, n, f'=COUNTIFS(\'CRM 100 relations\'!D:D,"{c}",\'CRM 100 relations\'!B:B,"<>")', f'=COUNTIFS(\'CRM 100 relations\'!D:D,"{c}",\'CRM 100 relations\'!I:I,"Collaborer")', f'=COUNTIFS(\'CRM 100 relations\'!D:D,"{c}",\'CRM 100 relations\'!I:I,"Recommander")'] for c, n in [('Relations proches', 10), ('Partenaires d’autorité', 25), ('Diffuseurs', 35), ('Prescripteurs', 30)]],
       [26, 8, 12, 12, 14])
wb.save(os.path.join(OUT, 'crm-100-relations.xlsx'))
to_csv('crm-100-relations.csv', H, rows)

# Calendrier 90 jours
TASKS = [('Construire', 'Cartographier 100 relations', 1, 4, 'PR & Partnerships'), ('Construire', 'Prioriser 25 contacts', 3, 4, 'PR & Partnerships'), ('Construire', 'Préparer les contenus signatures', 2, 5, 'Content Lead'),
         ('Construire', 'Identifier 15 podcasts et médias', 3, 5, 'PR & Partnerships'), ('Construire', 'Préparer le programme de collaboration', 4, 5, 'Personal Brand Director'),
         ('Activer', 'Réaliser 3 collaborations', 5, 8, 'Content Lead, Tiziana'), ('Activer', 'Obtenir une première intervention extérieure (non garanti)', 6, 9, 'PR & Partnerships'), ('Activer', 'Lancer The Whole Picture Method', 6, 7, 'Content Lead'),
         ('Activer', 'Constituer le cercle de 8 membres', 5, 9, 'Tiziana, PR'), ('Activer', 'Organiser les premiers partages partenaires', 7, 9, 'Community & Distribution'),
         ('Amplifier', 'Réaliser 3 nouvelles collaborations', 9, 12, 'Content Lead, Tiziana'), ('Amplifier', 'Organiser la première Whole Picture Room', 10, 11, 'Personal Brand Director'), ('Amplifier', 'Obtenir de nouvelles interventions (non garanti)', 9, 13, 'PR & Partnerships'),
         ('Amplifier', 'Publier une analyse de référence', 11, 12, 'Content Lead'), ('Amplifier', 'Mesurer les opportunités commerciales', 12, 13, 'Business Development')]
HC = ['Phase', 'Action', 'Responsable', 'Début (semaine)', 'Fin (semaine)'] + [f'S{i}' for i in range(1, 14)] + ['Statut']
rc = [[p, t, r, a, b] + ['■' if a <= i <= b else '' for i in range(1, 14)] + ['À faire'] for p, t, a, b, r in TASKS]
wb = Workbook()
ws = ws_new(wb, 'Plan 90 jours', HC, rc, [12, 50, 26, 10, 10] + [5] * 13 + [12], first=True)
col = {'Construire': 'A9835F', 'Activer': '5C4332', 'Amplifier': '22180F'}
for r in range(2, 2 + len(rc)):
    p = ws.cell(r, 1).value
    for c in range(6, 19):
        if ws.cell(r, c).value:
            ws.cell(r, c).fill = PatternFill('solid', fgColor=col[p]); ws.cell(r, c).font = Font(color=col[p])
dv = DataValidation(type='list', formula1='"À faire,En cours,Fait,Reporté"', allow_blank=True); ws.add_data_validation(dv); dv.add('S2:S40')
wb.save(os.path.join(OUT, 'calendrier-90-jours.xlsx'))
to_csv('calendrier-90-jours.csv', HC, rc)

# Tableau de bord mensuel
K = [('Relations qualifiées', 'Nombre et qualité', 'CRM'), ('Collaborations', 'Réalisées chaque mois', 'CRM'), ('Invitations', 'Podcasts, événements, médias', 'CRM'), ('Partages externes', 'Reprises par des tiers', 'Plateformes, partenaires'),
     ('Mentions spontanées', 'Reconnaissance', 'Veille'), ('Recommandations', 'Relations professionnelles', 'CRM'), ('Contacts entrants', 'Demandes qualifiées', 'CRM'), ('Rendez-vous', 'Opportunités pour Fynovates', 'CRM Fynovates')]
HK = ['Indicateur', 'Objectif de suivi', 'Source'] + [f'M{m}' for m in range(1, 13)] + ['Total']
rk = [[a, b, c] + [''] * 12 + [f'=SUM(D{n}:O{n})'] for n, (a, b, c) in enumerate(K, start=2)]
wb = Workbook()
ws_new(wb, 'Tableau de bord', HK, rk, [24, 30, 22] + [7] * 12 + [9], first=True)
ws_new(wb, 'Reporting mensuel', ['Rubrique', 'Contenu', 'Responsable'], [['Mois', '', ''], ['1 · Faits marquants (3 lignes)', '', ''], ['2 · Ce qui a circulé', '', ''], ['3 · Relations (top 5, étapes franchies)', '', ''], ['4 · Opportunités (nom, source, étape)', '', ''], ['5 · On arrête / on renforce', '', ''], ['6 · Priorités du mois suivant (5 actions, dates)', '', ''], ['Note', 'Abonnés et likes en annexe uniquement : ce ne sont pas des indicateurs de réussite.', '']], [44, 80, 22])
wb.save(os.path.join(OUT, 'tableau-de-bord-mensuel.xlsx'))
to_csv('tableau-de-bord-mensuel.csv', HK[:-1], [r[:-1] for r in rk])
print(sorted(os.listdir(OUT)))
