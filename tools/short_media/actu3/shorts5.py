# Métadonnées des 8 shorts actu du 17/12/2026 (2e fournée) : hook, trace FynoBrain, sources officielles,
# crédits photo et texte du post Metricool. Écrit output/short_quotidien/2026-12-17/<clé>_SCRIPT_ET_SOURCES.md
# et posts5.json. Usage : python3 shorts5.py
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')
OUT=os.path.join(R,'output/short_quotidien/2026-12-17')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts5.py')).read().split('ST=dict')[0].replace('D=sys.argv[1]',''))
LU='lu le 17/12/2026'
M={
'llc':dict(hook="Tu as une LLC américaine et tu vis hors des États-Unis ? Un formulaire oublié : 25 000 $",
 yt="LLC américaine : un formulaire oublié = 25 000 $ d'amende",
 trace="choix_de_structure (100 occurrences au total). Objection « structure à la mode, tout le monde en parle » (2) ; déclics « idée fixe d'une LLC parce qu'un proche en a une » (1), « réflexe automatique LLC » (1), « une LLC US oblige à tout déclarer en perso » (1).",
 src=[("IRS, Instructions for Form 5472 (rév. 12/2026) : pro forma 1120 + 5472, pénalité 25 000 $, +25 000 $ après 90 jours","https://www.irs.gov/instructions/i5472"),
      ("IRS, Instructions for Form 1120 : échéance le 15e jour du 4e mois après la clôture","https://www.irs.gov/instructions/i1120")],
 photos="Pexels (Matt Barnard, Allen Boguslavsky, Polina Tankilevitch). Carte : Natural Earth.",
 body="Si tu es l'unique associé d'une LLC américaine et que tu n'es pas américain, les transactions entre toi et ta LLC se déclarent à l'IRS :\n• sur le formulaire 5472,\n• accompagné d'un formulaire 1120 « pro forma »,\n• avant le 15 avril pour un exercice calé sur l'année civile.\n\nUn dépôt oublié : 25 000 $ d'amende. Et encore 25 000 $ si rien n'est fait 90 jours après la relance de l'IRS.\n\nAvant d'ouvrir une LLC, demande qui dépose tes formulaires chaque année.",
 srcline="Source : IRS, instructions du formulaire 5472 (irs.gov).",tags="#LLC #fiscalite #entrepreneur #international #fynovates"),
'uae':dict(hook="Tu crées ta société à Dubaï pour payer 0 % ? Au-delà d'un seuil, c'est 9 %",
 yt="Société à Dubaï : 0 % d'impôt ? Au-delà d'un seuil, c'est 9 %",
 trace="choix_de_structure (100) : objection « tout le monde part là-bas en ce moment » (2). choix_du_pays (104) : déclic « Dubaï 0 % est un impôt déguisé » (1) ; section audience, déclic pays de vie (« s'enfermer à Dubaï »).",
 src=[("Portail officiel des EAU (u.ae) : 0 % jusqu'à 375 000 AED, 9 % au-delà, exercices ouverts à partir du 1er juin 2023","https://u.ae/en/information-and-services/finance-and-investment/taxation/corporate-tax"),
      ("Ministère des Finances des EAU : pénalité de 10 000 AED pour inscription tardive (Cabinet Decision n° 10 de 2024)","https://mof.gov.ae/en/news/aed10000-penalty-for-late-corporate-tax-registration/")],
 photos="Pexels (Hassan Pasha, Mauricio Krupka Buendia). Carte : Natural Earth.",
 body="Les Émirats ont un impôt sur les sociétés pour les exercices ouverts depuis le 1er juin 2023 :\n• 0 % jusqu'à 375 000 AED de bénéfice imposable,\n• 9 % au-delà.\n\nEt l'inscription auprès de l'administration fiscale n'est pas facultative : une inscription en retard, c'est 10 000 AED de pénalité.\n\nAvant de choisir Dubaï, fais le calcul sur ton vrai bénéfice.",
 srcline="Sources : u.ae (portail officiel des EAU) ; ministère des Finances des EAU.",tags="#dubai #fiscalite #entrepreneur #societe #fynovates"),
'fgdr':dict(hook="Ton argent sur un compte de paiement en ligne ? La garantie des 100 000 € ne le couvre pas",
 yt="Compte de paiement en ligne : la garantie des 100 000 € ne s'applique pas",
 trace="banque_et_paiements (427 occurrences, 1er thème des appels) : déclics « toujours une deuxième banque » (3), « répartir sa trésorerie sur plusieurs banques » (2), objection « croire qu'une néobanque réputée ne peut pas bloquer » (1).",
 src=[("FGDR : 100 000 € par client et par établissement, indemnisation en 7 jours ouvrables","https://www.garantiedesdepots.fr/fr"),
      ("Banque de France, FAQ compte de paiement : établissements de paiement non couverts, assurance ou compte de cantonnement","https://www.banque-france.fr/fr/foire-aux-questions-compte-de-paiement-individuel")],
 photos="Pexels (Mwangi Micha, Connor Scott McManus, Willfried Wende). Carte : Natural Earth.",
 body="En France, si ta banque fait faillite, tes dépôts sont garantis jusqu'à 100 000 € par client et par banque, remboursés en 7 jours ouvrables.\n\nMais les établissements de paiement ne sont pas couverts par cette garantie. Ton argent y est protégé autrement :\n• par une assurance,\n• ou sur un compte de cantonnement ouvert dans une banque. Si cette banque fait faillite, la garantie joue jusqu'à 100 000 € par client.\n\nVérifie le statut de chacun de tes comptes, et ne laisse jamais toute ta trésorerie au même endroit.",
 srcline="Sources : FGDR (garantiedesdepots.fr) ; Banque de France.",tags="#banque #tresorerie #entrepreneur #francaisdeletranger #fynovates"),
'ukid':dict(hook="Tu diriges une LTD anglaise ? Sans vérification d'identité, tu es dans l'illégalité",
 yt="LTD anglaise : sans vérification d'identité, le directeur est hors la loi",
 trace="choix_du_pays (104) : déclic « une structure anglaise ouvre beaucoup de pays de résidence » (1). choix_de_structure (100) : objections « différence LLC / LTD », « structures anglo-saxonnes et leur actualité » (plusieurs à 1).",
 src=[("gov.uk : vérification d'identité obligatoire depuis le 18/11/2025 (Economic Crime and Corporate Transparency Act 2023), transition de 12 mois","https://www.gov.uk/government/news/companies-house-confirms-identity-verification-rollout-from-18-november-2025"),
      ("Companies House (blog officiel, 11/12/2026) : la période de transition est terminée","https://companieshouse.blog.gov.uk/2026/12/11/identity-verification-with-companies-house-one-year-on/"),
      ("gov.uk : approche de Companies House en cas de non-vérification (infraction, poursuites, amendes, interdiction de diriger)","https://www.gov.uk/government/publications/companies-house-approach-to-non-compliance-with-mandatory-identity-verification/companies-house-approach-to-non-compliance-with-mandatory-identity-verification")],
 photos="Pexels (Lauren Boswell, Polina Tankilevitch, Michael Giugliano). Carte : Natural Earth.",
 body="Depuis le 18 novembre 2025, Companies House impose la vérification d'identité :\n• à chaque directeur,\n• et à chaque personne qui contrôle la société.\n\nLes sociétés existantes avaient 12 mois de transition, avec leur confirmation annuelle suivante. Cette transition est terminée.\n\nDiriger sans identité vérifiée est une infraction : poursuites, amendes et interdiction d'être directeur sont possibles.\n\nVérifie ton statut sur Companies House dès aujourd'hui.",
 srcline="Sources : gov.uk ; Companies House.",tags="#LTD #royaumeuni #entrepreneur #societe #fynovates"),
'nr20':dict(hook="Tu vis à l'étranger et tu touches encore des revenus en France ? Taux minimum : 20 %",
 yt="Non-résident : le fisc t'applique un taux minimum de 20 %",
 trace="residence_fiscale (230 occurrences, 2e thème). remuneration_dirigeant (43) : douleur « dès qu'on touche l'argent, on est taxé à fond » (1). metricool_posts : « J'ai quitté la France pour les impôts… » (31 000 vues).",
 src=[("impots.gouv, « Le calcul de votre impôt » : 20 % jusqu'à 29 579 €, 30 % au-delà (revenus 2025), art. 197 A du CGI","https://www.impots.gouv.fr/particulier/le-calcul-de-votre-impot"),
      ("impots.gouv international, « Modalités de calcul » : taux moyen s'il est plus favorable, en déclarant l'ensemble des revenus","https://www.impots.gouv.fr/international-particulier/modalites-de-calcul"),
      ("DGFiP, fiche « Les particularités de la fiscalité des non-résidents » (03/2026) : seuil de 29 579 € pour les revenus 2025","https://www.impots.gouv.fr/sites/default/files/media/1_metier/5_international/actualite/fiches-relais/fiche_les-particularites-de-la-fiscalite-des-nr_vd_03-2026.pdf")],
 photos="Pexels (Nathan Poncet, Vincent Rivaud, Nataliya Vaitkevich). Carte : Natural Earth.",
 body="Pour les non-résidents, l'impôt sur les revenus de source française a un plancher (article 197 A du CGI), par exemple sur les loyers d'un bien gardé en France :\n• 20 % jusqu'à 29 579 € de revenu net imposable,\n• 30 % au-delà (seuils des revenus 2025).\n\nLa porte de sortie : le taux moyen. Tu déclares l'ensemble de tes revenus, français et étrangers, et le fisc l'applique s'il t'est plus favorable.\n\nAvant ta déclaration, compare les deux calculs.",
 srcline="Source : impots.gouv (calcul de l'impôt des non-résidents).",tags="#impots #nonresident #fiscalite #francaisdeletranger #fynovates"),
'beck':dict(hook="Tu t'installes en Espagne pour travailler ? Un régime spécial peut fixer ton impôt à 24 %",
 yt="S'installer en Espagne : la loi Beckham peut fixer ton impôt à 24 %",
 trace="choix_du_pays (104 occurrences). manual_feedback : contenus Espagne parmi les meilleurs (57 000 vues) ; metricool_posts : « Vivre en Espagne… » (197 000 vues).",
 src=[("BOE, Ley 35/2006 IRPF, art. 93 (consolidé au 25/11/2026) : 24 % jusqu'à 600 000 €, 47 % au-delà, année du changement + 5 suivantes, non-résident les 5 années précédentes","https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764"),
      ("BOE, Reglamento IRPF, art. 116 : option dans les 6 mois après le début d'activité déclaré à la Seguridad Social","https://www.boe.es/buscar/act.php?id=BOE-A-2007-6820"),
      ("Agencia Tributaria : modelo 149","https://sede.agenciatributaria.gob.es/Sede/procedimientoini/G606.shtml")],
 photos="Pexels (Irbaf photo, Rockwell branding agency, Lara). Carte : Natural Earth.",
 body="Le régime des impatriés, dit « loi Beckham » (article 93 de la loi IRPF) :\n• 24 % jusqu'à 600 000 € de base imposable générale, 47 % au-delà ;\n• l'année de ton arrivée + les 5 suivantes ;\n• condition : ne pas avoir été résident fiscal en Espagne pendant les 5 années précédentes ;\n• demande avec le modelo 149, dans les 6 mois après le début de ton activité déclarée à la sécurité sociale espagnole.\n\nArrive en Espagne avec ton dossier déjà prêt.",
 srcline="Sources : BOE (loi 35/2006, art. 93 ; règlement IRPF, art. 116) ; Agencia Tributaria.",tags="#espagne #fiscalite #francaisdeletranger #vivreenespagne #fynovates"),
'm720':dict(hook="Tu vis en Espagne et tu as gardé des comptes en France ? Au-delà de 50 000 €, déclaration obligatoire",
 yt="Résident en Espagne : tes comptes en France au-delà de 50 000 € se déclarent",
 trace="banque_et_paiements (427) : objection « peur que ça remonte quelque part » (1). choix_du_pays (104). Format Espagne qui performe (manual_feedback, metricool_posts).",
 src=[("BOE, RD 1065/2007 : obligation d'information sur les biens à l'étranger, seuil de 50 000 € par catégorie","https://www.boe.es/buscar/act.php?id=BOE-A-2007-15984"),
      ("BOE, Orden HAP/72/2013, art. 7 : dépôt du 1er janvier au 31 mars","https://www.boe.es/buscar/act.php?id=BOE-A-2013-954"),
      ("CJUE, communiqué n° 18/22 (arrêt C-788/19 du 27/01/2022) : sanctions disproportionnées","https://curia.europa.eu/jcms/upload/docs/application/pdf/2022-01/cp220018fr.pdf"),
      ("BOE, loi 5/2022 : suppression du régime de sanctions spécial, l'obligation déclarative demeure","https://www.boe.es/buscar/doc.php?id=BOE-A-2022-3712")],
 photos="Pexels (Joaquin Carfagna, Rockwell branding agency, cottonbro studio). Carte : Natural Earth.",
 body="Si tu es résident fiscal en Espagne, le modelo 720 te demande de déclarer tes biens à l'étranger dès qu'une catégorie dépasse 50 000 € :\n• comptes,\n• titres et assurances,\n• immobilier.\n\nÀ déposer entre le 1er janvier et le 31 mars.\n\nEn 2022, la Cour de justice de l'Union européenne a jugé ses sanctions disproportionnées et l'Espagne a supprimé ce régime de sanctions spécial. Mais l'obligation de déclarer est toujours là.\n\nFais l'inventaire de tes avoirs hors d'Espagne avant le 31 mars.",
 srcline="Sources : BOE (RD 1065/2007, Orden HAP/72/2013, loi 5/2022) ; CJUE, C-788/19.",tags="#espagne #modelo720 #fiscalite #francaisdeletranger #fynovates"),
'ifici':dict(hook="Tu vises le Portugal pour le régime des résidents non habituels ? Il est fermé aux nouveaux arrivants",
 yt="Portugal : le régime des résidents non habituels est fermé, voici ce qui le remplace",
 trace="choix_du_pays (104) : objection « on m'a dit que le meilleur truc c'était ça, tout le monde part là-bas » (2, choix_de_structure). Section audience : déclic pays de vie.",
 src=[("Portal das Finanças, dépliant RNH : régime abrogé au 01/01/2024, remplacé par l'IFICI","https://info.portaldasfinancas.gov.pt/pt/apoio_contribuinte/Folhetos_informativos/Documents/residente_nao_habitual_inscricao_pt.pdf"),
      ("Portal das Finanças, art. 58.º-A EBF (Lei 82/2023) : 20 % pendant 10 ans, non-résident les 5 années précédentes, activités éligibles, inscription tardive","https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/bf_rep/Pages/ebf58a.aspx"),
      ("Portaria 352/2024/1, art. 2.º : inscription jusqu'au 15 janvier de l'année suivante","https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Portaria_352_2024_1.pdf")],
 photos="Pexels (Michiel Meurs, Rockwell branding agency, Marcelo Verfe). Carte : Natural Earth.",
 body="Le régime des résidents non habituels (RNH) a été abrogé au 1er janvier 2024. Il est remplacé par l'IFICI, un régime d'incitation à la recherche et à l'innovation :\n• 20 % sur les revenus professionnels éligibles, pendant 10 ans ;\n• condition : ne pas avoir été résident au Portugal les 5 années précédentes ;\n• seulement pour certaines activités : recherche, enseignement supérieur, startups certifiées, certains emplois hautement qualifiés ;\n• inscription avant le 15 janvier de l'année qui suit ton arrivée. En retard, tu perds des années de régime.\n\nVérifie que ton activité est éligible avant de faire tes valises.",
 srcline="Sources : Portal das Finanças (art. 58.º-A EBF, Portaria 352/2024/1).",tags="#portugal #fiscalite #francaisdeletranger #vivreauportugal #fynovates"),
}
posts={}
for k,m in M.items():
    hk=m['hook']; pt=f"🔴 {hk}.\n\n{m['body']}\n\n{m['srcline']}\nPhotos : {m['photos']}\n\n{m['tags']}"
    posts[k]=dict(text=pt,tiktok_title=hk,yt_title=m['yt'][:100])
    md=[f"# Short actu « {k} » (17/12/2026, 2e fournée)","",f"**Hook à l'écran :** 🔴🇫🇷 | {hk}","","## Voix (une ligne = un plan)",""]
    md+= [f"{i+1}. {l}" for i,l in enumerate(S[k])]
    md+=["","## Trace FynoBrain","",m['trace'],"","## Sources officielles ("+LU+")",""]+[f"- {t} : {u}" for t,u in m['src']]
    md+=["","## Crédits","",f"Photos : {m['photos']} Voix off générée par IA (ElevenLabs).","","## Texte du post","","```",pt,"```",""]
    open(f"{OUT}/{k}_SCRIPT_ET_SOURCES.md","w").write('\n'.join(md))
json.dump(posts,open(f"{OUT}/posts5.json","w"),ensure_ascii=False,indent=1)
print('ok',len(posts))
