# Métadonnées des shorts actu du 22/12/2026 : hook, trace FynoBrain, sources officielles,
# crédits photo et texte du post Metricool. Écrit output/short_quotidien/2026-12-22/<clé>_SCRIPT_ET_SOURCES.md
# et posts10.json. Usage : python3 shorts10.py
import json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')
OUT=os.path.join(R,'output/short_quotidien/2026-12-22'); os.makedirs(OUT,exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts10.py')).read().split('ST=dict')[0].replace('D=sys.argv[1]',''))
LU='lues le 22/12/2026'
M={
'dirl':dict(hook="Ta société est à l'étranger, mais tu la diriges depuis la France ? Son impôt peut être dû en France",
 yt="Société à l'étranger dirigée depuis la France : l'impôt peut être dû en France",
 trace="residence_fiscale (235 occurrences, vu le 18/12) et choix_de_structure (109, vu le 21/12) : déclic « c'est moi qui porte le risque si je reste au pays ». call_insights du 17/12 : « société étrangère en vivant en France ». daily_ideas du 11 au 17/12 : la substance. Angle différent du short b123 (article 123 bis, imposition de l'associé).",
 src=[("BOFiP BOI-IS-CHAMP-60-10-20 (en vigueur depuis le 12/09/2012) : siège statutaire ; s'il apparaît fictif, siège réel, lieu où sont en fait principalement concentrés les organes de direction, d'administration et de contrôle ; correspond au siège de direction effective des conventions","https://bofip.impots.gouv.fr/bofip/4263-PGP.html"),
      ("BOFiP BOI-IS-CHAMP-60-10-10 : le siège de la direction d'une entreprise est en général un établissement","https://bofip.impots.gouv.fr/bofip/4262-PGP.html"),
      ("BOFiP BOI-IS-CHAMP-60-10 : bénéfices des entreprises exploitées en France (CGI, art. 209, I) ; la convention fiscale l'emporte","https://bofip.impots.gouv.fr/bofip/4463-PGP.html")],
 photos="Pexels (Michael Burrows, Alejandro De Roa, Kampus Production). Carte : Natural Earth.",
 body="Où ta société est-elle vraiment dirigée ?\n• l'adresse du siège inscrite dans les statuts ne suffit pas toujours ;\n• si ce siège paraît fictif, l'administration retient le siège réel ;\n• c'est le lieu où sont, en fait, concentrés les organes de direction, d'administration et de contrôle ;\n• une entreprise exploitée en France y est imposable, même si son siège est ailleurs ;\n• une convention fiscale peut changer la règle.\n\nNote où se prennent les décisions de ta société, et garde des preuves.",
 srcline="Source : BOFiP (BOI-IS-CHAMP-60-10-10 et 60-10-20 ; CGI, art. 209).",tags="#societe #entrepreneur #fiscalite #international #fynovates"),
'crs':dict(hook="Tu penses que le compte de ta société échappe à l'échange automatique ? Ton nom peut partir avec",
 yt="Compte de société et échange automatique : ton nom peut partir avec",
 trace="banque_et_paiements (454 occurrences, 1er thème, vu le 21/12) : déclic « comprendre que le CRS se base sur le nom et l'identifiant fiscal » et objection « si je mets ma vraie adresse, ça remonte ? » (21/12). call_insights du 21/12 : « le CRS et le compte société ».",
 src=[("BOFiP BOI-INT-AEA-20-10-20-20 (en vigueur depuis le 14/06/2017) : comptes à déclarer, détenus par des personnes ou entités résidentes d'un État partenaire (sauf dispositions contraires) ou par une entité non financière passive contrôlée par une personne physique résidente ; passive si 50 % des revenus ou des actifs sont passifs (dividendes, intérêts…) ; contrôle : plus de 25 % du capital ou pouvoir sur la direction ; la banque déclare la personne et l'entité","https://bofip.impots.gouv.fr/bofip/10336-PGP.html")],
 photos="Pexels (Mikhail Nilov). Carte : Natural Earth.",
 body="L'échange automatique (norme CRS) ne vise pas que les comptes personnels :\n• société résidente d'un pays partenaire : en principe, son compte est à déclarer ;\n• société dite passive (par exemple, la moitié de ses revenus vient de dividendes ou d'intérêts) : la banque cherche qui la contrôle ;\n• en général, c'est la personne qui détient plus de 25 % du capital ;\n• si cette personne vit dans un pays partenaire, la banque déclare la société et la personne.\n\nDonne ta vraie résidence fiscale à ta banque, et garde un dossier cohérent.",
 srcline="Source : BOFiP (BOI-INT-AEA-20-10-20-20).",tags="#CRS #banque #entrepreneur #fiscalite #fynovates"),
'dorm':dict(hook="Ta LTD anglaise ne fait plus rien ? Elle doit quand même déposer ses comptes tous les ans",
 yt="LTD anglaise dormante : comptes obligatoires, jusqu'à 1 500 £ d'amende",
 trace="mise_en_conformite (59 occurrences, vu le 21/12) : douleur « ma boîte est dormante, j'ai rien fait avec » (21/12) ; choix_de_structure (109).",
 src=[("GOV.UK, « Dormant for Companies House » : confirmation statement et comptes annuels obligatoires même pour une société dormante ; comptes « dormant » possibles si petite","https://www.gov.uk/dormant-company/dormant-for-companies-house"),
      ("GOV.UK, « Penalties for late filing » : 150 £ (jusqu'à 1 mois), 375 £ (1 à 3 mois), 750 £ (3 à 6 mois), 1 500 £ (plus de 6 mois) ; amende doublée en cas de retard 2 années de suite","https://www.gov.uk/annual-accounts/penalties-for-late-filing")],
 photos="Pexels (QUI NGUYEN, Toa Heftiba Şinca). Carte : Natural Earth.",
 body="Même sans activité, ta LTD garde deux obligations au registre anglais (Companies House) :\n• la déclaration de confirmation ;\n• les comptes annuels, simplifiés (« dormant ») si la société est petite.\n\nComptes déposés en retard :\n• jusqu'à 1 mois : 150 £ ;\n• de 1 à 3 mois : 375 £ ;\n• de 3 à 6 mois : 750 £ ;\n• plus de 6 mois : 1 500 £ ;\n• amende doublée en cas de retard deux années de suite.\n\nDépose tes comptes, ou ferme la société proprement.",
 srcline="Source : GOV.UK (Companies House).",tags="#LTD #royaumeuni #entrepreneur #societe #fynovates"),
'strk':dict(hook="Tu fermes ta LTD anglaise ? L'argent oublié sur son compte revient à la Couronne britannique",
 yt="Fermer sa LTD anglaise : l'argent oublié revient à la Couronne",
 trace="mise_en_conformite (59 occurrences, vu le 21/12) : douleur « pourquoi je devrais payer pour la fermer ? », blocage sur l'idée de dissoudre proprement (21/12) ; banque_et_paiements (454).",
 src=[("GOV.UK, « Strike off your limited company: Overview » : pas d'activité dans les 3 derniers mois, pas de menace de liquidation, pas d'accord avec les créanciers ; perte de l'accès aux comptes bancaires après radiation","https://www.gov.uk/strike-off-your-company-from-companies-register"),
      ("GOV.UK, « Apply to strike off » : formulaire DS01 signé par la majorité des dirigeants ; publication à The Gazette ; radiation après 2 mois sans opposition ; actifs restants transmis à la Couronne (soldes bancaires et paiements futurs)","https://www.gov.uk/strike-off-your-company-from-companies-register/apply-to-strike-off")],
 photos="Pexels (Ellie Burgin, Luis Morales Torres, Sasha P). Carte : Natural Earth.",
 body="Radier une LTD du registre anglais :\n• formulaire DS01, signé par la majorité des dirigeants ;\n• pas d'activité depuis 3 mois, pas de menace de liquidation, pas d'accord en cours avec des créanciers ;\n• la demande est publiée ; sans opposition, la société est radiée après 2 mois ;\n• tu perds alors l'accès à ses comptes bancaires ;\n• tout ce qui reste passe à la Couronne, même les remboursements à venir.\n\nFerme les comptes et règle les actifs avant d'envoyer la demande.",
 srcline="Source : GOV.UK (Companies House).",tags="#LTD #royaumeuni #entrepreneur #societe #fynovates"),
'satd':dict(hook="Tu as un impôt impayé en France ? Le fisc peut saisir directement ton compte bancaire",
 yt="Impôt impayé : ton compte bloqué 15 jours, 2 mois pour contester",
 trace="peur_du_controle (79 occurrences, vu le 21/12) et banque_et_paiements (454, vu le 21/12) : peur du compte bloqué du jour au lendemain.",
 src=[("service-public.gouv.fr F31716 « Saisie administrative à tiers détenteur (SATD) » (vérifié le 01/04/2026) : avis notifié simultanément à la banque et au débiteur ; compte bloqué 15 jours ; versement sous 30 jours ; solde bancaire insaisissable 651,69 € ; frais bancaires limités à 10 % du montant dû et 100 € ; contestation dans les 2 mois, par écrit","https://www.service-public.gouv.fr/particuliers/vosdroits/F31716")],
 photos="Pexels (Nicola Barts, Cup of Couple, cottonbro studio). Carte : Natural Earth.",
 body="La saisie administrative à tiers détenteur (SATD) :\n• l'avis est envoyé en même temps à toi et à ta banque ;\n• le compte saisi est bloqué pendant 15 jours ;\n• la banque verse la somme à l'administration dans les 30 jours ;\n• un minimum reste protégé : 651,69 € (solde bancaire insaisissable) ;\n• frais bancaires : 10 % du montant dû au plus, dans la limite de 100 € ;\n• tu as 2 mois pour contester, par écrit et avec tes justificatifs.\n\nTu reçois un avis ? Vérifie le montant, et note la date.",
 srcline="Source : service-public.gouv.fr (F31716).",tags="#impots #banque #fiscalite #entrepreneur #fynovates"),
'pea':dict(hook="Tu quittes la France avec un PEA ? Tu peux le garder. Sauf si tu pars dans certains pays",
 yt="Quitter la France avec un PEA : tu peux le garder, sauf vers certains pays",
 trace="timing_structuration (143 occurrences, vu le 17/12) et residence_fiscale (235, vu le 18/12) : préparer son départ avant de l'activer.",
 src=[("impots.gouv, « Puis-je conserver mon PEA ? » (modifié le 04/07/2022) : conservation après le départ sauf vers un État ou territoire non coopératif ; clôture : impôt sur le revenu et prélèvements sociaux avant 5 ans, prélèvements sociaux seuls après 5 ans","https://www.impots.gouv.fr/international-particulier/questions/puis-je-garder-mon-pea-plan-depargne-en-actions"),
      ("BOFiP BOI-RPPM-RCM-40-50-20-20 : pas de clôture automatique, UE ou non, sauf ETNC (CGI, art. 238-0 A)","https://bofip.impots.gouv.fr/bofip/1556-PGP.html"),
      ("impots.gouv, « Mes dividendes » (modifié le 26/02/2026) : liste des ETNC fixée par arrêté","https://www.impots.gouv.fr/international-particulier/mes-dividendes")],
 photos="Pexels (Mikhail Nilov, kaboompics). Carte : Natural Earth.",
 body="Ton PEA quand tu pars vivre hors de France :\n• il faut un domicile fiscal en France pour l'ouvrir ;\n• ton départ ne le ferme plus automatiquement, dans l'UE ou ailleurs ;\n• exception : si tu pars vers un État ou territoire non coopératif (ETNC), il doit être clôturé ;\n• plan de moins de 5 ans : impôt sur le revenu et prélèvements sociaux sur le gain ;\n• plan de plus de 5 ans : prélèvements sociaux seulement.\n\nLa liste des ETNC est fixée par arrêté : vérifie-la avant de partir, et préviens ta banque.",
 srcline="Sources : impots.gouv ; BOFiP (BOI-RPPM-RCM-40-50-20-20).",tags="#PEA #epargne #francaisdeletranger #fiscalite #fynovates"),
'succ':dict(hook="Tes parents vivent à l'étranger et toi en France ? Leur héritage peut être taxé en France, même leurs biens à l'étranger",
 yt="Parents à l'étranger, héritier en France : l'héritage peut être taxé en France",
 trace="residence_fiscale (235 occurrences, vu le 18/12) et choix_du_pays (105, vu le 17/12). brain_sections audience : intérêt pour construire et transmettre un patrimoine.",
 src=[("impots.gouv, « Biens imposables » (successions, international) : défunt domicilié hors de France, héritier domicilié en France au jour de la transmission et pendant au moins 6 ans au cours des 10 années précédentes : biens situés en France et hors de France ; sinon, biens situés en France","https://www.impots.gouv.fr/international-particulier/biens-imposables"),
      ("BOFiP BOI-ENR-DMTG-10-10-30 (en vigueur depuis le 12/09/2012 ; CGI, art. 750 ter) : même règle, sous réserve des conventions internationales","https://bofip.impots.gouv.fr/bofip/3543-PGP.html")],
 photos="Pexels (Han, Joaquin Carfagna, kaboompics). Carte : Natural Earth.",
 body="Quand le défunt vivait hors de France, la règle dépend de l'héritier. Deux conditions :\n• ton domicile fiscal est en France le jour de la transmission ;\n• il y a été au moins 6 ans sur les 10 années précédentes.\n\nLes deux réunies : les biens reçus sont taxables en France, où qu'ils soient. Sinon, seuls les biens situés en France le sont.\n\nUne convention fiscale peut changer la règle : compte tes années en France, et cherche la convention du pays concerné.",
 srcline="Sources : impots.gouv ; BOFiP (BOI-ENR-DMTG-10-10-30 ; CGI, art. 750 ter).",tags="#succession #heritage #patrimoine #francaisdeletranger #fynovates"),
'div12':dict(hook="Tu vis à l'étranger et ta société française te verse des dividendes ? La France prélève 12,8 %",
 yt="Non-résident et dividendes français : 12,8 % à la source, parfois 75 %",
 trace="remuneration_dirigeant (43 occurrences, vu le 15/12) et residence_fiscale (235, vu le 18/12). Angle différent des shorts pfu (résidents) et div10 (gérant majoritaire).",
 src=[("impots.gouv, « Mes dividendes » (modifié le 26/02/2026) : 12,8 % au 1er janvier 2026, sous réserve des conventions ; 75 % pour les revenus payés dans un État ou territoire non coopératif ; pas de prélèvements sociaux pour les non-résidents ; à porter en 2EE si une déclaration est déposée","https://www.impots.gouv.fr/international-particulier/mes-dividendes")],
 photos="Pexels (ready made, cottonbro studio). Carte : Natural Earth.",
 body="Dividendes de source française quand tu n'es pas résident fiscal de France :\n• 12,8 % prélevés à la source (taux en vigueur au 1er janvier 2026) ;\n• une convention fiscale peut prévoir un taux plus favorable ;\n• pas de prélèvements sociaux ;\n• 75 % s'ils sont payés dans un État ou territoire non coopératif ;\n• si tu déposes déjà une déclaration en France pour d'autres revenus, tes dividendes doivent y figurer.\n\nAvant de te verser un dividende, lis la convention entre la France et ton pays.",
 srcline="Source : impots.gouv (Mes dividendes, international).",tags="#dividendes #nonresident #francaisdeletranger #entrepreneur #fynovates"),
'eres':dict(hook="Tu as l'e-résidence estonienne ? Ça ne fait pas de toi un résident fiscal en Estonie",
 yt="E-résidence estonienne : ce n'est pas une résidence fiscale",
 trace="choix_de_structure (109 occurrences, vu le 21/12) : objection « le truc à la mode, j'en veux une aussi » ; choix_du_pays (105, vu le 17/12).",
 src=[("e-resident.gov.ee (site officiel), « Cross-border taxes for e-resident entrepreneurs » : l'e-résidence n'est pas une résidence fiscale ; un autre pays peut considérer la société comme résidente si elle y est dirigée, ou retenir un établissement stable ; critères : lieu des décisions, de l'activité, des clients","https://www.e-resident.gov.ee/blog/posts/cross-border-taxes-for-e-resident-entrepreneurs/"),
      ("e-resident.gov.ee, page d'accueil : identité numérique délivrée par l'État, création de société en ligne","https://www.e-resident.gov.ee/")],
 photos="Pexels (Sergei Gussev, Serra Nur Yılmaz). Carte : Natural Earth.",
 body="L'e-résidence estonienne est une identité numérique : elle permet de créer et de gérer une société en ligne.\n\nCe qu'elle ne change pas :\n• ce n'est pas une résidence fiscale ;\n• ton impôt personnel se déclare, en général, là où tu es résident fiscal ;\n• un autre pays peut taxer ta société si tu la diriges depuis chez lui ;\n• les fiscs regardent où se prennent les décisions, et où se trouvent l'activité et les clients.\n\nAvant de créer ta société, vérifie les règles du pays où tu vis.",
 srcline="Source : e-resident.gov.ee (site officiel de l'e-résidence).",tags="#estonie #eresidence #entrepreneur #fiscalite #fynovates"),
'thrs':dict(hook="Tu as gardé ton appartement en France au cas où ? La taxe d'habitation, elle, n'a pas disparu pour toi",
 yt="Logement gardé en France : taxe d'habitation et déclaration d'occupation",
 trace="manual_feedback : reel « 6 cases », dont « un logement gardé au cas où » (37 000 vues) ; residence_fiscale (235 occurrences, vu le 18/12).",
 src=[("service-public.gouv.fr F42 « Taxe d'habitation sur les résidences secondaires » (vérifié le 24/08/2026) : supprimée pour les résidences principales depuis le 01/01/2023 ; logement meublé à disposition ; situation au 1er janvier ; déclaration d'occupation avant le 1er juillet en cas de changement ou de première déclaration ; amende de 150 € par local","https://www.service-public.gouv.fr/particuliers/vosdroits/F42")],
 photos="Pexels (Camille Lemiale, Mathias Reding, Darya Sannikova). Carte : Natural Earth.",
 body="La taxe d'habitation n'est supprimée que pour les résidences principales.\n• Un logement meublé que tu peux occuper à tout moment, sans que ce soit ta résidence principale, reste taxé ;\n• c'est ta situation au 1er janvier qui compte, pour l'année entière ;\n• propriétaire : tu déclares qui occupe le logement, avant le 1er juillet en cas de changement ;\n• oubli ou erreur : 150 € d'amende par local.\n\nFais le point sur impots.gouv.fr, rubrique « Gérer mes biens immobiliers ».",
 srcline="Source : service-public.gouv.fr (F42).",tags="#immobilier #taxehabitation #francaisdeletranger #impots #fynovates"),
}
posts={}
for k,m in M.items():
    hk=m['hook']; pt=f"🔴 {hk}.\n\n{m['body']}\n\n{m['srcline']}\nPhotos : {m['photos']}\n\n{m['tags']}"
    posts[k]=dict(text=pt,tiktok_title=hk,yt_title=m['yt'][:100])
    md=[f"# Short actu « {k} » (22/12/2026)","",f"**Hook à l'écran :** 🔴🇫🇷 | {hk}","","## Voix (une ligne = un plan)",""]
    md+= [f"{i+1}. {l}" for i,l in enumerate(S[k])]
    md+=["","## Trace FynoBrain","",m['trace'],"","## Sources officielles ("+LU+")",""]+[f"- {t} : {u}" for t,u in m['src']]
    md+=["","## Crédits","",f"Photos : {m['photos']} Voix off générée par IA (ElevenLabs).","","## Texte du post","","```",pt,"```",""]
    open(f"{OUT}/{k}_SCRIPT_ET_SOURCES.md","w").write('\n'.join(md))
json.dump(posts,open(f"{OUT}/posts10.json","w"),ensure_ascii=False,indent=1)
print('ok',len(posts))
