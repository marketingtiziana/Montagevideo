# Métadonnées des shorts actu du 01/01/2027 : hook, trace FynoBrain, sources officielles,
# crédits photo et texte du post Metricool. Écrit output/short_quotidien/2027-01-01/<clé>_SCRIPT_ET_SOURCES.md
# et posts20.json. Usage : python3 shorts20.py
import json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')
OUT=os.path.join(R,'output/short_quotidien/2027-01-01'); os.makedirs(OUT,exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts20.py')).read().split('ST=dict')[0].replace('D=sys.argv[1]',''))
LU='lues le 01/01/2027'
EN='https://entreprendre.service-public.gouv.fr/vosdroits/'
SP='https://www.service-public.gouv.fr/particuliers/vosdroits/'
CC='https://www.conseil-constitutionnel.fr/decision/2026/2026919DC.htm'
AT='https://sede.agenciatributaria.gob.es/Sede/en_gb/'
NE=" Carte : Natural Earth."
M={
'monac':dict(hook="Tu es français et tu pars vivre à Monaco pour ne plus payer d'impôt ? En principe, la France continue de t'imposer",
 yt="Français à Monaco : pourquoi la France t'impose encore",
 trace="residence_fiscale (238 occurrences, vu le 24/12) et choix_du_pays (106, vu le 30/12) : croire qu'un pays à 0 % suffit. Objection du 24/12 : vouloir « ce qui est à zéro ».",
 src=[("Conseil d'État, décision n° 362237 du 11/04/2014 : texte de l'article 7-1 de la convention France-Monaco du 18/05/1963 (considérant 1), imposition de l'ensemble des revenus (considérant 3), exclusion des personnes qui ont toujours résidé à Monaco depuis leur naissance (considérant 9)","https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2014-04-11/362237"),("Sénat, réponse ministérielle sur la situation fiscale des Français de Monaco","https://www.senat.fr/questions/base/2016/qSEQ160823030.html")],
 photos="Pexels (Tetiana Stepanets, Chloé LAURENS, Vincent Gerbouin)."+NE,
 body="Ce que dit l'accord fiscal entre la France et Monaco, signé le 18 mai 1963 :\n• une personne de nationalité française qui transfère son domicile à Monaco paie l'impôt sur le revenu en France ;\n• les conditions sont les mêmes que si elle habitait encore en France ;\n• tous ses revenus comptent, pas seulement ceux de source française.\n\nUne exception confirmée par le Conseil d'État en 2014 : les Français nés à Monaco, qui y ont toujours vécu. D'autres cas particuliers existent.\n\nLa règle vise la nationalité française. Elle ne concerne pas les autres habitants de Monaco.\n\nAvant de choisir Monaco, fais vérifier ta situation.",
 srcline="Source : Conseil d'État, décision n° 362237 du 11 avril 2014 (article 7 de la convention France-Monaco).",tags="#monaco #residencefiscale #impots #francaisdeletranger #fynovates"),
'esp210':dict(hook="Tu as une maison de vacances en Espagne, et tu vis en France ? Même sans la louer, tu dois y payer un impôt",
 yt="Maison de vacances en Espagne : l'impôt à payer même sans louer",
 trace="residence_fiscale (238 occurrences, vu le 24/12) et mise_en_conformite (60, vu le 30/12). Les posts sur les règles espagnoles ont fait 57 000 vues (retour manuel). Nouvelles dates à partir du 01/01/2027.",
 src=[("Agencia Tributaria, manuel des non-résidents (décembre 2026), « Imputed income from urban property » : 2 % ou 1,1 % de la valeur cadastrale, sans déduction de frais, 19 % pour les résidents de l'UE, 24 % pour les autres",AT+"ayuda/manuales-videos-folletos/manuales-practicos/manual-tributacion-no-residentes/capitulo-03-tributacion-rentas-comunes-nr/rentas-imputadas-bienes-inmuebles-urbanos.html"),("Agencia Tributaria, note sur les délais du modelo 210 (Orden HAC/623/2026) : du 1er avril au 31 décembre 2027 pour l'année 2026",AT+"todas-gestiones/impuestos-tasas/impuesto-sobre-renta-no-residentes/modelo-210-irnr______a-no-residentes-permanente_/nota-modificaciones-plazos-presentacion-modelo-210.html")],
 photos="Pexels (Santiago Boada, Ana Hidalgo Burgos, Elīna Arāja).",
 body="Tu es propriétaire en Espagne sans y être résident fiscal ? L'Espagne taxe un revenu fictif, même si le logement est vide.\n\nLe calcul :\n• 2 % de la valeur cadastrale, ou 1,1 % dans certaines communes où les valeurs ont été révisées ;\n• puis 19 % si tu vis dans l'Union européenne, 24 % si tu vis ailleurs (hors Islande, Norvège et Liechtenstein).\n\nExemple : valeur cadastrale de 100 000 €. À 2 %, l'impôt est de 380 € par an.\n\nLe montant baisse si tu n'as pas possédé le logement toute l'année, ou si tu l'as loué une partie de l'année. Les loyers se déclarent à part. À plusieurs propriétaires, chacun déclare sa part.\n\nFormulaire : modelo 210. Pour l'année 2026, du 1er avril au 31 décembre 2027.\n\nLa valeur cadastrale est écrite sur ta taxe foncière espagnole (IBI).",
 srcline="Source : Agencia Tributaria (manuel des non-résidents, décembre 2026).",tags="#espagne #residencesecondaire #immobilier #impots #fynovates"),
'cni27':dict(hook="Ta carte d'identité française date de 2012, et elle a l'air périmée ? Elle est peut-être encore valable, jusqu'en 2027",
 yt="Carte d'identité de 2012 : valable jusqu'en 2027 ?",
 trace="complexite_administrative (212 occurrences, vu le 29/12) et banque_et_paiements (462, vu le 29/12) : se faire refuser un dossier à cause d'un document. Page lue dans la fournée du 31/12, gardée pour aujourd'hui.",
 src=[("service-public.gouv.fr F32303 « Peut-on voyager avec une carte d'identité de plus de 10 ans ? » (vérifié le 28/12/2026) : 15 ans, tableau 2012 et 2013, condition de majorité, pays qui acceptent, tolèrent ou refusent",SP+"F32303")],
 photos="Pexels (el jusuf, Timur Weber)."+NE,
 body="Les anciennes cartes bleues plastifiées, faites pour des adultes, sont valables 15 ans au lieu de 10. La date écrite dessus n'a pas changé.\n\n• carte délivrée en 2012 : valable jusqu'en 2027 ;\n• carte délivrée en 2013 : valable jusqu'en 2028 ;\n• condition : avoir été majeur le jour de la délivrance.\n\nRegarde le jour et le mois : l'extension est de 5 ans, pas plus.\n\nEn voyage :\n• certains pays l'acceptent, comme l'Italie, la Grèce ou la Suisse ;\n• l'Espagne et le Portugal la tolèrent d'habitude, sans position officielle ;\n• l'Albanie, la Belgique, la Bosnie-Herzégovine, la Lituanie, la Norvège et la Roumanie ne l'acceptent pas.\n\nSi tu as un passeport valable, prends-le. Sinon, tu peux demander un renouvellement anticipé pour aller dans un pays qui la tolère ou la refuse.",
 srcline="Source : service-public.gouv.fr (F32303).",tags="#cartedidentite #voyage #demarches #francaisdeletranger #fynovates"),
'thai180':dict(hook="Tu vis en Thaïlande plus de 180 jours par an ? Tu y deviens résident fiscal",
 yt="Thaïlande : plus de 180 jours par an et tu es résident fiscal",
 trace="choix_du_pays (106 occurrences, vu le 30/12) et residence_fiscale (238, vu le 24/12) : croire que le pays choisi pour la vie n'impose rien. Déclic du 24/12 sur la règle des 6 mois et un jour.",
 src=[("The Revenue Department of Thailand, « Personal Income Tax » (mis à jour le 21/03/2024) : résident au-delà de 180 jours cumulés sur l'année civile, revenus étrangers apportés en Thaïlande, taux jusqu'à 35 %, déclaration avant la fin mars","https://www.rd.go.th/english/6045.html"),("Conseil d'État, décision n° 362237 (considérant 1) : texte des articles 4 A et 4 B du code général des impôts (foyer, activité professionnelle, centre des intérêts économiques)","https://www.conseil-etat.fr/fr/arianeweb/CE/decision/2014-04-11/362237")],
 photos="Pexels (Ariyan, Ruby Ruby)."+NE,
 body="La règle du fisc thaïlandais :\n• plus de 180 jours sur l'année civile, en une ou plusieurs fois : tu es résident ;\n• le résident paie l'impôt sur ses revenus de Thaïlande ;\n• en principe, il le paie aussi sur la part de ses revenus étrangers qu'il apporte en Thaïlande ;\n• le taux est progressif, jusqu'à 35 % ;\n• la déclaration se fait au plus tard fin mars, pour l'année d'avant.\n\nÀ 180 jours ou moins, seuls les revenus de source thaïlandaise y sont imposés.\n\nDes exceptions existent, et les règles sur l'argent apporté de l'étranger peuvent changer : vérifie auprès du fisc thaïlandais.\n\nCôté France, partir ne suffit pas toujours : ton foyer, ton travail ou tes intérêts économiques peuvent te garder résident fiscal français.",
 srcline="Sources : Revenue Department (Thaïlande) ; code général des impôts, article 4 B.",tags="#thailande #residencefiscale #vivrealetranger #impots #fynovates"),
'permi7':dict(hook="Tu pars à l'étranger et tu comptes y conduire ? Dans certains pays, ton permis français ne suffit pas",
 yt="Conduire à l'étranger : le permis international avant de partir",
 trace="complexite_administrative (212 occurrences, vu le 29/12) et timing_structuration (147, vu le 30/12) : ce qu'il faut faire avant le départ. Angle différent des shorts permi (Espagne) et permr (retour en France).",
 src=[("service-public.gouv.fr F11534 « Permis international pour conduire à l'étranger » (vérifié le 01/01/2027) : pays, 7,50 €, 1 mois avant, résidence normale de 185 jours, échange ou permis local",SP+"F11534")],
 photos="Pexels (Sydney Haws, Ridwan Nugraha)."+NE,
 body="Le permis de conduire international, en bref :\n• inutile dans l'Union européenne, au Royaume-Uni et en Suisse ;\n• ailleurs, certains pays le demandent en plus du permis français ;\n• il coûte 7,50 €, et la demande se fait en ligne sur le site de France Titres (ANTS) ;\n• fais-la au moins 1 mois avant le départ.\n\nLe piège : si tu vis déjà à l'étranger plus de 185 jours par an, tu ne peux pas le demander en France. Exception : études, formation, stage ou mission d'une durée déterminée.\n\nDans ce cas, tu dois échanger ton permis français sur place, si c'est possible, ou obtenir un permis local.\n\nAvant de partir, vérifie la règle auprès du consulat de ton pays d'arrivée. Certains pays ne reconnaissent ni l'un ni l'autre.",
 srcline="Source : service-public.gouv.fr (F11534).",tags="#permisinternational #voyage #vivrealetranger #demarches #fynovates"),
'arce60':dict(hook="Tu es au chômage et tu crées ton entreprise ? Tu peux recevoir 60 % de tes droits restants, en 2 fois",
 yt="Chômage et création d'entreprise : 60 % de tes droits en 2 fois",
 trace="timing_structuration (147 occurrences, vu le 30/12) : dans quel ordre créer sa société ; remuneration_dirigeant (45, vu le 28/12). Angle différent des shorts udeux (chômage en Europe) et ati6 (arrêt d'activité).",
 src=[("Unédic, « Aide à la reprise ou à la création d'entreprise (ARCE) » (mis à jour le 05/10/2026) : 60 %, 2 versements, 6 mois, pas de CDI à temps plein, ACRE, création après la fin du contrat, pas de cumul","https://www.unedic.org/la-reglementation/fiches-thematiques/aide-la-reprise-ou-la-creation-dentreprise-arce"),("France Travail, « Aide à la reprise et à la création d'entreprise (ARCE) » : 60 %, retenue de 3 %","https://www.francetravail.fr/candidat/je-creereprends-une-entreprise/les-aides-financieres-creation-d/aide-a-la-reprise-et-a-la-creati.html")],
 photos="Pexels (Monstera Production, Polina Zimmerman)."+NE,
 body="L'ARCE, l'aide à la reprise ou à la création d'entreprise :\n• 60 % des allocations chômage qu'il te reste à toucher, moins 3 % pour les retraites complémentaires ;\n• une moitié au début de l'activité, l'autre 6 mois après ;\n• exemple : 20 000 € de droits restants, 12 000 € d'aide avant la retenue.\n\nLes conditions :\n• créer l'entreprise après la fin de ton contrat de travail ;\n• avoir obtenu l'ACRE ;\n• pour le deuxième versement : toujours exercer l'activité, et ne pas avoir de CDI à temps plein.\n\nLe taux est de 60 % pour les contrats de travail terminés depuis le 1er juillet 2023.\n\nAttention : avec l'ARCE, tu ne peux plus cumuler tes allocations avec les revenus de ton activité. Compare les deux options avec France Travail avant de créer.",
 srcline="Sources : Unédic ; France Travail.",tags="#creationentreprise #chomage #arce #francetravail #fynovates"),
'retr1k':dict(hook="Tu touches une retraite imposée en France ? Ton abattement de 10 % est maintenant limité à 1 000 €",
 yt="Retraite : l'abattement de 10 % limité à 1 000 €",
 trace="peur_du_controle (80 occurrences, vu le 28/12) et complexite_administrative (212, vu le 29/12) : découvrir trop tard une règle qui change. Actualité : loi de finances pour 2027, sujet gardé le 31/12.",
 src=[("Conseil constitutionnel, décision n° 2026-919 DC du 30/12/2026, § 74 à 84 : plafond de 1 000 €, ancien plafond de 4 439 €, total des pensions du foyer fiscal, pensions d'invalidité et alimentaires exclues",CC),("Sénat, rapport n° 284 (2026-2027) sur le PLF 2027, article 3 : pour l'imposition des revenus de 2026, ancienne règle maintenue pour les foyers qui avaient des pensions de retraite en 2025 et n'ont pas payé d'impôt sur le revenu pour cette année-là","https://www.senat.fr/rap/r26-284/r26-284_mono.html")],
 photos="Pexels (T Leish, RDNE Stock project)."+NE,
 body="L'abattement, c'est la somme enlevée de ta retraite avant de calculer l'impôt sur le revenu.\n\nCe qui change avec la loi de finances pour 2027, validée sur ce point par le Conseil constitutionnel le 30 décembre 2026 :\n• l'abattement reste de 10 %, mais il est limité à 1 000 € pour les retraites ;\n• avant, la limite était de 4 439 € ;\n• elle vaut pour tout le foyer fiscal, pas par personne.\n\nExemple : un couple touche 30 000 € de retraites. Il déduisait 3 000 €, il déduit maintenant 1 000 €. Son revenu imposable monte de 2 000 €.\n\nUne exception pour les revenus de 2026 : les foyers qui touchaient déjà une retraite en 2025, sans payer d'impôt sur le revenu cette année-là, gardent l'ancienne règle, sous conditions.\n\nLes pensions d'invalidité et les pensions alimentaires ne sont pas concernées.\n\nTu vis à l'étranger ? Vérifie d'abord quel pays impose ta retraite.",
 srcline="Sources : Conseil constitutionnel, décision n° 2026-919 DC ; Sénat, rapport sur la loi de finances pour 2027.",tags="#retraite #impots #loidefinances #pouvoirdachat #fynovates"),
'itin3':dict(hook="Tu as un numéro fiscal américain à ton nom ? Si tu ne l'utilises pas pendant 3 ans, il expire",
 yt="ITIN : ton numéro fiscal américain peut expirer",
 trace="complexite_administrative (212 occurrences, vu le 29/12) : ne plus s'y retrouver entre les numéros de sa société (pattern du 21/12). Angle différent du short ein (numéro de la LLC).",
 src=[("IRS, « How to renew an ITIN » (mis à jour le 17/11/2026) : expiration le 31 décembre après 3 années fiscales de suite sans utilisation, formulaire W-7, retard, pénalités et intérêts, cas des formulaires 1099","https://www.irs.gov/tin/itin/how-to-renew-an-itin")],
 photos="Pexels (André Eusébio, Polina Tankilevitch)."+NE,
 body="L'ITIN est un numéro fiscal américain personnel, pour ceux qui n'ont pas de numéro de sécurité sociale américain.\n\nÀ savoir :\n• il expire le 31 décembre, après 3 années fiscales de suite sans apparaître sur une déclaration d'impôt américaine ;\n• s'il a expiré et que tu dois le mettre sur une déclaration, tu dois le renouveler avec le formulaire W-7 ;\n• sinon, le traitement peut prendre du retard, avec un risque de pénalités et d'intérêts.\n\nIl apparaît seulement sur des documents qui déclarent tes paiements, comme un formulaire 1099 ? Pas besoin de le renouveler.\n\nNe le confonds pas avec l'EIN, le numéro de ta LLC.\n\nRegarde la date de ta dernière déclaration américaine.",
 srcline="Source : IRS (How to renew an ITIN).",tags="#ITIN #LLC #etatsunis #entrepreneur #fynovates"),
'depg10':dict(hook="Tu quittes ton logement en France pour partir à l'étranger ? Ton propriétaire a 1 ou 2 mois pour te rendre ton dépôt de garantie",
 yt="Dépôt de garantie : 10 % du loyer par mois de retard",
 trace="timing_structuration (147 occurrences, vu le 30/12) : quitter la France, le cap le plus dur (pattern du 17/12) ; complexite_administrative (212, vu le 29/12).",
 src=[("service-public.gouv.fr F31269 « Dépôt de garantie dans un bail d'habitation » (vérifié le 09/06/2026) : 1 mois ou 2 mois, remise des clés, 10 % du loyer hors charges par mois commencé, adresse non donnée, lettre recommandée",SP+"F31269")],
 photos="Pexels (Kindel Media, cottonbro studio)."+NE,
 body="Le délai pour te rendre le dépôt de garantie, en France :\n• 1 mois si l'état des lieux de sortie est conforme à celui d'entrée ;\n• 2 mois s'il y a des différences ;\n• le délai part du jour où tu rends les clés.\n\nEn cas de retard, le propriétaire te doit en plus 10 % du loyer mensuel, hors charges, pour chaque mois commencé.\n\nExemple : loyer de 800 € hors charges, 3 mois de retard : 240 € de plus.\n\nAttention : si le retard vient du fait que tu n'as pas donné ta nouvelle adresse en rendant les clés, cette pénalité ne s'applique pas.\n\nPour réclamer : lettre recommandée avec avis de réception.\n\nDonne ta nouvelle adresse par écrit le jour des clés, même à l'étranger.",
 srcline="Source : service-public.gouv.fr (F31269).",tags="#depotdegarantie #location #demenagement #vivrealetranger #fynovates"),
'urs30':dict(hook="Tu es indépendant, ou tu as des salariés en France ? L'Urssaf peut contrôler tes 3 dernières années",
 yt="Contrôle Urssaf : 3 ans en arrière, et 30 jours pour répondre",
 trace="peur_du_controle (80 occurrences, vu le 28/12) et mise_en_conformite (60, vu le 30/12) : peur d'un contrôle et politique de l'autruche. Angle différent des shorts esfp et rectif (contrôle du fisc).",
 src=[("entreprendre.service-public.gouv.fr F21209 « Quels sont les délais de prescription en matière de cotisations sociales ? » (vérifié le 04/11/2025) : 3 ans, 5 ans en cas de fraude ou de travail dissimulé, avis 30 jours avant, lettre d'observations, 30 jours au moins pour répondre",EN+"F21209")],
 photos="Pexels (Ron Lach, Zulfugar Karimov)."+NE,
 body="Le contrôle Urssaf, étape par étape :\n• un avis de contrôle, en principe au moins 30 jours avant ;\n• l'Urssaf vérifie tes cotisations et les montants déclarés ;\n• en général, elle peut remonter sur les 3 années civiles d'avant. C'est 5 ans en cas de fraude ou de travail dissimulé ;\n• à la fin, tu reçois une lettre d'observations : tout est correct, des remarques, ou des cotisations à régulariser ;\n• tu as au moins 30 jours pour répondre. Pendant ce délai, pas de mise en demeure.\n\nÇa concerne les employeurs et les travailleurs indépendants.\n\nGarde tes factures, tes contrats et tes déclarations bien classés.",
 srcline="Source : entreprendre.service-public.gouv.fr (F21209).",tags="#urssaf #independant #microentreprise #controle #fynovates"),
}
posts={}
for k,m in M.items():
    hk=m['hook']; pt=f"🔴 {hk}.\n\n{m['body']}\n\n{m['srcline']}\nPhotos : {m['photos']}\n\n{m['tags']}"
    posts[k]=dict(text=pt,tiktok_title=hk,yt_title=m['yt'][:100])
    md=[f"# Short actu « {k} » (01/01/2027)","",f"**Hook à l'écran :** 🔴🇫🇷 | {hk}","","## Voix (une ligne = un plan)",""]
    md+= [f"{i+1}. {l}" for i,l in enumerate(S[k])]
    md+=["","## Trace FynoBrain","",m['trace'],"","## Sources officielles ("+LU+")",""]+[f"- {t} : {u}" for t,u in m['src']]
    md+=["","## Crédits","",f"Photos : {m['photos']} Voix off générée par IA (ElevenLabs).","","## Texte du post","","```",pt,"```",""]
    open(f"{OUT}/{k}_SCRIPT_ET_SOURCES.md","w").write('\n'.join(md))
json.dump(posts,open(f"{OUT}/posts20.json","w"),ensure_ascii=False,indent=1)
print('ok',len(posts))
