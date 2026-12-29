# Métadonnées des shorts actu du 29/12/2026 : hook, trace FynoBrain, sources officielles,
# crédits photo et texte du post Metricool. Écrit output/short_quotidien/2026-12-29/<clé>_SCRIPT_ET_SOURCES.md
# et posts17.json. Usage : python3 shorts17.py
import json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')
OUT=os.path.join(R,'output/short_quotidien/2026-12-29'); os.makedirs(OUT,exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts17.py')).read().split('ST=dict')[0].replace('D=sys.argv[1]',''))
LU='lues le 29/12/2026'
SP='https://www.service-public.gouv.fr/particuliers/vosdroits/'
M={
'vot27':dict(hook="Tu vis à l'étranger et tu veux voter à la présidentielle ? Tu as jusqu'au 5 mars pour t'inscrire",
 yt="Français de l'étranger : inscris-toi avant le 5 mars pour voter",
 trace="complexite_administrative (208 occurrences, vu le 24/12) : démarches faites seul, sans savoir quoi fournir ; choix_du_pays (105, vu le 17/12). Actualité : dates de la présidentielle avancées le 23/12/2026.",
 src=[("service-public.gouv.fr F34240 (vérifié le 23/12/2026) : inscription au plus tard le 5 mars 2027 ; cas particuliers jusqu'au 1er avril 2027",SP+"F34240"),
      ("service-public.gouv.fr A15053 (23/12/2026) : nouvelles dates, 11 et 25 avril 2027","https://www.service-public.gouv.fr/particuliers/actualites/A15053"),
      ("France Diplomatie, « Liste électorale consulaire » (mis à jour le 03/08/2026) : pas de double inscription consulat et commune ; radiation automatique de l'autre liste ; date limite au 6e vendredi avant le scrutin","https://www.diplomatie.gouv.fr/fr/services-aux-francaises-et-aux-francais/vie-administrative-et-elections/elections-a-l-etranger/liste-electorale-consulaire"),
      ("service-public.gouv.fr F16904 (vérifié le 06/11/2026) : inscription en ligne par le registre des Français établis hors de France, ou sur place avec identité et justificatif de résidence. Cette fiche affiche encore les anciennes dates du scrutin (18 avril et 2 mai) ; la date retenue est celle de la fiche F34240, plus récente",SP+"F16904")],
 photos="Pexels (Vinícius Vieira ft, Angela Roma). Carte : Natural Earth.",
 body="Voter depuis l'étranger en 2027 :\n• date limite d'inscription : le 5 mars 2027 ;\n• il faut être sur la liste électorale consulaire ;\n• impossible d'être inscrit au consulat et dans une commune en même temps : l'inscription au consulat te retire de l'autre liste ;\n• en ligne : avec le registre des Français établis hors de France ;\n• sur place : au consulat ou à l'ambassade, avec une pièce d'identité et un justificatif de résidence.\n\nCertaines situations donnent un délai plus long, par exemple avoir 18 ans après la date limite.\n\nVérifie ton inscription sur service-public.gouv.fr.",
 srcline="Sources : service-public.gouv.fr (F34240) ; diplomatie.gouv.fr.",tags="#francaisdeletranger #consulat #vote #demarches #fynovates"),
'platf':dict(hook="Tu es en micro-entreprise et tu passes par une plateforme ? Depuis janvier, elle doit prélever tes cotisations avant de te payer",
 yt="Micro-entreprise : la plateforme prélève tes cotisations depuis 2027",
 trace="plafond_micro (24 occurrences, vu le 24/12) : démarrer en micro pour tester ; mise_en_conformite (59, vu le 21/12). Actualité : prélèvement à la source par les plateformes au 01/01/2027. Angle différent des shorts cotis (assiette des cotisations) et dac7 (ventes transmises au fisc).",
 src=[("entreprendre.service-public.gouv.fr A18550 (mise à jour du 15/09/2026) : au 1er janvier 2027, les plateformes calculent et prélèvent les cotisations, les reversent à l'Urssaf et déclarent chaque mois le chiffre d'affaires, même en cas de déclaration trimestrielle","https://entreprendre.service-public.gouv.fr/actualites/A18550"),
      ("Bpifrance Création (01/12/2026, reprise de service-public du 17/11/2026) : le chiffre d'affaires réalisé par la plateforme n'est plus à déclarer ; attestation de l'Urssaf demandée par France Travail pour l'ARE","https://bpifrance-creation.fr/entrepreneur/actualites/micro-entrepreneurs-cotisations-sociales-prelevement-a-source-2027")],
 photos="Pexels (Phaeng _yo, Mizuno K). Carte : Natural Earth.",
 body="Micro-entreprise et plateformes numériques, depuis le 1er janvier 2027 :\n• la plateforme calcule tes cotisations sociales et les verse à l'Urssaf ;\n• elle les retire de ce qu'elle te paie ;\n• elle déclare ton chiffre d'affaires chaque mois, même si tu avais choisi le trimestre ;\n• tu n'as plus à déclarer ce chiffre d'affaires toi-même ;\n• tes clients hors plateforme : c'est toujours à toi de les déclarer.\n\nTu touches l'ARE ? France Travail demande l'attestation de chiffre d'affaires de l'Urssaf.\n\nVérifie les montants déclarés dans ton espace en ligne.",
 srcline="Sources : entreprendre.service-public.gouv.fr ; Bpifrance Création.",tags="#microentreprise #urssaf #freelance #autoentrepreneur #fynovates"),
'ape27':dict(hook="Tu as une entreprise en France ? Son code d'activité a changé depuis janvier. Et s'il est faux, c'est à toi de le signaler",
 yt="Ton code APE a changé en 2027 : vérifie-le",
 trace="complexite_administrative (208 occurrences, vu le 24/12) : être largué devant les numéros et les documents de sa propre société (pattern du 21/12). Actualité : NAF 2025 en vigueur au 01/01/2027.",
 src=[("Insee, « Code APE : vérifier, modifier, préparer le changement de 2027 » (mise à jour du 11/12/2026) : tous les codes changent au 1er janvier 2027, même sans changement d'activité ; consultation sur sirene.gouv.fr et demande de correction","https://www.insee.fr/fr/information/9167164"),
      ("Insee, communiqué du 14/01/2026 : micro-entrepreneurs compris ; pas de droit ni d'obligation supplémentaire","https://www.insee.fr/fr/information/8727948"),
      ("Insee, « Demander la modification du code APE » : révision possible si le code attribué n'est pas le bon","https://www.insee.fr/fr/information/7614104")],
 photos="Pexels (Mikhail Nilov, Lisa Fotios). Carte : Natural Earth.",
 body="Le code APE, c'est le code de ton activité principale :\n• depuis le 1er janvier 2027, toutes les entreprises françaises en ont un nouveau ;\n• les micro-entreprises aussi, même si l'activité n'a pas changé ;\n• l'Insee l'attribue automatiquement ;\n• il ne crée ni droit ni obligation en plus ;\n• pour le voir : sirene.gouv.fr, avec ton numéro Siren.\n\nIl ne correspond pas à ton activité principale ? Demande sa correction à l'Insee. Ton activité doit d'abord être bien déclarée.",
 srcline="Source : Insee (NAF 2025).",tags="#entreprise #codeAPE #microentreprise #insee #fynovates"),
'av60':dict(hook="Tu vis en France avec un compte à l'étranger jamais déclaré ? Si tu ne peux pas prouver d'où vient l'argent, il peut être taxé à 60 %",
 yt="Compte à l'étranger non déclaré : la taxe de 60 %",
 trace="peur_du_controle (80 occurrences, vu le 28/12) : crainte que l'administration sorte un jour la liste de tous les comptes (pattern du 17/12) ; banque_et_paiements (458, vu le 28/12). Angle différent du short reprise (délai de 10 ans).",
 src=[("Conseil constitutionnel, décision n° 2021-939 QPC du 15/10/2021 : texte des articles L. 23 C du LPF et 755 du CGI, déclarés conformes : délai de 60 jours, valeur la plus élevée connue sur 10 ans, patrimoine réputé acquis à titre gratuit","https://www.conseil-constitutionnel.fr/decision/2021/2021939QPC.htm"),
      ("Conseil constitutionnel, commentaire de la décision : taux le plus élevé du tableau III de l'article 777 du CGI, soit 60 %","https://www.conseil-constitutionnel.fr/sites/default/files/as/root/bank_mm/decisions/2021939qpc/2021939qpc_ccc.pdf")],
 photos="Pexels (Bobby Dimas, Vanessa Garcia). Carte : Natural Earth.",
 body="Compte à l'étranger non déclaré, ce que le fisc peut faire :\n• il suffit d'un oubli de déclaration au cours des 10 dernières années ;\n• il te demande l'origine de l'argent : tu as 60 jours pour répondre ;\n• sans réponse, ou sans justificatif suffisant, l'argent est traité comme reçu gratuitement ;\n• il est taxé à 60 %, sur la valeur la plus élevée connue en 10 ans, moins ce que tu as justifié ;\n• exemple : 50 000 € sans justificatif, 30 000 € de droits.\n\nTu peux toujours apporter la preuve de l'origine des fonds.\n\nDéclare tes comptes, et garde la preuve de chaque gros virement.",
 srcline="Source : Conseil constitutionnel, décision n° 2021-939 QPC (articles L. 23 C du LPF et 755 du CGI).",tags="#impots #compteetranger #controlefiscal #fiscalite #fynovates"),
'llc2':dict(hook="Vous êtes 2 associés dans une LLC américaine ? Une déclaration en retard peut coûter 520 $ par mois",
 yt="LLC à 2 associés : la déclaration à envoyer avant le 15 mars",
 trace="choix_de_structure (110 occurrences, vu le 24/12) : vouloir une LLC parce qu'un proche en a une (patterns du 21/12) ; revente (18, vu le 18/12) : entrepreneurs avec associés. Angle différent des shorts llc (formulaire 5472), fbarl et delax.",
 src=[("IRS, page « Limited liability company » : LLC à deux membres ou plus traitée comme un partnership, sauf option","https://www.irs.gov/businesses/small-businesses-self-employed/limited-liability-company-llc"),
      ("IRS, instructions du formulaire 1065 (exercice 2025) : date limite au 15e jour du 3e mois, 15 mars pour l'année civile ; pénalité par mois et par associé, 12 mois au maximum ; dispense sans revenu ni dépense","https://www.irs.gov/instructions/i1065"),
      ("IRS, Rev. Proc. 2025-32, section .55 : 260 $ pour les déclarations à déposer en 2027. Calcul : 260 x 2 = 520 $ par mois ; 260 x 2 x 12 = 6 240 $","https://www.irs.gov/pub/irs-drop/rp-25-32.pdf")],
 photos="Pexels (Mikhail Nilov, cottonbro studio). Carte : Natural Earth.",
 body="Une LLC avec 2 associés ou plus est en principe un « partnership » pour le fisc américain :\n• elle envoie sa propre déclaration, le formulaire 1065 ;\n• date limite : le 15 mars, si l'exercice suit l'année civile ;\n• retard en 2027 : 260 $ par mois et par associé, pendant 12 mois au maximum ;\n• exemple à 2 associés : 520 $ par mois, jusqu'à 6 240 $ ;\n• pas de déclaration si la LLC n'a eu ni revenu ni dépense dans l'année.\n\nLa règle change si la LLC a choisi d'être imposée comme une société classique. Un motif valable peut aussi annuler la pénalité.\n\nPrépare le formulaire, ou demande un délai avant la date limite (formulaire 7004).",
 srcline="Sources : IRS (Form 1065 ; Rev. Proc. 2025-32).",tags="#LLC #etatsunis #entrepreneur #associes #fynovates"),
'w8ben':dict(hook="Un client ou une plateforme américaine te demande un formulaire W-8BEN ? Si tu l'ignores, on peut te retenir 30 %",
 yt="W-8BEN : le formulaire qui t'évite une retenue de 30 %",
 trace="banque_et_paiements (458 occurrences, vu le 28/12) : ne pas savoir comment encaisser proprement (patterns du 18/12 et du 24/12) ; complexite_administrative (208, vu le 24/12).",
 src=[("IRS, instructions du formulaire W-8BEN : retenue de 30 % sur certains revenus de source américaine ; formulaire remis à celui qui paie, pas à l'IRS ; taux réduit avec une convention fiscale ; validité jusqu'au dernier jour de la 3e année civile suivante ; 30 jours pour signaler un changement de situation","https://www.irs.gov/instructions/iw8ben")],
 photos="Pexels (Snapwire, Ron Lach). Carte : Natural Earth.",
 body="Le formulaire W-8BEN, pour une personne qui n'est pas résidente fiscale américaine :\n• il concerne certains revenus de source américaine : dividendes, intérêts, loyers, droits d'auteur ;\n• sans lui, celui qui te paie peut devoir retenir 30 % ;\n• avec lui, tu peux demander un taux réduit, si ton pays a une convention fiscale avec les États-Unis ;\n• tu le donnes à celui qui te paie, pas au fisc américain ;\n• il est en général valable jusqu'à la fin de la 3e année après la signature.\n\nPour une société étrangère, c'est un autre formulaire : le W-8BEN-E.\n\nVérifie la date de ton dernier formulaire.",
 srcline="Source : IRS (Instructions for Form W-8BEN).",tags="#freelance #etatsunis #W8BEN #entrepreneur #fynovates"),
'san3m':dict(hook="Tu rentres vivre en France sans travail ? Tu peux rester 3 mois sans assurance maladie",
 yt="Retour en France : jusqu'à 3 mois sans assurance maladie",
 trace="choix_du_pays (105 occurrences, vu le 17/12) ; timing_structuration (145, vu le 24/12) : préparer les étapes d'un départ ou d'un retour. Angle différent des shorts vitale (carte Vitale au départ) et cfex (adhésion à la CFE).",
 src=[("service-public.gouv.fr F32824 (vérifié le 02/10/2025) : affiliation dès la 1re heure travaillée ; sinon 3 mois consécutifs de résidence en France, preuve par tout moyen (3 quittances de loyer) ; prestations de la CFE pendant 3 mois sous conditions ; allocations de chômage",SP+"F32824"),
      ("France Diplomatie, « Vous revenez d'un pays hors de l'Union européenne » (mis à jour le 04/08/2026) : droits échus du fait du départ ; CFE, 3 mois au maximum","https://www.diplomatie.gouv.fr/fr/services-aux-francaises-et-aux-francais/preparation-d-un-retour-en-france/assurance-maladie/vous-revenez-d-un-pays-hors-de-l-union-europeenne")],
 photos="Pexels (chickenbunny, Elina Volkova). Carte : Natural Earth.",
 body="Retour en France et assurance maladie :\n• tu reprends un travail : tu es couvert dès la première heure ;\n• sans travail : 3 mois de résidence d'affilée avant d'ouvrir tes droits ;\n• une preuve possible : 3 quittances de loyer ;\n• tu cotisais à la Caisse des Français de l'étranger : elle peut te couvrir pendant ces 3 mois, sous conditions ;\n• des allocations chômage françaises peuvent aussi ouvrir des droits.\n\nLes règles changent si tu rentres d'un pays d'Europe où tu gardes des droits, si tu es retraité, ou avec certaines conventions entre pays.\n\nPrévois une couverture avant de prendre ton billet.",
 srcline="Sources : service-public.gouv.fr (F32824) ; diplomatie.gouv.fr.",tags="#retourenfrance #assurancemaladie #sante #francaisdeletranger #fynovates"),
'media':dict(hook="Ta banque ne répond pas à ta réclamation ? Tu as un recours gratuit. Voilà comment l'utiliser",
 yt="Litige avec ta banque : le recours gratuit à connaître",
 trace="banque_et_paiements (458 occurrences, vu le 28/12) : comptes bloqués ou clôturés sans explication (patterns du 21/12 et du 17/12). Angle différent des shorts clot (clôture), dac (droit au compte) et vtrep (virement non autorisé).",
 src=[("service-public.gouv.fr F20523 « Médiateur bancaire » : gratuit ; réclamation écrite préalable ; sans réponse sous 2 mois, ou 15 jours pour un service de paiement ; saisine dans l'année de la réclamation ; solution sous 90 jours ; client non professionnel ; refus de prêt exclu",SP+"F20523")],
 photos="Pexels (Nicola Barts, Ron Lach). Carte : Natural Earth.",
 body="Le médiateur bancaire, étape par étape :\n1. tu fais une réclamation écrite à ta banque, et tu gardes une copie ;\n2. pas de réponse au bout de 2 mois, ou une réponse qui ne te convient pas : tu peux saisir le médiateur. Pour un service de paiement, c'est 15 jours ;\n3. tu as 1 an après ta réclamation pour le faire ;\n4. le médiateur a en principe 90 jours pour proposer une solution.\n\nC'est gratuit, et réservé aux clients non professionnels. Il ne traite pas les refus de prêt. Tu restes libre d'accepter sa solution ou non.\n\nSes coordonnées sont sur le site de ta banque et sur tes relevés.",
 srcline="Source : service-public.gouv.fr (F20523).",tags="#banque #reclamation #compte #mediateur #fynovates"),
'nais':dict(hook="Ton enfant va naître à l'étranger ? Pour le déclarer au consulat de France, tu as 15 jours. Parfois 30",
 yt="Naissance à l'étranger : 15 ou 30 jours pour le consulat",
 trace="complexite_administrative (208 occurrences, vu le 24/12) : blocage sur les délais et les bons documents (patterns du 17/12) ; choix_du_pays (105, vu le 17/12) : départ en couple ou en famille.",
 src=[("service-public.gouv.fr F961 « Déclaration de naissance », partie « À l'étranger » (vérifié le 18/06/2026) : 15 jours après l'accouchement, 30 jours hors d'Europe et dans une liste de pays d'Europe dont l'Espagne et le Portugal ; transcription sans délai ; enregistrement non obligatoire ; traduction assermentée",SP+"F961")],
 photos="Pexels (Jonathan Borba, Laurissa Booyse). Carte : Natural Earth.",
 body="Déclarer une naissance au consulat de France :\n• délai de base : 15 jours après l'accouchement ;\n• 30 jours hors d'Europe, et dans certains pays d'Europe comme l'Espagne et le Portugal ;\n• c'est possible seulement si la loi du pays le permet. Sinon, tu passes d'abord par l'état civil local ;\n• ensuite, tu demandes la transcription de l'acte. Il n'y a pas de date limite ;\n• ce n'est pas obligatoire, mais ça permet d'avoir un acte de naissance français.\n\nUn acte en langue étrangère doit être traduit par un traducteur assermenté. Une apostille ou une légalisation peut aussi être demandée.\n\nRenseigne-toi auprès du consulat avant la naissance.",
 srcline="Source : service-public.gouv.fr (F961).",tags="#naissance #consulat #famille #francaisdeletranger #fynovates"),
'ltd14':dict(hook="Tu as une LTD anglaise et tu déménages ? Tu as 14 jours pour prévenir le registre des sociétés",
 yt="LTD anglaise : 14 jours pour signaler ton déménagement",
 trace="choix_de_structure (110 occurrences, vu le 24/12) : société qui te suit d'un pays à l'autre (pattern du 17/12) ; banque_et_paiements (458, vu le 28/12) : peur de tout refaire à chaque changement de pays (pattern du 04/12). Angle différent des shorts confs (déclaration annuelle) et adrs (adresse de la société).",
 src=[("GOV.UK, « Running a limited company: Company information you must report » : 14 jours pour les changements de dirigeants ou de leurs coordonnées, et pour les personnes qui contrôlent la société (plus de 25 % des parts ou des droits de vote) ; un mois pour l'émission de parts ; service en ligne","https://www.gov.uk/running-a-limited-company/company-changes-you-must-report")],
 photos="Pexels (Sena Aykut, cottonbro studio). Carte : Natural Earth.",
 body="Ce que tu dois signaler à Companies House, le registre britannique :\n• nouvelle adresse d'un dirigeant : 14 jours ;\n• dirigeant qui arrive ou qui s'en va : 14 jours ;\n• changement pour une personne qui contrôle la société, par exemple avec plus de 25 % des parts : 14 jours ;\n• nouvelles parts émises : 1 mois.\n\nPour changer l'adresse de la société elle-même, le changement compte seulement une fois enregistré.\n\nTout se fait en ligne. Pense aussi à prévenir le fisc britannique (HMRC) si les coordonnées de la société changent.\n\nVérifie aujourd'hui l'adresse qui est enregistrée.",
 srcline="Source : GOV.UK (Running a limited company).",tags="#LTD #royaumeuni #dirigeant #entrepreneur #fynovates"),
}
posts={}
for k,m in M.items():
    hk=m['hook']; pt=f"🔴 {hk}.\n\n{m['body']}\n\n{m['srcline']}\nPhotos : {m['photos']}\n\n{m['tags']}"
    posts[k]=dict(text=pt,tiktok_title=hk,yt_title=m['yt'][:100])
    md=[f"# Short actu « {k} » (29/12/2026)","",f"**Hook à l'écran :** 🔴🇫🇷 | {hk}","","## Voix (une ligne = un plan)",""]
    md+= [f"{i+1}. {l}" for i,l in enumerate(S[k])]
    md+=["","## Trace FynoBrain","",m['trace'],"","## Sources officielles ("+LU+")",""]+[f"- {t} : {u}" for t,u in m['src']]
    md+=["","## Crédits","",f"Photos : {m['photos']} Voix off générée par IA (ElevenLabs).","","## Texte du post","","```",pt,"```",""]
    open(f"{OUT}/{k}_SCRIPT_ET_SOURCES.md","w").write('\n'.join(md))
json.dump(posts,open(f"{OUT}/posts17.json","w"),ensure_ascii=False,indent=1)
print('ok',len(posts))
