# Métadonnées des shorts actu du 20/12/2026 : hook, trace FynoBrain, sources officielles,
# crédits photo et texte du post Metricool. Écrit output/short_quotidien/2026-12-20/<clé>_SCRIPT_ET_SOURCES.md
# et posts8.json. Usage : python3 shorts8.py
import json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')
OUT=os.path.join(R,'output/short_quotidien/2026-12-20'); os.makedirs(OUT,exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts8.py')).read().split('ST=dict')[0].replace('D=sys.argv[1]',''))
LU='lues le 20/12/2026'
M={
'dac':dict(hook="Ta banque française a fermé ton compte parce que tu vis à l'étranger ? La loi te donne un droit au compte",
 yt="Compte bancaire fermé à l'étranger : le droit au compte vaut aussi pour toi",
 trace="banque_et_paiements (443 occurrences, 1er thème des appels, vu le 18/12) : douleur « comptes bloqués dès qu'un gros virement arrive » (2) ; déclic « il faut une deuxième banque pour ne jamais tout bloquer d'un coup » (3, 11/11). daily_ideas : « Un compte qui saute, et t'as plus accès à rien » (15/12).",
 src=[("service-public.gouv.fr F2417 « Refus d'ouverture de compte bancaire : droit au compte » (vérifié le 19/10/2026) : nationalité française et résidence à l'étranger, aucun compte de dépôt individuel en France, désignation par la Banque de France en 1 jour ouvré, ouverture en 3 jours ouvrés si dossier complet, services bancaires de base gratuits","https://www.service-public.gouv.fr/particuliers/vosdroits/F2417"),
      ("Banque de France, « Faire valoir votre droit au compte bancaire » : « être Français et résider à l'étranger » ; lettre de refus ou demande sans réponse depuis 15 jours","https://www.banque-france.fr/fr/a-votre-service/particuliers/faire-valoir-droit-au-compte-bancaire")],
 photos="Pexels (Jakub Pabis, RDNE Stock project, Cup of Couple). Carte : Natural Earth.",
 body="Le droit au compte vaut aussi pour les Français qui vivent à l'étranger :\n• condition : ne plus avoir aucun compte de dépôt individuel en France ;\n• il te faut une lettre de refus d'une banque, ou une demande restée sans réponse depuis 15 jours ;\n• avec ce refus, tu saisis la Banque de France, qui désigne une banque en 1 jour ouvré ;\n• la banque désignée ouvre ton compte dans les 3 jours ouvrés si ton dossier est complet ;\n• les services bancaires de base sont gratuits (carte, virements, prélèvements, RIB).\n\nGarde chaque refus par écrit : c'est ta clé pour la Banque de France.",
 srcline="Sources : service-public.gouv.fr (F2417) ; Banque de France.",tags="#banque #compteBancaire #francaisdeletranger #vivrealetranger #fynovates"),
'reprise':dict(hook="Tu as un compte à l'étranger que tu n'as pas déclaré ? Le fisc peut remonter 10 ans en arrière. Pas 3",
 yt="Compte à l'étranger non déclaré : le fisc peut remonter 10 ans, pas 3",
 trace="peur_du_controle (77 occurrences, vu le 17/12) et banque_et_paiements (443). manual_feedback : hook « tu es déjà dans les radars du fisc » (37 000 vues) et format « 6 signaux d'alerte ». daily_ideas : « échange automatique d'informations bancaires » (13/12).",
 src=[("BOFiP BOI-CF-PGR-10-20 (§ 1) : droit de reprise en impôt sur le revenu jusqu'à l'expiration de la 3e année suivant celle au titre de laquelle l'imposition est due (LPF, art. L169, al. 1)","https://bofip.impots.gouv.fr/bofip/1396-PGP.html"),
      ("BOFiP BOI-CF-PGR-10-50 (§ 200 à 220) : délai porté à 10 ans en cas de non-respect de l'obligation de déclarer les comptes à l'étranger (art. 1649 A CGI), dès que le total des soldes créditeurs a excédé 50 000 € à un moment quelconque de l'année","https://bofip.impots.gouv.fr/bofip/1479-PGP.html"),
      ("BOFiP BOI-CF-PGR-10-70 (§ 10 à 40) : 10 ans en cas d'activité occulte (activité non déclarée à un CFE ou au greffe, et pas de déclaration fiscale dans les délais)","https://bofip.impots.gouv.fr/bofip/1528-PGP.html/identifiant=BOI-CF-PGR-10-70-20161229")],
 photos="Pexels (Polina Tankilevitch, Yan Krukau, Leeloo The First). Carte : Natural Earth.",
 body="Le délai pendant lequel le fisc peut corriger ton impôt sur le revenu :\n• en principe 3 ans : tes revenus 2026 peuvent être contrôlés jusqu'au 31 décembre 2029 ;\n• 10 ans si tu n'as pas déclaré tes comptes à l'étranger, dès que leur total a dépassé 50 000 € dans l'année ;\n• 10 ans aussi pour une activité jamais déclarée, ni aux formalités des entreprises, ni au fisc.\n\nListe tous tes comptes à l'étranger dans ta prochaine déclaration.",
 srcline="Source : BOFiP (BOI-CF-PGR-10-20, 10-50 et 10-70 ; LPF, art. L169).",tags="#impots #controlefiscal #compteetranger #fiscalite #fynovates"),
'ps75':dict(hook="Tu loues un bien en France et tu vis ailleurs en Europe ? Tes prélèvements sociaux peuvent tomber à 7,5 %",
 yt="Non-résident en Europe : prélèvements sociaux à 7,5 % sur tes loyers français",
 trace="residence_fiscale (235 occurrences, 2e thème, vu le 18/12) et cout_et_frais (76) : objection « besoin de connaître le coût total exact ». choix_du_pays (105).",
 src=[("service-public.gouv.fr F2329 (vérifié le 30/06/2026) : 17,2 % sur revenus fonciers et plus-values immobilières (CSG 9,2 %, CRDS 0,5 %, prélèvement de solidarité 7,5 %) ; affilié à un régime obligatoire de sécurité sociale d'un pays de l'EEE (autre que la France) ou de la Suisse : 7,5 %, sur attestation sur l'honneur","https://www.service-public.gouv.fr/particuliers/vosdroits/F2329"),
      ("impots.gouv, « Je suis non-résident, suis-je redevable des contributions sociales ? » (modifié le 19/07/2023) : exonération de CSG et CRDS depuis le 1er janvier 2019 pour les affiliés EEE/Suisse, Royaume-Uni compris ; prélèvement de solidarité de 7,5 %","https://www.impots.gouv.fr/international-particulier/questions/je-suis-non-resident-suis-je-redevable-des-contributions")],
 photos="Pexels (Joaquin Carfagna, Nick Theodorou, Kindel Media). Carte : Natural Earth.",
 body="Sur tes loyers et plus-values immobilières en France, les prélèvements sociaux sont de 17,2 % (CSG 9,2 %, CRDS 0,5 %, prélèvement de solidarité 7,5 %).\n\nMais si tu vis hors de France et que tu es affilié à la sécurité sociale d'un autre pays de l'Espace économique européen ou de la Suisse :\n• exonération de CSG et de CRDS ;\n• il ne reste que le prélèvement de solidarité : 7,5 % ;\n• les résidents britanniques gardent aussi cette exonération ;\n• tu attestes sur l'honneur de ton affiliation.\n\nVérifie le taux appliqué sur ton dernier avis d'impôt.",
 srcline="Sources : service-public.gouv.fr (F2329) ; impots.gouv.",tags="#nonresident #immobilier #fiscalite #francaisdeletranger #fynovates"),
'pvnr':dict(hook="Tu as quitté la France et tu vends ton ancien logement ? Jusqu'à 150 000 € de plus-value peuvent être exonérés",
 yt="Non-résident : jusqu'à 150 000 € de plus-value exonérée sur ton logement en France",
 trace="timing_structuration (143 occurrences, vu le 17/12) : déclic « créer la structure maintenant et activer l'expatriation plus tard » (7). residence_fiscale (235).",
 src=[("BOFiP BOI-RFPI-PVINR-10-20 (§ 220 à 430, en vigueur depuis le 19/04/2019) : art. 150 U, II, 2° CGI ; ressortissant UE/EEE (convention d'assistance) ; domicile fiscal en France 2 ans de manière continue avant la cession ; cession jusqu'au 31 décembre de la 10e année suivant le transfert (sinon libre disposition depuis le 1er janvier de l'année précédente) ; 150 000 € de plus-value nette ; une seule résidence ; logement détenu directement","https://bofip.impots.gouv.fr/bofip/7472-PGP.html")],
 photos="Pexels (Carl-Emil Jørgensen, cottonbro studio, Atlantic Ambience). Carte : Natural Earth.",
 body="Exonération des non-résidents (art. 150 U, II, 2° du CGI) quand tu vends un logement en France :\n• être ressortissant de l'UE ou de l'EEE ;\n• avoir été domicilié fiscalement en France au moins 2 ans d'affilée, à un moment avant la vente ;\n• vendre au plus tard le 31 décembre de la 10e année après ton départ (au-delà, le logement doit être à ta libre disposition depuis le 1er janvier de l'année précédente) ;\n• plafond : 150 000 € de plus-value nette, une seule résidence par personne ;\n• logement détenu en direct, pas par une société.\n\nNote la date de ton départ : elle lance le compte à rebours.",
 srcline="Source : BOFiP (BOI-RFPI-PVINR-10-20).",tags="#immobilier #plusvalue #nonresident #francaisdeletranger #fynovates"),
'ifi':dict(hook="Tu vis à l'étranger et tu as de l'immobilier en France ? L'IFI te concerne dès 1,3 million d'euros",
 yt="Non-résident : l'IFI sur ton immobilier français dès 1,3 million d'euros",
 trace="choix_du_pays (105 occurrences, vu le 17/12) : déclic « on choisit un pays pour sa vie réelle, pas seulement pour sa fiscalité ». residence_fiscale (235). metricool_posts : post LinkedIn « une bonne structure fiscale permet de développer et protéger son patrimoine » (eng_score 117).",
 src=[("service-public.gouv.fr F563 « IFI : personnes et biens concernés » (vérifié le 06/03/2026) : domicile fiscal à l'étranger, seuls les biens immobiliers situés en France et les parts de sociétés pour leur immobilier en France ; seuil 1 300 000 € au 1er janvier 2026 ; dettes déductibles si justifiées","https://www.service-public.gouv.fr/particuliers/vosdroits/F563"),
      ("service-public.gouv.fr F138 (vérifié le 06/03/2026) : imposition à partir de 800 000 € quand le patrimoine dépasse 1 300 000 €","https://www.service-public.gouv.fr/particuliers/vosdroits/F138")],
 photos="Pexels (Vincent Rivaud, Ivanna Lebediuk, Carl-Emil Jørgensen). Carte : Natural Earth.",
 body="L'impôt sur la fortune immobilière (IFI) quand ton domicile fiscal est à l'étranger :\n• seuls tes biens immobiliers situés en France sont imposables ; tes biens à l'étranger ne comptent pas ;\n• les parts de sociétés immobilières comptent pour l'immobilier qu'elles détiennent en France ;\n• même seuil que les résidents : 1 300 000 € de patrimoine net taxable au 1er janvier ;\n• au-dessus du seuil, l'impôt se calcule dès 800 000 € ;\n• les dettes liées à ces biens se déduisent, si tu les justifies.\n\nFais l'inventaire de ton immobilier français au 1er janvier.",
 srcline="Source : service-public.gouv.fr (F563, F138).",tags="#IFI #immobilier #patrimoine #francaisdeletranger #fynovates"),
'div10':dict(hook="Tu es gérant majoritaire de ta SARL et tu te verses des dividendes ? Au-delà de 10 %, tu paies des cotisations",
 yt="Gérant majoritaire de SARL : tes dividendes au-delà de 10 % soumis à cotisations",
 trace="remuneration_dirigeant (43 occurrences, vu le 15/12) et choix_de_structure (106, vu le 18/12) : objection « croire qu'il faut changer de structure pour payer moins ». metricool_posts : LinkedIn TVA/marge (eng_score 102).",
 src=[("Urssaf, « Déclaration de revenus 2026 des indépendants, notice explicative » (rubrique ZC) : part des dividendes supérieure à 10 % du capital social, des primes d'émission et des sommes versées en compte courant d'associé ; revenus et parts du conjoint ou partenaire pacsé et des enfants mineurs non émancipés pris en compte","https://www.urssaf.fr/files/live/sites/urssaffr/files/outils-documentation/formulaires-modeles/independant-notice-revenus-2026.pdf"),
      ("entreprendre.service-public.gouv.fr F36065 (vérifié le 26/04/2024) : gérant majoritaire au régime des indépendants, dividendes non soumis à cotisations s'ils ne dépassent pas 10 % ; dirigeant de SAS : dividendes non soumis à cotisations sociales","https://entreprendre.service-public.gouv.fr/vosdroits/F36065")],
 photos="Pexels (Polina Tankilevitch, Tara Winstead, Pavel Danilyuk). Carte : Natural Earth.",
 body="Gérant majoritaire de SARL ou d'EURL à l'impôt sur les sociétés : tu relèves du régime des indépendants.\n• Tes dividendes échappent aux cotisations sociales jusqu'à 10 % du capital social, des primes d'émission et des sommes en compte courant d'associé.\n• On compte aussi les parts de ton conjoint (ou partenaire de PACS) et de tes enfants mineurs.\n• Au-delà, les dividendes s'ajoutent à tes revenus soumis aux cotisations.\n• Exemple : 1 000 € de capital, rien en compte courant : seuls 100 € de dividendes y échappent.\n• Président de SAS : dividendes non soumis aux cotisations sociales.\n\nAvant de distribuer, calcule ton seuil de 10 %.",
 srcline="Sources : Urssaf (notice des revenus 2026 des indépendants) ; entreprendre.service-public.gouv.fr (F36065).",tags="#SARL #dividendes #entrepreneur #remuneration #fynovates"),
'autoliq':dict(hook="Tu factures un client professionnel ailleurs dans l'UE ? Ta facture part sans TVA, mais pas sans mention",
 yt="Client pro dans l'UE : facture hors taxe avec la mention autoliquidation",
 trace="tva (62 occurrences, vu le 15/12) et complexite_administrative (203, vu le 18/12) : douleur « la friction technique bloque tant que personne n'a montré la démarche » (16/12). metricool_posts : LinkedIn « combien de marge ta TVA te coûte » (eng_score 102).",
 src=[("impots.gouv, « Prestations entre assujettis » (MAJ le 13/02/2025) : client assujetti établi dans un autre État de l'UE, facture sans TVA avec la mention « autoliquidation », DES dans les dix jours du mois suivant l'exigibilité ; client hors UE, mention « TVA non applicable, art. 259-1 du CGI »","https://www.impots.gouv.fr/professionnel/prestations-entre-assujettis")],
 photos="Pexels (Viktorya Sergeeva, Mikhail Nilov, aleksandre lomadze). Carte : Natural Earth.",
 body="Tu factures une prestation de services à une entreprise établie dans un autre pays de l'UE :\n• pas de TVA française : facture hors taxe ;\n• mention obligatoire : « autoliquidation » ; la TVA est due par ton client ;\n• déclaration européenne de services (DES) dans les 10 jours du mois suivant.\n\nClient professionnel hors de l'UE : mention « TVA non applicable, art. 259-1 du CGI ».\n\nRelis tes modèles de facture avant ton prochain envoi.",
 srcline="Source : impots.gouv (prestations entre assujettis).",tags="#TVA #facturation #freelance #entrepreneur #fynovates"),
'retard':dict(hook="Tu as déposé ta déclaration de revenus en retard ? C'est 10 % de majoration, et ça peut monter à 40 %",
 yt="Déclaration de revenus en retard : 10 % de majoration, jusqu'à 40 %",
 trace="peur_du_controle (77 occurrences, vu le 17/12) et complexite_administrative (203). manual_feedback : format « 6 signaux d'alerte qui déclenchent un contrôle fiscal ».",
 src=[("service-public.gouv.fr F34175 « Impôt sur le revenu : quelles pénalités en cas de retard de déclaration ? » (vérifié le 05/06/2026) : 10 % ; 20 % si dépôt dans les 30 jours suivant une mise en demeure ; 40 % si non déposée dans les 30 jours ; 80 % en cas d'activité occulte ; intérêts de retard 0,20 % par mois (2,4 % par an)","https://www.service-public.gouv.fr/particuliers/vosdroits/F34175")],
 photos="Pexels (Leeloo The First, cottonbro studio). Carte : Natural Earth.",
 body="Déclaration de revenus déposée en retard :\n• 10 % de majoration sur ton impôt ;\n• 20 % si tu déclares dans les 30 jours suivant une mise en demeure ;\n• 40 % si tu ne déclares toujours pas dans ces 30 jours ;\n• 80 % en cas d'activité occulte, sans mise en demeure.\n\nEn plus : intérêts de retard de 0,20 % par mois, soit 2,4 % sur un an.\n\nNote la date limite de ta déclaration dès qu'elle est publiée.",
 srcline="Source : service-public.gouv.fr (F34175).",tags="#impots #declarationderevenus #fiscalite #entrepreneur #fynovates"),
'ret500':dict(hook="Tu vends ta société pour partir à la retraite ? 500 000 € de ta plus-value peuvent échapper à l'impôt sur le revenu",
 yt="Dirigeant de PME à la retraite : 500 000 € d'abattement sur ta plus-value",
 trace="revente (18 occurrences, vu le 18/12) : déclic « on valorise une boîte sur un multiple du résultat net » et douleur « ne pas savoir combien vaut sa société » (18/12).",
 src=[("impots.gouv, « Dirigeant de PME partant à la retraite, comment sera imposée la plus-value que je viens de réaliser ? » (modifié le 03/09/2026) : abattement fixe de 500 000 € (art. 150-0 D ter CGI) quel que soit le mode d'imposition, titres détenus depuis au moins un an, cessions entre le 1er janvier 2018 et le 31 décembre 2031, prélèvements sociaux dus sur le gain avant abattement","https://www.impots.gouv.fr/particulier/questions/dirigeant-de-pme-partant-la-retraite-comment-sera-imposee-la-plus-value-que-je")],
 photos="Pexels (Kampus Production). Carte : Natural Earth.",
 body="L'abattement fixe des dirigeants de PME qui partent à la retraite (art. 150-0 D ter du CGI) :\n• 500 000 € retirés de ta plus-value avant l'impôt sur le revenu ;\n• quel que soit ton mode d'imposition (flat tax ou barème) ;\n• titres détenus depuis au moins 1 an ;\n• cessions réalisées jusqu'au 31 décembre 2031 ;\n• les prélèvements sociaux restent dus sur tout le gain, avant abattement.\n\nD'autres conditions portent sur tes fonctions et ton départ à la retraite : vérifie-les avant de signer.",
 srcline="Source : impots.gouv (art. 150-0 D ter du CGI).",tags="#cession #entreprise #retraite #plusvalue #fynovates"),
}
posts={}
for k,m in M.items():
    hk=m['hook']; pt=f"🔴 {hk}.\n\n{m['body']}\n\n{m['srcline']}\nPhotos : {m['photos']}\n\n{m['tags']}"
    posts[k]=dict(text=pt,tiktok_title=hk,yt_title=m['yt'][:100])
    md=[f"# Short actu « {k} » (20/12/2026)","",f"**Hook à l'écran :** 🔴🇫🇷 | {hk}","","## Voix (une ligne = un plan)",""]
    md+= [f"{i+1}. {l}" for i,l in enumerate(S[k])]
    md+=["","## Trace FynoBrain","",m['trace'],"","## Sources officielles ("+LU+")",""]+[f"- {t} : {u}" for t,u in m['src']]
    md+=["","## Crédits","",f"Photos : {m['photos']} Voix off générée par IA (ElevenLabs).","","## Texte du post","","```",pt,"```",""]
    open(f"{OUT}/{k}_SCRIPT_ET_SOURCES.md","w").write('\n'.join(md))
json.dump(posts,open(f"{OUT}/posts8.json","w"),ensure_ascii=False,indent=1)
print('ok',len(posts))
