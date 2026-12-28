# Métadonnées des shorts actu du 21/12/2026 : hook, trace FynoBrain, sources officielles,
# crédits photo et texte du post Metricool. Écrit output/short_quotidien/2026-12-21/<clé>_SCRIPT_ET_SOURCES.md
# et posts9.json. Usage : python3 shorts8.py
import json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')
OUT=os.path.join(R,'output/short_quotidien/2026-12-21'); os.makedirs(OUT,exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts9.py')).read().split('ST=dict')[0].replace('D=sys.argv[1]',''))
LU='lues le 21/12/2026'
M={
'rp':dict(hook="Tu pars vivre à l'étranger et tu mets ta maison en vente ? Pour garder l'exonération, tu as en principe 1 an",
 yt="Tu pars à l'étranger et tu vends ta maison : 1 an en principe pour garder l'exonération",
 trace="residence_fiscale (235 occurrences, 2e thème, vu le 18/12) et timing_structuration (143, vu le 17/12) : déclic « créer la structure maintenant et activer le départ plus tard » (7). daily_ideas : « croire qu'on est parti alors qu'on reste résident » (15/12).",
 src=[("BOFiP BOI-RFPI-PVI-10-40-10 (rescrit intégré le 27/06/2023) : exonération de la résidence principale au jour de la cession (CGI, art. 150 U, II-1°) ; logement libéré avant la vente : exonération maintenue si la cession intervient dans un délai normal et si le logement n'a été ni loué ni occupé gratuitement ; « dans un contexte économique normal, un délai d'une année constitue en principe le délai maximal » ; diligences du vendeur (mise en vente, prix, marché local) prises en compte","https://bofip.impots.gouv.fr/bofip/4307-PGP.html")],
 photos="Pexels (Pavel Danilyuk, cottonbro studio). Carte : Natural Earth.",
 body="Plus-value sur ta résidence principale : exonérée, si c'est encore ta résidence principale au jour de la vente.\n\nTu as déjà déménagé ?\n• l'exonération reste acquise si la vente intervient dans un délai normal ;\n• dans un contexte économique normal, ce délai est en principe d'1 an maximum ;\n• entre-temps, le logement ne doit être ni loué, ni occupé gratuitement, même par ta famille ;\n• le fisc regarde tes démarches : annonces, agence, prix demandé.\n\nMets ton bien en vente dès ton départ, et garde la preuve de chaque démarche.",
 srcline="Source : BOFiP (BOI-RFPI-PVI-10-40-10 ; CGI, art. 150 U).",tags="#immobilier #plusvalue #residenceprincipale #francaisdeletranger #fynovates"),
'micro':dict(hook="Tu es en micro-entreprise et ton chiffre d'affaires explose ? Au-delà de 83 600 €, ton régime peut sauter",
 yt="Micro-entreprise : au-delà de 83 600 € deux ans de suite, tu passes au réel",
 trace="plafond_micro (23 occurrences, vu le 17/12) ; formulation « j'ai gardé ma micro en France, par habitude » (18/12) ; complexite_administrative (203).",
 src=[("entreprendre.service-public.gouv.fr F32353 « Quelles conséquences pour un micro-entrepreneur qui dépasse les seuils de chiffre d'affaires ? » (vérifié le 21/02/2026) : seuils 2026 de 83 600 € (prestations de services et libéral) et 203 100 € (ventes) ; sortie du régime après 2 années consécutives de dépassement, le 1er janvier suivant ; régime réel, obligations comptables supplémentaires, régime social de l'entrepreneur individuel","https://entreprendre.service-public.gouv.fr/vosdroits/F32353")],
 photos="Pexels (Mikhail Nilov, kaboompics). Carte : Natural Earth.",
 body="Les plafonds de la micro-entreprise (chiffre d'affaires encaissé) :\n• prestations de services et activités libérales : 83 600 € ;\n• vente de marchandises : 203 100 €.\n\n• Dépasser une seule année ne te fait pas sortir du régime.\n• Deux années de suite : tu passes au régime réel dès le 1er janvier de l'année qui suit.\n• Avec des obligations comptables plus lourdes et un autre régime social.\n\nSurveille ton chiffre d'affaires encaissé chaque trimestre.",
 srcline="Source : entreprendre.service-public.gouv.fr (F32353).",tags="#microentreprise #autoentrepreneur #entrepreneur #fiscalite #fynovates"),
'rescrit':dict(hook="Tu as un doute sur ta situation fiscale ? Tu peux poser la question au fisc, et sa réponse l'engage",
 yt="Un doute fiscal ? Le rescrit : le fisc répond en 3 mois et sa réponse l'engage",
 trace="confiance_prestataire (215 occurrences, vu le 18/12) et peur_du_controle (77, vu le 17/12) : déclic « être accompagné en direct plutôt que seul avec un PDF » (18/12). manual_feedback : hook validé « identification + vérité tranchée + promesse précise ».",
 src=[("impots.gouv, « Le rescrit fiscal » (modifié le 24/11/2025) : ouvert aux professionnels et aux particuliers ; présentation complète et sincère ; délai de réponse de 3 mois pour un rescrit général ; la prise de position engage l'administration et limite son droit de remettre en cause la situation (BOI-SJ-RES-10)","https://www.impots.gouv.fr/professionnel/le-rescrit-fiscal"),
      ("BOFiP BOI-SJ-RES-10-20-10 : le délai court à compter de la réception d'une demande complète","https://bofip.impots.gouv.fr/bofip/631-PGP.html")],
 photos="Pexels (Mizuno K, cottonbro studio). Carte : Natural Earth.",
 body="Le rescrit fiscal : tu poses ta question au fisc, par écrit.\n• Ouvert aux particuliers comme aux professionnels ;\n• tu présentes ta situation de manière complète et sincère ;\n• rescrit général : 3 mois pour répondre, à partir d'un dossier complet ;\n• sa réponse engage l'administration et limite son droit de remettre en cause ta situation, si tu suis la position donnée.\n\nUne question qui te bloque ? Pose-la par écrit, avant d'agir.",
 srcline="Sources : impots.gouv (le rescrit fiscal) ; BOFiP (BOI-SJ-RES-10).",tags="#impots #rescrit #fiscalite #entrepreneur #fynovates"),
'airbnb':dict(hook="Tu loues ton appartement en France en meublé de tourisme ? Non classé, ton abattement n'est que de 30 %",
 yt="Meublé de tourisme non classé : micro jusqu'à 15 000 € et 30 % d'abattement",
 trace="residence_fiscale (235 occurrences) et cout_et_frais (76, vu le 17/12) : objection « besoin de connaître le coût total exact ». choix_du_pays (105). metricool_posts : LinkedIn « une bonne structure fiscale permet de développer et protéger son patrimoine » (eng_score 117).",
 src=[("service-public.gouv.fr F32744 « Location meublée : comment déclarer les revenus ? » (vérifié le 15/04/2026) : revenus 2026, meublé de tourisme non classé : micro-BIC jusqu'à 15 000 € de recettes, abattement de 30 % ; classé : micro-BIC jusqu'à 83 600 €, abattement de 50 % ; au-delà de 15 000 € (non classé), régime réel avec déduction des frais et charges","https://www.service-public.gouv.fr/particuliers/vosdroits/F32744")],
 photos="Pexels (Juan Tapias, Andrea Davis, Chris F). Carte : Natural Earth.",
 body="Meublé de tourisme en France, revenus 2026 :\n• non classé : régime micro seulement jusqu'à 15 000 € de recettes, avec un abattement de 30 % ;\n• classé : micro jusqu'à 83 600 €, avec un abattement de 50 % ;\n• non classé au-delà de 15 000 € : régime réel, tu déduis tes frais et charges réels.\n\nVérifie le classement de ton meublé avant ta prochaine déclaration.",
 srcline="Source : service-public.gouv.fr (F32744).",tags="#immobilier #locationmeublee #meubledetourisme #fiscalite #fynovates"),
'esfp':dict(hook="Tu reçois un avis de contrôle fiscal sur ta situation personnelle ? En principe, il ne peut pas durer plus d'1 an",
 yt="Contrôle fiscal de ta situation personnelle : 1 an maximum, en principe",
 trace="peur_du_controle (77 occurrences, vu le 17/12). manual_feedback : « 6 signaux d'alerte qui déclenchent un contrôle fiscal » et hook « tu es déjà dans les radars du fisc » (37 000 vues). metricool_posts : « 63 % des contrôles sont déclenchés… » (1,2 M de vues, compte 6343077).",
 src=[("BOFiP BOI-CF-PGR-20-30 (examen contradictoire de situation fiscale personnelle) : durée limitée à 1 an (LPF, art. L. 12), du jour de réception de l'avis d'ESFP à l'envoi de la proposition de rectification ; prorogation notamment pour obtenir les relevés de compte non produits dans les 60 jours ; délai porté à 2 ans en cas d'activité occulte","https://bofip.impots.gouv.fr/bofip/243-PGP.html")],
 photos="Pexels (Leeloo The First, Polina Tankilevitch). Carte : Natural Earth.",
 body="L'examen contradictoire de situation fiscale personnelle (ESFP) :\n• il commence à la réception de l'avis d'examen ;\n• sa durée est limitée à 1 an, jusqu'à l'envoi de la proposition de rectification ;\n• il peut être prolongé, par exemple le temps d'obtenir tes relevés bancaires si tu ne les fournis pas dans les 60 jours ;\n• il passe à 2 ans si le fisc découvre une activité occulte.\n\nNote la date de réception de l'avis, et compte 1 an.",
 srcline="Source : BOFiP (BOI-CF-PGR-20-30 ; LPF, art. L. 12).",tags="#controlefiscal #impots #fiscalite #patrimoine #fynovates"),
'tvafr':dict(hook="Tu vends tes services sans TVA en micro-entreprise ? Au-delà de 41 250 €, c'est dès le premier jour",
 yt="Franchise de TVA : au-delà de 41 250 € de services, TVA dès le premier jour",
 trace="tva (62 occurrences, vu le 15/12) et plafond_micro (23, vu le 17/12). metricool_posts : LinkedIn « combien de marge ta TVA te coûte » (eng_score 102).",
 src=[("entreprendre.service-public.gouv.fr F21746 « Franchise en base de TVA » (vérifié le 01/01/2026) : seuils 2026 inchangés ; services 37 500 € (seuil majoré 41 250 €) ; commerce et hébergement 85 000 € (93 500 €) ; dépassement du seuil de base : TVA au 1er janvier suivant ; dépassement du seuil majoré : TVA dès le 1er jour du dépassement ; seuil unique de 25 000 € abandonné","https://entreprendre.service-public.gouv.fr/vosdroits/F21746")],
 photos="Pexels (cottonbro studio, kaboompics). Carte : Natural Earth.",
 body="Franchise en base de TVA, seuils 2026 (inchangés) :\n• prestations de services : 37 500 € ; dépassé sur l'année, tu factures la TVA dès le 1er janvier suivant ;\n• au-delà de 41 250 € dans l'année en cours : TVA dès le 1er jour du dépassement ;\n• vente de marchandises : 85 000 €, seuil majoré 93 500 € ;\n• le projet de seuil unique à 25 000 € a été abandonné.\n\nSuis ton chiffre d'affaires mois par mois, pas seulement en fin d'année.",
 srcline="Source : entreprendre.service-public.gouv.fr (F21746 ; CGI, art. 293 B).",tags="#TVA #microentreprise #freelance #entrepreneur #fynovates"),
'cotis':dict(hook="Tu es en micro-entreprise ? Tes cotisations se calculent sur ton chiffre d'affaires, pas sur ton bénéfice",
 yt="Micro-entreprise : tes cotisations sur ton chiffre d'affaires, de 12,3 % à 25,6 %",
 trace="remuneration_dirigeant (43 occurrences, vu le 15/12), cout_et_frais (76) et plafond_micro (23) : objection « besoin de connaître le coût total exact avant de s'engager ».",
 src=[("entreprendre.service-public.gouv.fr F36232 « Cotisations sociales d'un micro-entrepreneur » (vérifié le 01/01/2026) : pourcentage du chiffre d'affaires ; vente de marchandises 12,3 % ; prestations BIC 21,2 % ; libéral non réglementé 25,6 % ; libéral relevant de la Cipav 23,2 %","https://entreprendre.service-public.gouv.fr/vosdroits/F36232")],
 photos="Pexels (Mikhail Nilov, Kampus Production). Carte : Natural Earth.",
 body="En micro-entreprise, tes cotisations sociales sont un pourcentage de ton chiffre d'affaires (taux 2026) :\n• vente de marchandises : 12,3 % ;\n• prestations commerciales ou artisanales : 21,2 % ;\n• activité libérale non réglementée : 25,6 % ;\n• libéral relevant de la Cipav : 23,2 %.\n\nTes frais n'entrent pas dans le calcul : même une facture à faible marge est soumise sur tout son montant.\n\nCalcule ce qu'il te reste vraiment, après cotisations, sur chaque facture.",
 srcline="Source : entreprendre.service-public.gouv.fr (F36232).",tags="#microentreprise #cotisations #autoentrepreneur #entrepreneur #fynovates"),
'rectif':dict(hook="Tu as reçu une proposition de rectification du fisc ? Tu as 30 jours pour répondre. Et tu peux en demander 30 de plus",
 yt="Proposition de rectification : 30 jours pour répondre, + 30 jours sur demande",
 trace="peur_du_controle (77 occurrences, vu le 17/12) et complexite_administrative (203, vu le 18/12) : douleur « tout seul je ne sais jamais où mettre les bonnes infos » (16/12).",
 src=[("BOFiP BOI-CF-IOR-10-50-10 (effets de la proposition de rectification) : délai de réponse de 30 jours à compter de la réception (LPF, art. R*57-1), prorogé de 30 jours sur demande reçue avant l'expiration du délai (LPF, art. L. 57, al. 2)","https://bofip.impots.gouv.fr/bofip/5510-PGP.html")],
 photos="Pexels (Nataliya Vaitkevich, Mizuno K). Carte : Natural Earth.",
 body="La proposition de rectification, c'est le courrier où le fisc t'annonce les corrections qu'il envisage.\n• Tu as 30 jours à compter de sa réception pour envoyer ton acceptation ou tes observations ;\n• ce délai est prolongé de 30 jours si tu le demandes ;\n• ta demande doit arriver avant la fin des 30 premiers jours ;\n• soit 60 jours au total pour préparer ta réponse.\n\nReçu ce courrier ? Note la date, et demande la prolongation tout de suite.",
 srcline="Source : BOFiP (BOI-CF-IOR-10-50-10 ; LPF, art. L. 57).",tags="#controlefiscal #impots #fiscalite #entrepreneur #fynovates"),
'don100':dict(hook="Tu veux aider tes enfants à démarrer ? Chaque parent peut donner 100 000 € à chaque enfant, sans droits de donation",
 yt="Donation : 100 000 € par parent et par enfant sans droits, tous les 15 ans",
 trace="timing_structuration (143 occurrences, vu le 17/12) : déclic « on peut préparer maintenant et activer plus tard ». metricool_posts : LinkedIn « une bonne structure fiscale permet de développer et protéger son patrimoine » (eng_score 117).",
 src=[("service-public.gouv.fr F14203 « Droits de donation » (vérifié le 13/05/2026) : abattement de 100 000 € pour un enfant, pour les donations de chacun de ses 2 parents, propre à chaque enfant ; abattement sur une période de 15 ans ; barème en ligne directe au-delà","https://www.service-public.gouv.fr/particuliers/vosdroits/F14203")],
 photos="Pexels (Marina Abrosimova, cottonbro studio). Carte : Natural Earth.",
 body="L'abattement en ligne directe :\n• 100 000 € par enfant, pour les donations de chacun de ses 2 parents ;\n• soit 200 000 € par enfant avec deux parents ;\n• l'abattement est propre à chaque enfant : 2 parents et 2 enfants, jusqu'à 400 000 € sans droits de donation ;\n• au-delà, le barème des droits de donation s'applique ;\n• l'abattement se recharge tous les 15 ans.\n\nPlus tu commences tôt, plus tu peux transmettre sans droits.",
 srcline="Source : service-public.gouv.fr (F14203).",tags="#donation #transmission #patrimoine #famille #fynovates"),
}
posts={}
for k,m in M.items():
    hk=m['hook']; pt=f"🔴 {hk}.\n\n{m['body']}\n\n{m['srcline']}\nPhotos : {m['photos']}\n\n{m['tags']}"
    posts[k]=dict(text=pt,tiktok_title=hk,yt_title=m['yt'][:100])
    md=[f"# Short actu « {k} » (21/12/2026)","",f"**Hook à l'écran :** 🔴🇫🇷 | {hk}","","## Voix (une ligne = un plan)",""]
    md+= [f"{i+1}. {l}" for i,l in enumerate(S[k])]
    md+=["","## Trace FynoBrain","",m['trace'],"","## Sources officielles ("+LU+")",""]+[f"- {t} : {u}" for t,u in m['src']]
    md+=["","## Crédits","",f"Photos : {m['photos']} Voix off générée par IA (ElevenLabs).","","## Texte du post","","```",pt,"```",""]
    open(f"{OUT}/{k}_SCRIPT_ET_SOURCES.md","w").write('\n'.join(md))
json.dump(posts,open(f"{OUT}/posts9.json","w"),ensure_ascii=False,indent=1)
print('ok',len(posts))
