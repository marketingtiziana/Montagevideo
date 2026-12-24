# Métadonnées des shorts actu du 24/12/2026 : hook, trace FynoBrain, sources officielles,
# crédits photo et texte du post Metricool. Écrit output/short_quotidien/2026-12-24/<clé>_SCRIPT_ET_SOURCES.md
# et posts12.json. Usage : python3 shorts12.py
import json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')
OUT=os.path.join(R,'output/short_quotidien/2026-12-24'); os.makedirs(OUT,exist_ok=True)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts12.py')).read().split('ST=dict')[0].replace('D=sys.argv[1]',''))
LU='lues le 24/12/2026'
M={
'tvars':dict(hook="Ta société déclare la TVA une seule fois par an ? C'est fini depuis le 1er janvier 2027",
 yt="TVA : la déclaration une fois par an, c'est fini depuis 2027",
 trace="tva (62 occurrences, vu le 15/12) et complexite_administrative (207, vu le 21/12) : suivre les échéances de sa société. Actualité du 1er janvier 2027. Angle différent des shorts tvafr (seuils de franchise) et efact (facture électronique).",
 src=[("impots.gouv, « Le régime simplifié d'imposition à la TVA est supprimé à compter du 1er janvier 2027 » (LF 2025, art. 38) : CA3 trimestrielle jusqu'à 1 M€ l'année précédente et 1,1 M€ l'année en cours, mensuelle au-delà ; bascule automatique ; dernière CA12 au plus tard le 04/05/2027 pour les exercices clos au 31/12/2026","https://www.impots.gouv.fr/actualite/le-regime-simplifie-dimposition-la-tva-est-supprime-compter-du-1er-janvier-2027"),
      ("entreprendre.service-public.gouv.fr A19171 (publié le 03/12/2026) : mêmes règles","https://entreprendre.service-public.gouv.fr/actualites/A19171")],
 photos="Pexels (MART PRODUCTION, Mikhail Nilov). Carte : Natural Earth.",
 body="Le régime simplifié de TVA est supprimé depuis le 1er janvier 2027 (sauf pour les exploitants agricoles).\n• à la place : une déclaration CA3 par trimestre ;\n• chaque mois si ton chiffre d'affaires dépasse 1 million d'euros l'année précédente, ou 1,1 million l'année en cours ;\n• le changement est automatique, sans démarche ;\n• exercice clos au 31 décembre 2026 : dernière déclaration annuelle (CA12) au plus tard le 4 mai 2027 ;\n• exercice décalé : le changement se fait à la clôture de ton exercice 2026/2027.\n\nEn franchise de TVA, tu n'es pas concerné. Note tes nouvelles échéances.",
 srcline="Sources : impots.gouv ; entreprendre.service-public.gouv.fr (A19171).",tags="#TVA #entrepreneur #societe #fiscalite #fynovates"),
'delax':dict(hook="Ta LLC est dans le Delaware ? Elle doit 400 $ par an à l'État, même si elle ne gagne rien",
 yt="LLC au Delaware : 400 $ de taxe par an, même sans revenu",
 trace="choix_de_structure (109 occurrences, vu le 21/12) : « mon pote a une LLC, j'en veux une aussi » ; cout_et_frais (77, vu le 21/12) : besoin de connaître le coût annuel complet. call_insights du 21/12 : « ce que tu paies vraiment pour une société à l'étranger ». Angle différent des shorts llc, boi et ein.",
 src=[("Delaware Division of Corporations, « LLC/LP/GP Franchise Tax Instructions » : taxe annuelle de 400 $ pour toute LLC créée ou enregistrée dans l'État, au plus tard le 1er juin ; pénalité de 200 $ et 1,5 % d'intérêts par mois ; pas de prorata ; pas de rapport annuel ; alerte sur les faux courriers","https://corp.delaware.gov/alt-entitytaxinstructions/")],
 photos="Pexels (Maria Von Losch, Mehmet Suat Gunerli). Carte : Natural Earth.",
 body="La taxe annuelle des LLC du Delaware :\n• 400 $ par an, pour toutes les LLC créées ou enregistrées dans l'État ;\n• montant fixe, qui ne dépend pas de tes revenus ;\n• à payer au plus tard le 1er juin, pour l'année précédente ;\n• en retard : 200 $ de pénalité, plus 1,5 % d'intérêts par mois ;\n• pas de prorata, même si ta LLC n'a été active qu'une partie de l'année.\n\nMéfie-toi des courriers et e-mails qui ne viennent ni de l'État, ni de ton agent enregistré : l'État alerte sur des arnaques.\n\nTa LLC est dans un autre État ? Les règles changent : vérifie sur son site officiel.",
 srcline="Source : State of Delaware, Division of Corporations (corp.delaware.gov).",tags="#LLC #delaware #entrepreneur #societe #fynovates"),
'ficoba':dict(hook="Tu as un compte bancaire en France ? Il est dans un fichier du fisc, jusqu'à 10 ans après sa fermeture",
 yt="FICOBA : le fichier du fisc qui liste tes comptes bancaires",
 trace="banque_et_paiements (454 occurrences, 1er thème, vu le 21/12) et peur_du_controle (79, vu le 21/12) : « si je mets ma vraie adresse en France, ça remonte pas quelque part ? ». Angle différent des shorts crs (échange entre pays) et ficp (crédits impayés).",
 src=[("service-public.gouv.fr F2233 « Ficoba » (vérifié le 21/07/2026) : tous les comptes et coffres en France ; fichier géré par la DGFiP ; identité, adresse, numéro ; ni solde ni opérations ; 7 jours pour l'actualiser ; conservation 10 ans après la clôture ; opposition impossible ; accès gratuit en ligne","https://www.service-public.gouv.fr/particuliers/vosdroits/F2233")],
 photos="Pexels (Kadir Avşar, Mikhail Nilov). Carte : Natural Earth.",
 body="Le FICOBA est le fichier national des comptes bancaires, géré par les finances publiques.\n• il liste tous les comptes ouverts en France, et les coffres-forts loués en France ;\n• il contient ton identité, ton adresse, la banque et le numéro du compte ;\n• il ne contient ni ton solde, ni le détail de tes opérations ;\n• la banque l'actualise dans les 7 jours (ouverture, modification, clôture) ;\n• les informations restent 10 ans après la clôture ;\n• tu ne peux pas t'y opposer.\n\nTu peux demander gratuitement la liste de tes comptes dans ton espace impots.gouv.fr, rubrique « Autres services ». Utile pour retrouver un ancien compte, ou repérer une usurpation d'identité.",
 srcline="Source : service-public.gouv.fr (F2233).",tags="#banque #ficoba #comptebancaire #fiscalite #fynovates"),
'cptd':dict(hook="Tu encaisses ta micro-entreprise sur ton compte perso ? À partir d'un seuil, la loi t'oblige à séparer",
 yt="Micro-entreprise : quand un compte bancaire dédié devient obligatoire",
 trace="banque_et_paiements (454 occurrences, vu le 21/12) et complexite_administrative (207) : « j'ai encaissé sur une néobanque sans statut, maintenant je suis largué » (2 occurrences, vu le 21/12). Suite logique du short nosta.",
 src=[("entreprendre.service-public.gouv.fr F35991 « Compte bancaire du micro-entrepreneur » (vérifié le 28/05/2026) : compte dédié obligatoire au-delà de 10 000 € de chiffre d'affaires pendant 2 années consécutives ; obligatoire sans seuil pour une activité commerciale ; compte professionnel non exigé ; mention EI ; droit au compte en cas de refus","https://entreprendre.service-public.gouv.fr/vosdroits/F35991")],
 photos="Pexels (Anna Shvets, Mikhail Nilov). Carte : Natural Earth.",
 body="Compte bancaire et micro-entreprise :\n• un compte dédié est obligatoire si ton chiffre d'affaires dépasse 10 000 € pendant 2 années consécutives ;\n• activité commerciale : il est obligatoire, quel que soit ton chiffre d'affaires ;\n• un compte professionnel n'est pas exigé : un compte courant distinct, réservé à ton activité, peut suffire ;\n• il doit porter la mention « entrepreneur individuel » ou « EI » ; certaines banques limitent l'usage professionnel d'un compte personnel ;\n• refus de la banque : demande une lettre de refus, puis saisis la Banque de France (droit au compte).\n\nSépare tes comptes avant d'atteindre le seuil.",
 srcline="Source : entreprendre.service-public.gouv.fr (F35991).",tags="#microentreprise #autoentrepreneur #banque #entrepreneur #fynovates"),
'cryp':dict(hook="Tu vis en France avec un compte crypto sur une plateforme étrangère ? Oublié, c'est 750 € d'amende",
 yt="Compte crypto à l'étranger non déclaré : 750 € d'amende par compte",
 trace="peur_du_controle (79 occurrences, vu le 21/12) et mise_en_conformite (59, vu le 21/12) : peur de ce qui remonte au fisc. Angle différent du short carf (échange de données entre pays) et du post « compte oublié : 1 500 € » (comptes bancaires).",
 src=[("service-public.gouv.fr F34342 « Doit-on déclarer les comptes ouverts à l'étranger ? » (vérifié le 09/07/2026) : actifs numériques : 750 € par compte non déclaré, 1 500 € si la valeur dépasse 50 000 € à un moment de l'année ; majoration de 80 % sur les rappels d'impôt","https://www.service-public.gouv.fr/particuliers/vosdroits/F34342"),
      ("impots.gouv, « Comment déclarer mes comptes […] détenus à l'étranger ? » (modifié le 10/03/2026) : personnes domiciliées en France ; comptes ouverts, détenus, utilisés ou clos ; formulaire 3916 / 3916 bis, avec la déclaration de revenus","https://www.impots.gouv.fr/international-particulier/questions/je-viens-ou-je-reviens-en-france-et-je-ne-conserve-pas-dinterets")],
 photos="Pexels (Alesia Kozik). Carte : Natural Earth.",
 body="Comptes d'actifs numériques à l'étranger, si ton domicile fiscal est en France :\n• tu déclares chaque année tous les comptes ouverts, détenus, utilisés ou clos, même sans vente ;\n• oubli : 750 € d'amende par compte ;\n• 1 500 € par compte si sa valeur a dépassé 50 000 € à un moment de l'année ;\n• majoration de 80 % sur les rappels d'impôt liés à un compte non déclaré ;\n• formulaire n° 3916 / 3916 bis, en même temps que ta déclaration de revenus.\n\nFais la liste de tes plateformes, y compris celles que tu n'utilises plus.",
 srcline="Sources : service-public.gouv.fr (F34342) ; impots.gouv.",tags="#crypto #bitcoin #impots #fiscalite #fynovates"),
'ccas':dict(hook="Tu te sers dans le compte de ta SARL ? Devoir de l'argent à ta propre société, c'est interdit",
 yt="Compte courant d'associé négatif : interdit en SARL et en SAS",
 trace="remuneration_dirigeant (43 occurrences, vu le 15/12) : comment sortir l'argent de sa société. Angle différent des shorts div10 et pfu (dividendes).",
 src=[("entreprendre.service-public.gouv.fr F32966 « Compte courant d'associé » (vérifié le 16/10/2026) : compte débiteur = l'associé doit de l'argent à la société ; interdit aux dirigeants et associés personnes physiques de SARL, et aux dirigeants de SA et SAS ; possible en SCI ; possible pour une société associée (C. com., art. L223-21 et L227-12)","https://entreprendre.service-public.gouv.fr/vosdroits/F32966")],
 photos="Pexels (Jakub Zerdzicki, Mikhail Nilov). Carte : Natural Earth.",
 body="Le compte courant d'associé suit ce que tu prêtes à ta société, et ce que tu en retires.\n• positif : ta société te doit de l'argent, c'est permis ;\n• négatif (débiteur) : c'est toi qui dois de l'argent à ta société ;\n• SARL : interdit aux dirigeants et aux associés personnes physiques ;\n• SAS et SA : interdit aux dirigeants visés par la loi ;\n• SCI : possible pour les associés personnes physiques ;\n• une société associée peut, elle, avoir un compte débiteur.\n\nRegarde le solde de ton compte courant avant la fin de ton exercice.",
 srcline="Source : entreprendre.service-public.gouv.fr (F32966).",tags="#SARL #SAS #dirigeant #entrepreneur #fynovates"),
'rel40':dict(hook="Ton client professionnel te paie en retard ? Il te doit 40 € de plus. Et des pénalités",
 yt="Client en retard de paiement : 40 € d'indemnité et des pénalités",
 trace="banque_et_paiements (454 occurrences, vu le 21/12) : stress des premiers encaissements clients (vu le 18/12). call_insights du 18/12 : « le moment où tu encaisses ta première facture ».",
 src=[("entreprendre.service-public.gouv.fr F23211 « Délais de paiement entre professionnels et pénalités de retard » (vérifié le 07/08/2026) : 30 jours en principe, 60 jours après la facture ou 45 jours fin de mois si c'est convenu ; indemnité de 40 € par facture ; pénalités par jour de retard, au moins 3 fois le taux d'intérêt légal, sans relance ; mentions dans les CGV et sur la facture","https://entreprendre.service-public.gouv.fr/vosdroits/F23211")],
 photos="Pexels (Nicola Barts, MART PRODUCTION). Carte : Natural Earth.",
 body="Les délais de paiement entre professionnels, en France :\n• en principe : 30 jours après la livraison ou la fin de la prestation ;\n• plus long si c'est convenu : 60 jours après la facture, ou 45 jours fin de mois ;\n• en retard : une indemnité de 40 € par facture (pour les actes de commerce) ;\n• et des pénalités par jour de retard, d'au moins 3 fois le taux de l'intérêt légal ;\n• elles s'appliquent sans relance ni mise en demeure.\n\nLes pénalités et l'indemnité doivent figurer dans tes conditions générales de vente, et l'indemnité aussi sur tes factures. Certains secteurs ont des délais spécifiques.",
 srcline="Source : entreprendre.service-public.gouv.fr (F23211).",tags="#facture #freelance #entrepreneur #tresorerie #fynovates"),
'udeux':dict(hook="Tu es au chômage et tu veux partir vivre en Europe ? Tu peux garder tes allocations françaises pendant 3 mois",
 yt="Chômage : garder tes allocations 3 mois en Europe avec le document U2",
 trace="timing_structuration (143 occurrences, vu le 17/12) et choix_du_pays (105, vu le 17/12) : préparer son départ sans se précipiter.",
 src=[("France Travail, « Je pars chercher un emploi en Europe » : allocations maintenues 3 mois maximum dans la limite des droits restants ; document U2 avant le départ ; inscription dans les 7 jours ; contrôle de la recherche d'emploi","https://www.francetravail.fr/candidat/mes-droits-aux-aides-et-allocati/lallocation-chomage-a-letranger/je-pars-chercher-un-emploi-en-eu.html"),
      ("Your Europe (Commission européenne), « Transfert des allocations de chômage » : chômage complet ; inscription depuis au moins 4 semaines, sauf exception ; U2 valable pour un seul pays","https://europa.eu/youreurope/citizens/work/social-security-and-benefits/transferring-unemployment-benefits/index_fr.htm")],
 photos="Pexels (Pew Nguyen, Tima Miroshnichenko). Carte : Natural Earth.",
 body="Garder ton allocation chômage française en partant chercher un emploi dans l'Union européenne, l'EEE ou en Suisse :\n• 3 mois maximum, dans la limite de tes droits restants ;\n• être inscrit au chômage depuis au moins 4 semaines, sauf exception ;\n• demander le document U2 à France Travail avant ton départ ; il vaut pour un seul pays ;\n• t'inscrire à l'emploi sur place dans les 7 jours ;\n• au-delà, le paiement ne reprend qu'à la date d'inscription, et la fin des 3 mois ne change pas.\n\nRoyaume-Uni : les règles dépendent de ta situation, demande à ton conseiller.",
 srcline="Sources : France Travail ; Your Europe (Commission européenne).",tags="#chomage #vivrealetranger #europe #francaisdeletranger #fynovates"),
'loisu':dict(hook="Tu vis en Espagne ou au Portugal ? Ta succession suivra en principe la loi de ce pays. Pas la loi française",
 yt="Vivre en Espagne ou au Portugal : quelle loi pour ta succession ?",
 trace="choix_du_pays (105 occurrences, vu le 17/12) et residence_fiscale (235, vu le 18/12) : ce que change vraiment un changement de pays. Angle différent des shorts succ (droits de succession) et don100 (donation).",
 src=[("Your Europe (Commission européenne), « Planifier sa succession transfrontière » : loi du dernier pays de résidence en principe ; choix possible de la loi de sa nationalité, clair et explicite, dans un testament ou une déclaration séparée ; tous les biens ; ne couvre ni les droits de succession ni le régime matrimonial ; Danemark et Irlande non concernés","https://europa.eu/youreurope/citizens/family/inheritances/planning-inheritance/index_fr.htm")],
 photos="Pexels (Taras Chuiko, T Leish). Carte : Natural Earth.",
 body="La règle européenne sur les successions :\n• en principe, c'est la loi du dernier pays de l'UE où tu as vécu qui s'applique ;\n• elle décide qui hérite, de quelle part, et s'il existe une part réservée aux enfants ;\n• elle vaut pour tous tes biens, où qu'ils soient ;\n• tu peux choisir la loi de ta nationalité, dans un testament ou une déclaration séparée ;\n• ce choix ne change pas les droits de succession à payer ;\n• la règle ne s'applique ni au Danemark, ni en Irlande.\n\nTu as changé de pays ? Fais relire ton testament par un notaire.",
 srcline="Source : Your Europe (Commission européenne).",tags="#succession #espagne #portugal #francaisdeletranger #fynovates"),
'estdd':dict(hook="Ta société estonienne paie 0 % d'impôt ? Seulement tant que tu ne te verses rien",
 yt="Société en Estonie : 0 % d'impôt, jusqu'au jour où tu te paies",
 trace="choix_de_structure (109 occurrences, vu le 21/12) : vouloir une structure à la mode sans voir si elle colle à son profil (vu le 21/12) ; cout_et_frais (77). Angle différent du short eres (e-résidence et résidence fiscale).",
 src=[("e-resident.gov.ee, « Corporate taxes in Estonia » : impôt sur les sociétés de 22 %, dû sur les bénéfices distribués ; exemple : dividende de 10 000 €, 2 821 € d'impôt (10 000 × 22/78) payés par la société ; avantages en nature et cadeaux taxés ; dividendes à déclarer dans le pays de résidence","https://www.e-resident.gov.ee/taxes-in-estonia/"),
      ("Estonian Tax and Customs Board (emta.ee) : taxation déplacée au moment de la distribution ; taux 22/78 sur le montant net depuis 2025","https://www.emta.ee/en/business-client/taxes-and-payment/income-and-social-taxes/income-tax-and-basic-exemption")],
 photos="Pexels (Dr Periodontist, Mikhail Nilov). Carte : Natural Earth.",
 body="L'impôt sur les sociétés en Estonie :\n• bénéfice gardé dans la société : pas d'impôt au moment où il est réalisé ;\n• bénéfice distribué : 22 % du montant brut, soit 22/78 du dividende versé ;\n• exemple : 10 000 € de dividendes versés, 2 821 € d'impôt à payer par la société ;\n• cadeaux, dons et avantages en nature sont taxés aussi ;\n• les dividendes se déclarent ensuite dans ton pays de résidence, qui peut les taxer.\n\nEt si tu diriges ta société depuis un autre pays, il peut aussi vouloir la taxer. Calcule ce qu'il te reste vraiment.",
 srcline="Sources : e-resident.gov.ee ; Estonian Tax and Customs Board (emta.ee).",tags="#estonie #societe #dividendes #entrepreneur #fynovates"),
}
posts={}
for k,m in M.items():
    hk=m['hook']; pt=f"🔴 {hk}.\n\n{m['body']}\n\n{m['srcline']}\nPhotos : {m['photos']}\n\n{m['tags']}"
    posts[k]=dict(text=pt,tiktok_title=hk,yt_title=m['yt'][:100])
    md=[f"# Short actu « {k} » (24/12/2026)","",f"**Hook à l'écran :** 🔴🇫🇷 | {hk}","","## Voix (une ligne = un plan)",""]
    md+= [f"{i+1}. {l}" for i,l in enumerate(S[k])]
    md+=["","## Trace FynoBrain","",m['trace'],"","## Sources officielles ("+LU+")",""]+[f"- {t} : {u}" for t,u in m['src']]
    md+=["","## Crédits","",f"Photos : {m['photos']} Voix off générée par IA (ElevenLabs).","","## Texte du post","","```",pt,"```",""]
    open(f"{OUT}/{k}_SCRIPT_ET_SOURCES.md","w").write('\n'.join(md))
json.dump(posts,open(f"{OUT}/posts12.json","w"),ensure_ascii=False,indent=1)
print('ok',len(posts))
