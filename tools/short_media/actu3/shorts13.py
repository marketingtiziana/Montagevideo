# Métadonnées des shorts actu du 25/12/2026 : hook, trace FynoBrain, sources officielles,
# crédits photo et texte du post Metricool. Écrit output/short_quotidien/2026-12-25/<clé>_SCRIPT_ET_SOURCES.md
# et posts13.json. Usage : python3 shorts13.py
import json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')
OUT=os.path.join(R,'output/short_quotidien/2026-12-25'); os.makedirs(OUT,exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts13.py')).read().split('ST=dict')[0].replace('D=sys.argv[1]',''))
LU='lues le 25/12/2026'
M={
'rbef':dict(hook="Tu as une société en France ? Une déclaration oubliée peut te coûter 200 000 € d'amende",
 yt="Bénéficiaires effectifs : l'amende passe à 200 000 €",
 trace="complexite_administrative (208 occurrences, vu le 24/12) et mise_en_conformite (59, vu le 21/12) : se sentir perdu devant les documents de sa propre société. Actualité : sanctions relevées depuis le 28 mai 2026.",
 src=[("entreprendre.service-public.gouv.fr F36703 « Bénéficiaires effectifs » (vérifié le 10/11/2026) : plus de 25 % du capital ou des droits de vote, ou contrôle par un autre moyen ; à défaut, le représentant légal ; modification à déclarer dans les 30 jours ; mise en demeure de 3 mois puis radiation du RCS ; depuis le 28/05/2026, amende de 200 000 € pour le représentant légal (7 500 € avant) et jusqu'à 1 000 000 € pour la société ; la peine de 6 mois de prison n'est plus encourue","https://entreprendre.service-public.gouv.fr/vosdroits/F36703")],
 photos="Pexels (Mikhail Nilov, César O'neill). Carte : Natural Earth.",
 body="La déclaration des bénéficiaires effectifs dit qui possède ou contrôle vraiment ta société.\n• qui : toute personne physique qui détient plus de 25 % du capital ou des droits de vote, ou qui contrôle la société autrement ; à défaut, le représentant légal ;\n• depuis le 28 mai 2026, le représentant légal s'expose à 200 000 € d'amende, contre 7 500 € avant (la peine de prison, elle, a été supprimée) ;\n• la société risque jusqu'à 1 000 000 € ;\n• le greffier peut aussi la mettre en demeure, puis la radier après 3 mois ;\n• un changement, même d'adresse, se déclare dans les 30 jours.\n\nVérifie que la déclaration de ta société est à jour.",
 srcline="Source : entreprendre.service-public.gouv.fr (F36703).",tags="#societe #SAS #SCI #entrepreneur #fynovates"),
'clot':dict(hook="Ta banque peut fermer ton compte perso, même s'il fonctionne bien. Et elle n'a pas à te dire pourquoi",
 yt="Ta banque peut fermer ton compte sans te dire pourquoi : tes droits",
 trace="banque_et_paiements (456 occurrences, 1er thème, vu le 24/12) : comptes clôturés sans raison, besoin d'un deuxième compte (déclic, 3 occurrences). Angle différent des shorts bq (enquête sur les Français de l'étranger) et dac (droit au compte) : le préavis et les recours.",
 src=[("service-public.gouv.fr F31456 « Clôture d'un compte bancaire par la banque » (vérifié le 06/11/2026) : information par écrit, 2 mois minimum, pas de justification sauf compte ouvert par le droit au compte, clôture gratuite, pas de contestation possible, dédommagement si le préavis n'est pas respecté, médiateur, 13 mois d'information sur les opérations présentées","https://www.service-public.gouv.fr/particuliers/vosdroits/F31456")],
 photos="Pexels (Sedanur Kunuk, kaboompics). Carte : Natural Earth.",
 body="Quand une banque française ferme un compte de particulier actif :\n• elle doit t'informer par écrit, au moins 2 mois avant ;\n• elle n'a pas à justifier sa décision, sauf si le compte a été ouvert grâce au droit au compte ;\n• tu ne peux pas contester la fermeture ;\n• préavis non respecté : tu peux demander un dédommagement par écrit, puis saisir le médiateur bancaire ou la justice ;\n• la fermeture est gratuite et le solde t'est rendu ;\n• pendant 13 mois, la banque te signale les opérations qui se présentent sur le compte fermé.\n\nOuvre un deuxième compte avant d'en avoir besoin.",
 srcline="Source : service-public.gouv.fr (F31456).",tags="#banque #comptebancaire #entrepreneur #francaisdeletranger #fynovates"),
'ukva':dict(hook="Ta LTD anglaise grossit ? Au-delà de 90 000 £ de ventes taxables, la TVA devient obligatoire",
 yt="LTD anglaise : la TVA obligatoire au-delà de 90 000 £",
 trace="tva (63 occurrences, vu le 24/12) et choix_de_structure (110, vu le 24/12) : arbitrer sur le seul taux d'impôt, sans voir les autres obligations. Angle différent des shorts ltds, dorm, strk et ukid.",
 src=[("GOV.UK « When to register for VAT » : 90 000 £ de ventes taxables sur 12 mois glissants, ou prévues dans les 30 jours ; 30 jours après la fin du mois du dépassement ; ventes exonérées ou hors champ non comptées ; pas de seuil si la personne et l'entreprise sont hors du Royaume-Uni et fournissent des biens ou services au Royaume-Uni ; TVA due depuis la date où il fallait s'inscrire","https://www.gov.uk/register-for-vat/when-to-register-for-vat")],
 photos="Pexels (Luca Buhl, kaboompics). Carte : Natural Earth.",
 body="L'inscription à la TVA britannique :\n• obligatoire si tes ventes taxables dépassent 90 000 £ sur les 12 derniers mois ;\n• ou si tu prévois de dépasser ce montant dans les 30 prochains jours ;\n• délai : 30 jours après la fin du mois du dépassement ;\n• les ventes exonérées ou hors du champ de la TVA britannique ne comptent pas ;\n• toi et ton entreprise êtes basés hors du Royaume-Uni ? Pas de seuil : l'inscription est due dès que tu y fournis des biens ou des services ;\n• inscription en retard : tu dois la TVA depuis la date où tu aurais dû t'inscrire, avec une pénalité possible.\n\nRefais le calcul chaque mois.",
 srcline="Source : GOV.UK (Register for VAT).",tags="#LTD #TVA #royaumeuni #entrepreneur #fynovates"),
'cfex':dict(hook="Tu pars vivre à l'étranger et tu veux garder une Sécu française ? Tu as 3 mois pour adhérer sans délai d'attente",
 yt="Partir à l'étranger avec une Sécu française : 3 mois pour adhérer",
 trace="timing_structuration (145 occurrences, vu le 24/12) et choix_du_pays (105, vu le 17/12) : préparer son départ dans le bon ordre. Suite logique du short vitale.",
 src=[("Caisse des Français de l'étranger, « Guide adhésion » (édition du 04/05/2026) : adhésion volontaire, sans questionnaire de santé ; pas de carence si la personne réside à l'étranger depuis moins de 3 mois ; au-delà, 3 mois de carence de 18 à 45 ans et 6 mois après 45 ans ; 1 an en cas de nouvelle adhésion après une radiation non liée à un retour en France ; cotisations dues pendant la carence","https://www.cfe.fr/documents/310024/473913/Guide_adhesion.pdf/2c0b3db0-2329-a2e2-3843-0dfd5681d2b3"),
      ("cfe.fr, offre RetraitExpat : prise en charge immédiate si l'adhésion a lieu avant le départ ou dans les 3 mois qui suivent l'installation","https://www.cfe.fr/en/offre-seniorexpat")],
 photos="Pexels (Gustavo Fring, Thirdman). Carte : Natural Earth.",
 body="La Caisse des Français de l'étranger (CFE) couvre les Français qui vivent hors de France, sur adhésion volontaire et sans questionnaire de santé.\n• adhésion avant le départ ou dans les 3 mois : pas de délai de carence ;\n• après 3 mois à l'étranger : 3 mois de carence entre 18 et 45 ans, 6 mois au-delà ;\n• pendant la carence, tu cotises sans être remboursé de tes soins ;\n• nouvelle adhésion après une radiation : 1 an de carence, sauf si la radiation était liée à un retour en France.\n\nCompare les prix et les garanties avant ton départ. Selon le pays, une couverture locale peut aussi être obligatoire.",
 srcline="Source : Caisse des Français de l'étranger, guide d'adhésion 2026 (cfe.fr).",tags="#francaisdeletranger #sante #vivrealetranger #assurance #fynovates"),
'radz':dict(hook="Tu gardes une micro-entreprise vide, au cas où ? Après 2 ans sans chiffre d'affaires, elle peut être radiée d'office",
 yt="Micro-entreprise vide : radiée d'office après 24 mois à zéro",
 trace="residence_fiscale (238 occurrences, vu le 24/12) : « j'ai gardé ma micro en France, par habitude » (vu le 18/12) ; garder une structure française au cas où (vu le 24/12) ; plafond_micro (24).",
 src=[("entreprendre.service-public.gouv.fr F23267 (vérifié le 13/05/2026) : radiation d'office après 24 mois ou 8 trimestres consécutifs sans chiffre d'affaires déclaré","https://entreprendre.service-public.gouv.fr/vosdroits/F23267"),
      ("entreprendre.service-public.gouv.fr F37363 « Cessation d'activité de l'entrepreneur individuel » (vérifié le 21/02/2026) : radiation par l'Urssaf même avec des chiffres d'affaires nuls déclarés ; sanction administrative qui ne fait pas disparaître l'entreprise ; déclaration de cessation dans les 30 jours, puis démarches fiscales et sociales","https://entreprendre.service-public.gouv.fr/vosdroits/F37363")],
 photos="Pexels (Mikhail Nilov). Carte : Natural Earth.",
 body="Une micro-entreprise sans activité ne reste pas ouverte indéfiniment :\n• après 24 mois, ou 8 trimestres consécutifs, sans chiffre d'affaires, l'Urssaf peut la radier d'office ;\n• c'est vrai aussi si tu déclares 0 € à chaque échéance ;\n• cette radiation est une sanction administrative : elle ne remplace pas une vraie fermeture ;\n• pour arrêter, déclare la cessation d'activité sur le guichet des formalités des entreprises, dans les 30 jours qui suivent l'arrêt ;\n• puis dépose tes dernières déclarations fiscales et sociales.\n\nTu pars vivre à l'étranger et tu ne t'en sers plus ? Ferme-la proprement.",
 srcline="Source : entreprendre.service-public.gouv.fr (F23267 et F37363).",tags="#microentreprise #autoentrepreneur #urssaf #francaisdeletranger #fynovates"),
'etauk':dict(hook="Tu vas à Londres voir ta banque ou tes clients ? Ton passeport français ne suffit plus",
 yt="Aller à Londres : le passeport français ne suffit plus (ETA)",
 trace="choix_du_pays (105 occurrences, vu le 17/12) et choix_de_structure (110, vu le 24/12) : clients avec une société anglaise. Sujet repéré le 24/12 et gardé pour cette fournée.",
 src=[("GOV.UK « Get an electronic travel authorisation » : 20 £, non remboursable, séjours de 6 mois au plus, une autorisation par voyageur y compris les bébés, pas de garantie d'entrée, d'autres sites peuvent facturer plus cher","https://www.gov.uk/eta"),
      ("GOV.UK « Apply for an ETA » : réponse en général en 1 jour, jusqu'à 3 jours ouvrés ; valable 2 ans ou jusqu'à l'expiration du passeport","https://www.gov.uk/eta/apply"),
      ("GOV.UK, liste des nationalités (mise à jour le 09/04/2026) : la France y figure","https://www.gov.uk/guidance/check-when-you-can-get-an-electronic-travel-authorisation-eta")],
 photos="Pexels (Jamaal Hutchinson, Anna Shvets). Carte : Natural Earth.",
 body="Pour un court séjour au Royaume-Uni, un Français a besoin d'une ETA, l'autorisation de voyage électronique :\n• prix : 20 £, non remboursables ;\n• réponse en général en 1 jour, parfois 3 jours ouvrés ;\n• valable 2 ans, ou jusqu'à la fin de ton passeport ;\n• séjours de 6 mois maximum ;\n• une autorisation par personne, bébés compris ;\n• elle ne garantit pas l'entrée dans le pays.\n\nPas besoin d'ETA si tu as un passeport britannique ou irlandais, ou un droit de vivre, travailler ou étudier au Royaume-Uni. Fais ta demande sur GOV.UK ou dans l'application officielle.",
 srcline="Source : GOV.UK (Electronic travel authorisation).",tags="#londres #royaumeuni #LTD #voyage #fynovates"),
'cfem':dict(hook="Tu es en micro-entreprise, sans local ? Tu peux quand même devoir un impôt local",
 yt="Micro-entreprise sans local : tu peux quand même devoir la CFE",
 trace="cout_et_frais (78 occurrences, vu le 24/12) : besoin de connaître tous les coûts, sans surprise ; complexite_administrative (208, vu le 24/12) ; plafond_micro (24, vu le 24/12).",
 src=[("entreprendre.service-public.gouv.fr F23547 « Cotisation foncière des entreprises » (vérifié le 02/04/2026) : due même à domicile ou chez les clients ; exonération l'année de création, base réduite de moitié l'année suivante ; exonération si le chiffre d'affaires de l'avant-dernière année ne dépasse pas 5 000 € ; montant selon la commune et le chiffre d'affaires ; avis dématérialisé ; paiement en général au plus tard le 15 décembre","https://entreprendre.service-public.gouv.fr/vosdroits/F23547")],
 photos="Pexels (kaboompics, Mizuno K). Carte : Natural Earth.",
 body="La cotisation foncière des entreprises (CFE) :\n• elle peut être due même si tu travailles chez toi ou chez tes clients ;\n• exonération l'année de création, si tu déposes la déclaration 1447-C-SD avant le 31 décembre ; base réduite de moitié l'année suivante ;\n• exonération si ton chiffre d'affaires de l'avant-dernière année ne dépasse pas 5 000 € ;\n• sinon, le montant dépend de ta commune et de ton chiffre d'affaires ;\n• l'avis est dans ton compte fiscal en ligne, pas dans ta boîte aux lettres ;\n• paiement en général au plus tard le 15 décembre.\n\nCrée ton espace professionnel sur impots.gouv.fr et vérifie s'il y a un avis.",
 srcline="Source : entreprendre.service-public.gouv.fr (F23547).",tags="#CFE #microentreprise #autoentrepreneur #impots #fynovates"),
'permi':dict(hook="Tu vis en Espagne avec un permis français sans date de fin ? Au bout de 2 ans, tu dois le renouveler là-bas",
 yt="Vivre en Espagne : ton permis français à renouveler après 2 ans",
 trace="choix_du_pays (105 occurrences, vu le 17/12) ; manual_feedback : les contenus « ce que tu ne peux pas faire en Espagne » ont fait 57 000 vues.",
 src=[("France Diplomatie, consulat en Espagne, « Permis de conduire » (mis à jour le 17/12/2025) : renouvellement obligatoire 2 ans après l'installation pour un permis sans date de fin, ou valable plus de 15 ans (voiture, moto) ou 5 ans (bus, camion) ; permis français valable pour un séjour de moins de 6 mois ; attestation de droits à conduire via Mes points permis ; échange sous 2 ans dans l'EEE pour un permis sans date de fin","https://es.diplomatie.gouv.fr/fr/identite/permis")],
 photos="Pexels (Alfred Franz, Norma Mortenson). Carte : Natural Earth.",
 body="Permis français et installation en Espagne :\n• permis sans date de fin (délivré avant 2013) : à renouveler auprès des autorités espagnoles 2 ans après ton installation ;\n• même règle pour un permis voiture ou moto valable plus de 15 ans, et plus de 5 ans pour les bus et camions ;\n• séjour de moins de 6 mois : ton permis français suffit, tant qu'il est valide ;\n• on peut te demander une attestation de droits à conduire : elle s'obtient sur le téléservice Mes points permis.\n\nAilleurs dans l'Espace économique européen, un permis français sans date de fin s'échange aussi dans les 2 ans qui suivent l'installation.",
 srcline="Source : France Diplomatie, consulats en Espagne (es.diplomatie.gouv.fr).",tags="#espagne #permisdeconduire #vivreenespagne #francaisdeletranger #fynovates"),
'viesn':dict(hook="Tu factures sans TVA une entreprise en Europe ? Si son numéro n'est pas valide, la TVA française peut s'appliquer",
 yt="Client en Europe : vérifie son numéro de TVA avant de facturer",
 trace="tva (63 occurrences, vu le 24/12) et banque_et_paiements (456, vu le 24/12) : savoir facturer proprement ses premiers clients. Suite logique du short autoliq (mentions sur la facture).",
 src=[("entreprendre.service-public.gouv.fr F23570 « Numéro de TVA intracommunautaire » : numéro propre à chaque pays (FR + 2 chiffres + SIREN en France) ; vérification recommandée avant chaque transaction sur VIES ; numéro non valide : attestation d'assujettissement délivrée par l'administration fiscale du client, sinon facturation sous le régime français de TVA","https://entreprendre.service-public.gouv.fr/vosdroits/F23570")],
 photos="Pexels (Tima Miroshnichenko, Mikhail Nilov). Carte : Natural Earth.",
 body="Avant de facturer sans TVA une entreprise d'un autre pays de l'Union européenne :\n• demande son numéro de TVA intracommunautaire (en France : FR + 2 chiffres + SIREN) ;\n• vérifie-le sur VIES, le service en ligne de la Commission européenne ;\n• numéro non valide : ton client doit fournir une attestation d'assujettissement délivrée par son administration fiscale ;\n• sans attestation : tu le factures sous le régime français de TVA ;\n• garde une preuve de chaque vérification.\n\nCommence par tes clients réguliers.",
 srcline="Source : entreprendre.service-public.gouv.fr (F23570).",tags="#TVA #facture #freelance #entrepreneur #fynovates"),
'certa':dict(hook="Tu es indépendant en France et tu pars en mission en Europe ? Ce certificat t'évite de cotiser là-bas",
 yt="Indépendant en mission en Europe : le certificat A1",
 trace="residence_fiscale (238 occurrences, vu le 24/12) et timing_structuration (145, vu le 24/12) : travailler hors de France avant de s'installer vraiment. Angle différent des shorts vitale et udeux.",
 src=[("Cleiss, « Travailleur indépendant établi en France, vous effectuez une mission » : 24 mois maximum ; activité exercée en France depuis au moins 2 mois ; établissement maintenu en France ; activité semblable ; demande en ligne sur urssaf.fr ; exonération de cotisations dans l'autre État ; à défaut, affiliation dans l'État de la mission","https://www.cleiss.fr/independants/france_etranger883.php?desti=allemagne&nat=france"),
      ("Cleiss, « Formulaire A1 » : certificat de la législation de sécurité sociale applicable, délivré par l'Urssaf (ou la MSA)","https://www.cleiss.fr/reglements/a1.html")],
 photos="Pexels (Los Muertos Crew, Abdiel Hernandez Villegas). Carte : Natural Earth.",
 body="Indépendant établi en France, mission dans l'Union européenne, en Islande, au Liechtenstein, en Norvège ou en Suisse : le certificat A1 prouve que tu restes rattaché à la Sécurité sociale française.\n• durée : 24 mois maximum ;\n• tu exerces en France depuis au moins 2 mois ;\n• tu gardes ton activité en France, prête à reprendre ;\n• ta mission est temporaire, et semblable à ton activité habituelle ;\n• tu continues à cotiser en France, et pas dans le pays de la mission ;\n• demande en ligne, sur ton compte urssaf.fr (MSA pour le régime agricole).\n\nConditions non remplies ? En principe, tu cotises dans le pays où tu travailles. Des règles à part existent si tu travailles régulièrement dans plusieurs pays.",
 srcline="Source : Cleiss (cleiss.fr).",tags="#independant #freelance #europe #urssaf #fynovates"),
}
posts={}
for k,m in M.items():
    hk=m['hook']; pt=f"🔴 {hk}.\n\n{m['body']}\n\n{m['srcline']}\nPhotos : {m['photos']}\n\n{m['tags']}"
    posts[k]=dict(text=pt,tiktok_title=hk,yt_title=m['yt'][:100])
    md=[f"# Short actu « {k} » (25/12/2026)","",f"**Hook à l'écran :** 🔴🇫🇷 | {hk}","","## Voix (une ligne = un plan)",""]
    md+= [f"{i+1}. {l}" for i,l in enumerate(S[k])]
    md+=["","## Trace FynoBrain","",m['trace'],"","## Sources officielles ("+LU+")",""]+[f"- {t} : {u}" for t,u in m['src']]
    md+=["","## Crédits","",f"Photos : {m['photos']} Voix off générée par IA (ElevenLabs).","","## Texte du post","","```",pt,"```",""]
    open(f"{OUT}/{k}_SCRIPT_ET_SOURCES.md","w").write('\n'.join(md))
json.dump(posts,open(f"{OUT}/posts13.json","w"),ensure_ascii=False,indent=1)
print('ok',len(posts))
