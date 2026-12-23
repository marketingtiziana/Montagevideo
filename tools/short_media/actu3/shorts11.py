# Métadonnées des shorts actu du 23/12/2026 : hook, trace FynoBrain, sources officielles,
# crédits photo et texte du post Metricool. Écrit output/short_quotidien/2026-12-23/<clé>_SCRIPT_ET_SOURCES.md
# et posts11.json. Usage : python3 shorts11.py
import json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')
OUT=os.path.join(R,'output/short_quotidien/2026-12-23'); os.makedirs(OUT,exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts11.py')).read().split('ST=dict')[0].replace('D=sys.argv[1]',''))
LU='lues le 23/12/2026'
M={
'boi':dict(hook="Tu as une LLC américaine ? Une déclaration obligatoire a été supprimée pour de bon",
 yt="LLC américaine : la déclaration des bénéficiaires effectifs est supprimée",
 trace="choix_de_structure (109 occurrences, vu le 21/12) : « mon pote a une LLC, j'en veux une aussi » ; cout_et_frais (77, vu le 21/12) : peur des frais cachés. call_insights du 21/12 : « le vrai coût d'une structure ». Angle différent du short llc (amende du formulaire 5472).",
 src=[("FinCEN, page BOI (alerte mise à jour le 11/08/2026) : règle finale du 11/08/2026, en vigueur le 14/08/2026 ; sociétés créées aux États-Unis exemptées ; les sociétés étrangères enregistrées aux États-Unis restent visées, sauf exemption","https://www.fincen.gov/boi"),
      ("IRS, instructions du formulaire 5472 : LLC à associé unique étranger concernée ; pénalité de 25 000 $","https://www.irs.gov/instructions/i5472")],
 photos="Pexels (G Media Malta, Vladimir Gladkov, Mikhail Nilov). Carte : Natural Earth.",
 body="La déclaration des bénéficiaires effectifs (BOI) demandait au FinCEN qui contrôle chaque société.\n• règle définitive en vigueur depuis le 14 août 2026 ;\n• sociétés créées aux États-Unis : exemptées ;\n• sociétés étrangères enregistrées aux États-Unis : elles peuvent rester concernées ;\n• ta LLC garde ses obligations fiscales : si tu en es l'unique associé et que tu n'es pas américain, le formulaire 5472 reste à déposer quand tu fais des opérations avec elle.\n\nOn te facture encore ce formulaire ? Demande à qui il est envoyé, et pourquoi.",
 srcline="Sources : FinCEN (fincen.gov/boi) ; IRS (instructions du formulaire 5472).",tags="#LLC #etatsunis #entrepreneur #societe #fynovates"),
'ein':dict(hook="Tu paies pour obtenir l'EIN de ta LLC ? Le fisc américain le donne gratuitement",
 yt="EIN de ta LLC : le numéro est gratuit auprès de l'IRS",
 trace="complexite_administrative (207 occurrences, vu le 21/12) : se sentir largué devant les documents de sa société (EIN, numéros) ; cout_et_frais (77, vu le 21/12). call_insights du 17/12 : « ce qui est inclus et les frais cachés ».",
 src=[("IRS, « Get an employer identification number » (revu le 23/12/2026) : gratuit, « You never have to pay a fee for an EIN » ; demande en ligne : activité principale aux États-Unis et SSN ou ITIN ; sinon fax ou courrier","https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number"),
      ("IRS, instructions du formulaire SS-4 : téléphone réservé aux entités créées hors des États-Unis ; fax : en général sous 4 jours ouvrés","https://www.irs.gov/instructions/iss4")],
 photos="Pexels (E McDonnell, Laura Tancredi). Carte : Natural Earth.",
 body="L'EIN est le numéro fiscal de ta société américaine. L'IRS le délivre sans frais.\n• demande en ligne : il faut un numéro fiscal américain (SSN ou ITIN) et une activité principale aux États-Unis ;\n• sinon : formulaire SS-4, par fax ou par courrier ;\n• par fax, réponse en général sous 4 jours ouvrés ;\n• un prestataire peut facturer son aide, mais le numéro, lui, est gratuit.\n\nDemande le détail de ce que tu paies, et garde ta lettre de confirmation.",
 srcline="Source : IRS (irs.gov, page EIN et instructions du formulaire SS-4).",tags="#LLC #EIN #entrepreneur #societe #fynovates"),
'ltds':dict(hook="Tu as plusieurs sociétés pour payer moins d'impôt ? En Angleterre, le taux réduit se divise",
 yt="Plusieurs LTD : le seuil du taux réduit à 19 % se divise",
 trace="choix_de_structure (109 occurrences, vu le 21/12) : « un pote a une LTD, je veux la même » ; confusion LLC ou LTD (17/12). Angle différent des shorts ukid, dorm et strk.",
 src=[("GOV.UK, « Corporation Tax rates » : 19 % jusqu'à 50 000 £ de bénéfice, 25 % au-delà de 250 000 £, dégressif entre les deux","https://www.gov.uk/corporation-tax-rates"),
      ("GOV.UK, « Corporation Tax Marginal Relief » : avec 3 autres sociétés associées, seuils divisés par 4 : 12 500 £ et 62 500 £","https://www.gov.uk/guidance/corporation-tax-marginal-relief"),
      ("HMRC, CTM03940 : sociétés associées = contrôle par la même personne, quelle que soit la résidence fiscale ; société sans activité ignorée","https://www.gov.uk/hmrc-internal-manuals/company-taxation-manual/ctm03940")],
 photos="Pexels (Grzegorz Kowalczyk, Ellie Burgin). Carte : Natural Earth.",
 body="L'impôt sur les sociétés au Royaume-Uni :\n• 19 % jusqu'à 50 000 £ de bénéfice ;\n• 25 % au-delà de 250 000 £, avec un taux progressif entre les deux ;\n• ces seuils sont divisés entre tes sociétés associées ;\n• associées : l'une contrôle l'autre, ou la même personne contrôle les deux ;\n• 4 sociétés : le premier seuil tombe à 12 500 £ ;\n• une société résidente d'un autre pays compte aussi ; une société sans aucune activité est ignorée.\n\nAvant d'en créer une de plus, compte celles que tu contrôles déjà.",
 srcline="Source : GOV.UK (Corporation Tax ; HMRC, CTM03940).",tags="#LTD #royaumeuni #entrepreneur #societe #fynovates"),
'nosta':dict(hook="Tu encaisses des clients en France sans avoir de statut ? Ça porte un nom : travail dissimulé",
 yt="Encaisser sans statut en France : jusqu'à 45 000 € d'amende",
 trace="complexite_administrative (207 occurrences, vu le 21/12) : « j'ai encaissé sans statut, maintenant je suis largué » (2 occurrences, vu le 21/12), pattern récent le plus fréquent.",
 src=[("entreprendre.service-public.gouv.fr F31490 « Sanctions en cas de travail illégal » (vérifié le 03/07/2026) : absence d'immatriculation = dissimulation d'activité ; jusqu'à 3 ans d'emprisonnement et 45 000 € d'amende ; majoration de 35 % des cotisations redressées ; interdiction d'exercer 5 ans maximum","https://entreprendre.service-public.gouv.fr/vosdroits/F31490")],
 photos="Pexels (Cédric, Pavel Danilyuk). Carte : Natural Earth.",
 body="Exercer une activité sans la déclarer, c'est du travail dissimulé par dissimulation d'activité. Les risques :\n• jusqu'à 3 ans de prison et 45 000 € d'amende ;\n• un redressement des cotisations qui auraient dû être versées ;\n• une majoration de 35 % de ces cotisations ;\n• une interdiction d'exercer, 5 ans maximum.\n\nTes clients paient déjà ? Déclare ton activité sur le guichet des formalités des entreprises (formalites.entreprises.gouv.fr).",
 srcline="Source : entreprendre.service-public.gouv.fr (F31490).",tags="#freelance #entrepreneur #microentreprise #urssaf #fynovates"),
'ficp':dict(hook="Tu vis à l'étranger avec un crédit impayé en France ? Tu peux être fiché à la Banque de France",
 yt="Crédit impayé en France : fiché FICP, même en vivant à l'étranger",
 trace="banque_et_paiements (454 occurrences, 1er thème, vu le 21/12) : douleur « compte clôturé et impossible de rouvrir car la personne est fichée » (21/12) ; credit_immobilier (29, vu le 17/12).",
 src=[("service-public.gouv.fr F17608 « FICP » (vérifié le 09/12/2026) : Français habitant à l'étranger inclus ; 2 mensualités consécutives ; découvert d'au moins 500 € non régularisé 60 jours après mise en demeure ; 30 jours pour régulariser ; 5 ans maximum ; suppression anticipée après paiement ; relevé auprès de la Banque de France","https://www.service-public.gouv.fr/particuliers/vosdroits/F17608")],
 photos="Pexels (kaboompics, Mikhail Nilov). Carte : Natural Earth.",
 body="Le FICP recense les incidents de remboursement des crédits aux particuliers. Il vise aussi les Français qui habitent à l'étranger.\n• crédit : 2 mensualités impayées d'affilée ;\n• découvert : au moins 500 €, non régularisés 60 jours après la mise en demeure ;\n• la banque te prévient : 30 jours pour régulariser ;\n• sinon, inscription pour 5 ans maximum ;\n• si tu rembourses, l'inscription est supprimée plus tôt.\n\nPour savoir si tu y figures, demande ton relevé à la Banque de France (en ligne, sur place ou par courrier).",
 srcline="Source : service-public.gouv.fr (F17608).",tags="#banque #credit #francaisdeletranger #finances #fynovates"),
'rfisc':dict(hook="Tu vis à Dubaï ou à Londres et tu vends un bien en France ? Il te faut peut-être un représentant fiscal",
 yt="Vendre en France depuis Dubaï ou Londres : le représentant fiscal",
 trace="residence_fiscale (235 occurrences, vu le 18/12) et choix_du_pays (105, vu le 17/12). Angle différent des shorts pvnr (exonération de 150 000 €) et rp (délai de vente).",
 src=[("impots.gouv, « Dois-je désigner un représentant fiscal ? » (modifié le 27/01/2026) : obligation et 3 dispenses (UE, Islande, Norvège ; prix jusqu'à 150 000 € par cédant ; exonération totale par la durée de détention) ; qui peut représenter ; notaires et avocats exclus","https://www.impots.gouv.fr/international-particulier/questions/je-vends-un-bien-immobilier-en-france-ou-je-suis-non-resident"),
      ("BOFiP BOI-RFPI-PVINR-30-20 (en vigueur depuis le 22/01/2025) : impôt acquitté sous la responsabilité du représentant","https://bofip.impots.gouv.fr/bofip/7560-PGP.html")],
 photos="Pexels (Çisellee, RDNE Stock project). Carte : Natural Earth.",
 body="Vendre un bien immobilier en France quand tu vis hors de l'Union européenne : la règle, c'est de désigner un représentant fiscal, qui répond du paiement de l'impôt sur la plus-value.\n\nTu en es dispensé si :\n• tu vis dans l'UE, en Islande ou en Norvège ;\n• ou le prix de vente ne dépasse pas 150 000 € (par vendeur) ;\n• ou la plus-value est totalement exonérée par la durée de détention (22 ans pour l'impôt, 30 ans pour les prélèvements sociaux).\n\nQui peut l'être : un organisme accrédité, une banque exerçant en France, ou l'acheteur domicilié en France. Pas ton notaire.\n\nRègle ce point avant de signer.",
 srcline="Sources : impots.gouv ; BOFiP (BOI-RFPI-PVINR-30-20).",tags="#immobilier #plusvalue #nonresident #francaisdeletranger #fynovates"),
'cvie':dict(hook="Tu touches ta retraite française à l'étranger ? Un seul papier oublié, et elle peut s'arrêter",
 yt="Retraite à l'étranger : le certificat de vie à renvoyer sous 1 mois",
 trace="choix_du_pays (105 occurrences, vu le 17/12) et complexite_administrative (207, vu le 21/12) : blocage sur une formalité oubliée. Sujet gardé en réserve le 22/12.",
 src=[("service-public.gouv.fr F2543 « Retraité vivant à l'étranger : certificat de vie » (vérifié le 01/12/2026) : preuve d'existence chaque année ; un seul certificat ; 1 mois à partir de la notification ; suspension possible ; application biométrique gratuite « Mon certificat de vie »","https://www.service-public.gouv.fr/particuliers/vosdroits/F2543")],
 photos="Pexels (Ezgi Kaya, SHVETS production). Carte : Natural Earth.",
 body="Le certificat de vie prouve à tes caisses de retraite françaises que tu es toujours en vie.\n• il peut t'être demandé chaque année, quelle que soit ta nationalité ;\n• tu as 1 mois pour le renvoyer, à partir de la notification ;\n• passé ce délai, le versement de ta pension peut être suspendu ;\n• un seul certificat suffit pour toutes tes caisses ;\n• il peut se faire sur téléphone, avec l'application gratuite « Mon certificat de vie ».\n\nVérifie l'e-mail et l'adresse enregistrés sur ton compte retraite (info-retraite.fr). Et préviens tes parents, s'ils sont concernés.",
 srcline="Source : service-public.gouv.fr (F2543).",tags="#retraite #francaisdeletranger #retraitealetranger #pension #fynovates"),
'lep':dict(hook="Tu quittes la France avec un livret d'épargne populaire ? Ta banque doit le fermer",
 yt="Quitter la France avec un LEP : ta banque doit le fermer",
 trace="residence_fiscale (235 occurrences, vu le 18/12) et banque_et_paiements (454, vu le 21/12) : que devient ce qu'on garde en France après le départ. Suite logique du short pea.",
 src=[("service-public.gouv.fr F2367 « LEP » (vérifié le 01/08/2026) : être fiscalement domicilié en France pour ouvrir et détenir un LEP ; clôture d'office si la condition de domicile fiscal n'est plus remplie","https://www.service-public.gouv.fr/particuliers/vosdroits/F2367"),
      ("service-public.gouv.fr F2368 « LDDS » (vérifié le 01/08/2026) : domicile fiscal en France pour ouvrir","https://www.service-public.gouv.fr/particuliers/vosdroits/F2368")],
 photos="Pexels (cottonbro studio). Carte : Natural Earth.",
 body="Ton épargne réglementée quand tu pars vivre à l'étranger :\n• LEP : il faut être fiscalement domicilié en France pour l'ouvrir et pour le garder ;\n• si tu ne remplis plus cette condition, la banque a l'obligation de le clôturer ;\n• LDDS : il faut avoir son domicile fiscal en France pour l'ouvrir.\n\nAvant de partir, liste tes livrets, et déclare ta nouvelle résidence fiscale à ta banque.",
 srcline="Source : service-public.gouv.fr (F2367 et F2368).",tags="#epargne #LEP #banque #francaisdeletranger #fynovates"),
'cparts':dict(hook="Tu rachètes les parts de ton associé ? En SARL, l'État prend 3 %. En SAS, 0,1 %",
 yt="Racheter les parts d'un associé : 3 % en SARL, 0,1 % en SAS",
 trace="revente (18 occurrences, vu le 18/12) : « mes associés veulent partir, aucune idée de ce que je dois proposer » (18/12). call_insights du 18/12 : « valoriser et vendre son business ».",
 src=[("entreprendre.service-public.gouv.fr F36015 « Cession de parts sociales de SARL » (vérifié le 22/07/2026) : 3 % après abattement de 23 000 € au prorata ; exemple 50 % des parts pour 100 000 € : 2 655 € ; à la charge de l'acheteur en principe ; enregistrement sous 1 mois","https://entreprendre.service-public.gouv.fr/vosdroits/F36015"),
      ("impots.gouv, « Cession de droits sociaux » : actions 0,1 % ; parts sociales 3 % ; sociétés à prépondérance immobilière 5 % ; délai d'un mois. L'exemple SAS (100 €) est le calcul 100 000 € × 0,1 %","https://www.impots.gouv.fr/professionnel/cession-de-droits-sociaux")],
 photos="Pexels (RDNE Stock project, Yan Krukau). Carte : Natural Earth.",
 body="Les droits d'enregistrement, quand tu rachètes des titres :\n• parts de SARL : 3 % du prix, après un abattement de 23 000 € calculé au prorata des parts achetées ;\n• exemple : 50 % des parts pour 100 000 €, soit 2 655 € ;\n• actions de SAS non cotée : 0,1 %, soit 100 € pour le même prix ;\n• sociétés à prépondérance immobilière : 5 % ;\n• en principe, c'est l'acheteur qui paie ;\n• l'acte s'enregistre dans le mois.\n\nPrévois ces droits avant de fixer le prix.",
 srcline="Sources : entreprendre.service-public.gouv.fr (F36015) ; impots.gouv.",tags="#SARL #SAS #associes #entrepreneur #fynovates"),
'impat':dict(hook="Tu vis à l'étranger depuis plus de 5 ans et une entreprise te recrute en France ? Une partie de ton salaire peut être exonérée",
 yt="Recruté en France depuis l'étranger : le régime des impatriés",
 trace="timing_structuration (143 occurrences, vu le 17/12) et residence_fiscale (235, vu le 18/12) : préparer son changement de pays avant de l'activer, ici dans le sens du retour.",
 src=[("impots.gouv, « Le régime des impatriés » (modifié le 08/04/2026 ; CGI, art. 155 B) : 5 années civiles hors de France ; jusqu'au 31 décembre de la 8e année suivant la prise de fonctions ; prime d'impatriation exonérée, option forfaitaire de 30 % ; 50 % de certains revenus de capitaux mobiliers étrangers ; exclu si la personne vient de sa propre initiative ; rémunération de référence","https://www.impots.gouv.fr/international-particulier/le-regime-des-impatries")],
 photos="Pexels (David Lago Rodríguez, Rt Joel). Carte : Natural Earth.",
 body="Le régime des impatriés (art. 155 B du CGI) :\n• ne pas avoir été domicilié fiscalement en France pendant les 5 années civiles avant ta prise de poste ;\n• être recruté depuis l'étranger par une entreprise établie en France ;\n• durée : jusqu'au 31 décembre de la 8e année suivant la prise de poste ;\n• prime d'impatriation exonérée d'impôt sur le revenu, évaluée sur option à 30 % de la rémunération ;\n• 50 % de certains revenus étrangers exonérés, comme les dividendes, sous conditions ;\n• le salaire qui reste imposable doit être au moins égal à celui d'un poste comparable.\n\nTu rentres de ta propre initiative ? Tu n'y as pas droit. Négocie ton contrat avant de revenir.",
 srcline="Source : impots.gouv (Le régime des impatriés).",tags="#retourenfrance #impatries #fiscalite #francaisdeletranger #fynovates"),
}
posts={}
for k,m in M.items():
    hk=m['hook']; pt=f"🔴 {hk}.\n\n{m['body']}\n\n{m['srcline']}\nPhotos : {m['photos']}\n\n{m['tags']}"
    posts[k]=dict(text=pt,tiktok_title=hk,yt_title=m['yt'][:100])
    md=[f"# Short actu « {k} » (23/12/2026)","",f"**Hook à l'écran :** 🔴🇫🇷 | {hk}","","## Voix (une ligne = un plan)",""]
    md+= [f"{i+1}. {l}" for i,l in enumerate(S[k])]
    md+=["","## Trace FynoBrain","",m['trace'],"","## Sources officielles ("+LU+")",""]+[f"- {t} : {u}" for t,u in m['src']]
    md+=["","## Crédits","",f"Photos : {m['photos']} Voix off générée par IA (ElevenLabs).","","## Texte du post","","```",pt,"```",""]
    open(f"{OUT}/{k}_SCRIPT_ET_SOURCES.md","w").write('\n'.join(md))
json.dump(posts,open(f"{OUT}/posts11.json","w"),ensure_ascii=False,indent=1)
print('ok',len(posts))
