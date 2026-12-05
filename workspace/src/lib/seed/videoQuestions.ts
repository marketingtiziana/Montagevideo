/* Sujets de grandes vidéos académiques, formulés en questions, tirés des problématiques prospects (problems.ts).
   Ce sont des propositions de sujets : aucune réponse n’est rédigée ici. Toute réponse fiscale ou juridique
   reste soumise à validation expert ; les sujets « cabinet » (pilier E) ne s’alimentent qu’avec des informations réelles. */

export type QAngle = 'Fondamentaux' | 'Cas pratique' | 'Erreurs fréquentes' | 'Méthode' | 'Comparatif'
export interface VideoQuestion {
  id: string
  problem: string
  q: string
  angle: QAngle
}

const F: QAngle = 'Fondamentaux', CP: QAngle = 'Cas pratique', ER: QAngle = 'Erreurs fréquentes', M: QAngle = 'Méthode', CO: QAngle = 'Comparatif'

const raw: Record<string, [QAngle, string][]> = {
  'PB-A01': [
    [F, 'Ma société est immatriculée hors de France : suis-je encore concerné par la TVA française ?'],
    [F, 'Qu’est-ce qui détermine vraiment le pays de TVA d’une vente : la société, le client ou l’opération ?'],
    [CP, 'Je vends à des clients français depuis une société étrangère : comment analyser chaque opération ?'],
    [ER, 'Pourquoi « ma société est à l’étranger, donc pas de TVA française » est-il un raisonnement dangereux ?'],
    [M, 'Quelles obligations déclaratives peuvent naître en France pour une société étrangère ?'],
  ],
  'PB-A02': [
    [F, 'À quoi correspond le seuil européen de 10 000 € des ventes à distance ?'],
    [F, 'Que se passe-t-il, concrètement, quand je dépasse ce seuil en cours d’année ?'],
    [M, 'Qu’est-ce que le guichet unique OSS et comment fonctionne-t-il ?'],
    [CP, 'Comment suivre le total de mes ventes européennes pour ne pas être pris de court ?'],
    [ER, 'Quelles erreurs voit-on le plus souvent chez les e-commerçants qui vendent dans plusieurs pays ?'],
  ],
  'PB-A03': [
    [F, 'Coaching en direct et formation préenregistrée : pourquoi la TVA n’est-elle pas forcément la même ?'],
    [F, 'Qu’est-ce qu’un « service électronique » au sens de la TVA ?'],
    [CP, 'Je vends un programme qui mélange vidéos et séances en direct : comment le qualifier ?'],
    [M, 'Comment vérifier la qualification de chacune de mes offres avant de facturer ?'],
    [ER, 'Quelles conséquences si j’applique la même règle de TVA à toutes mes offres ?'],
  ],
  'PB-A04': [
    [F, 'Facturation électronique : qu’est-ce qui change exactement en 2026 et en 2027 ?'],
    [F, 'Qui est concerné par la réception, et qui par l’émission des factures électroniques ?'],
    [M, 'Qu’est-ce qu’une plateforme agréée et comment la choisir ?'],
    [M, 'Comment préparer ma facturation dès maintenant, étape par étape ?'],
    [CP, 'Je suis en micro-entreprise : suis-je concerné, et quand ?'],
  ],
  'PB-A05': [
    [F, 'Je vends des services en ligne à des particuliers français depuis l’étranger : quelle TVA s’applique ?'],
    [F, 'Pourquoi la TVA suit-elle, en principe, le pays du client pour les services électroniques ?'],
    [CP, 'Une société étrangère peut-elle devoir de la TVA française ? Dans quels cas ?'],
    [M, 'Comment s’organiser pour déclarer cette TVA sans multiplier les démarches ?'],
    [ER, 'Que risque-t-on à ignorer la TVA du pays de ses clients ?'],
  ],
  'PB-A06': [
    [M, 'Facturer depuis l’étranger : quelles sont les étapes, dans l’ordre ?'],
    [F, 'Quelles mentions une facture émise depuis l’étranger doit-elle comporter ?'],
    [CP, 'J’émets mes premières factures depuis mon nouveau pays : par quoi commencer ?'],
    [ER, 'Quelles erreurs de facturation reviennent le plus chez les entrepreneurs installés à l’étranger ?'],
  ],
  'PB-A07': [
    [F, 'Je quitte la micro-entreprise : qu’est-ce qui change pour ma TVA ?'],
    [F, 'Pourquoi la franchise de TVA « masquait »-elle des obligations ?'],
    [M, 'Collecter, déclarer, reverser : comment fonctionne la TVA d’un e-commerçant en société ?'],
    [CP, 'E-commerce B2C : comment anticiper le passage de la franchise à la collecte de TVA ?'],
    [ER, 'Quelles mauvaises surprises voit-on chez les e-commerçants qui changent de statut ?'],
  ],
  'PB-A08': [
    [F, 'Quelles sont les obligations fiscales et déclaratives qu’un freelance doit connaître ?'],
    [ER, 'Quelles obligations les freelances oublient-ils le plus souvent ?'],
    [M, 'Comment tenir un calendrier de ses obligations sans y passer ses journées ?'],
    [CP, 'J’ai oublié une déclaration : que faire, et dans quel ordre ?'],
  ],
  'PB-A09': [
    [F, 'Pourquoi le taux d’imposition ne devrait-il jamais être le premier critère pour choisir un pays ?'],
    [M, 'Quelles sont les 7 questions à se poser avant de créer une société à l’étranger ?'],
    [F, 'Qu’est-ce que la « direction effective » d’une société et pourquoi compte-t-elle ?'],
    [CP, 'Mes clients sont en Europe et moi ailleurs : où doit être ma société ?'],
    [ER, 'Quels montages voit-on échouer parce que le pays a été choisi trop tôt ?'],
  ],
  'PB-A10': [
    [F, 'LLC américaine : qu’est-ce que c’est, et pour qui est-ce pensé ?'],
    [F, 'Quel est le vrai coût d’une LLC, au-delà des frais de création ?'],
    [M, 'Quelles obligations annuelles accompagnent une LLC ?'],
    [ER, 'Pourquoi une LLC n’est-elle pas automatiquement une solution simple et peu coûteuse ?'],
    [CO, 'LLC ou société dans mon pays de résidence : comment comparer honnêtement ?'],
  ],
  'PB-A11': [
    [CO, 'SASU ou micro-entreprise : comment choisir selon son activité réelle ?'],
    [F, 'Qu’est-ce qui change vraiment entre une micro-entreprise et une société ?'],
    [M, 'Quels critères regarder : revenus, charges, projets, protection ?'],
    [CP, 'À partir de quand une société devient-elle plus adaptée qu’une micro-entreprise ?'],
    [ER, 'Pourquoi n’existe-t-il pas de « bon statut » universel ?'],
  ],
  'PB-A12': [
    [F, 'Pourquoi faut-il penser sa structure avant d’émettre ses premières factures ?'],
    [ER, 'Qu’est-ce qui coince quand on facture avant d’avoir structuré ?'],
    [M, 'Quelles questions se poser avant la toute première facture ?'],
    [CP, 'J’ai déjà commencé à facturer sans structure adaptée : comment rattraper proprement ?'],
  ],
  'PB-A13': [
    [F, 'Que se passe-t-il quand on dépasse le plafond de la micro-entreprise ?'],
    [CP, 'Je refuse des clients pour rester sous le plafond : est-ce le signe qu’il faut changer ?'],
    [M, 'Comment savoir si sa structure est devenue un frein à son activité ?'],
    [CO, 'Rester micro ou passer en société : quels éléments comparer ?'],
  ],
  'PB-A14': [
    [F, 'Statuts et pacte d’associés : à quoi sert chaque document ?'],
    [F, 'Que doit-on absolument prévoir dans un pacte d’associés ?'],
    [ER, 'Quels conflits entre associés naissent de statuts mal préparés ?'],
    [M, 'Comment préparer ces documents avant de signer ?'],
  ],
  'PB-B01': [
    [CO, 'Compte de paiement ou compte bancaire : quelle différence, concrètement ?'],
    [F, 'Pourquoi un processeur de paiement ne remplace-t-il pas un compte bancaire professionnel ?'],
    [ER, 'Que se passe-t-il quand un processeur de paiement bloque les fonds ?'],
    [M, 'Dans quel pays ouvrir le compte bancaire de sa société, et pourquoi la cohérence compte ?'],
    [CP, 'J’encaisse tout via un processeur : comment structurer mes flux ?'],
  ],
  'PB-B02': [
    [F, 'Que vérifie une banque avant d’ouvrir un compte professionnel ?'],
    [M, 'Quels documents préparer pour une ouverture de compte sans mauvaise surprise ?'],
    [ER, 'Pourquoi certaines ouvertures de compte sont-elles refusées ou retardées ?'],
    [CP, 'Ma société est récente et à l’étranger : comment présenter mon dossier à la banque ?'],
  ],
  'PB-B03': [
    [M, 'Ouvrir un compte professionnel à l’étranger : quelles étapes, dans quel ordre ?'],
    [F, 'Quels points d’attention avant de choisir un établissement à l’étranger ?'],
    [CP, 'Je viens de m’installer : faut-il ouvrir mon compte pro avant ou après mon installation ?'],
    [ER, 'Quelles erreurs rendent un compte professionnel étranger fragile ?'],
  ],
  'PB-B04': [
    [F, 'Pourquoi ma banque bloque-t-elle mes virements ?'],
    [F, 'Qu’attend une banque quand elle demande des justificatifs ?'],
    [ER, 'Blocage de virement : est-ce vraiment ma structure qui est en cause ?'],
    [M, 'Comment éviter les blocages : traçabilité, cohérence, justificatifs prêts à l’avance ?'],
    [CP, 'Mon virement est bloqué : que faire, et quoi envoyer ?'],
  ],
  'PB-B05': [
    [F, 'Que regarde une banque avant d’accorder un prêt à un entrepreneur ?'],
    [CO, 'Dossier solide ou dossier fragile : qu’est-ce qui fait la différence ?'],
    [M, 'Bilans, rémunération, compte pro, résidence : comment préparer un dossier de financement ?'],
    [ER, 'Pourquoi des entrepreneurs rentables se voient-ils refuser un prêt ?'],
  ],
  'PB-B06': [
    [F, 'Qu’est-ce que la capacité d’emprunt d’un entrepreneur international ?'],
    [CP, 'Mon entreprise gagne de l’argent, mais je n’arrive pas à emprunter à titre personnel : pourquoi ?'],
    [M, 'Quels revenus sont « justifiables » aux yeux d’une banque ?'],
    [F, 'En quoi la résidence et la traçabilité des revenus pèsent-elles sur un dossier ?'],
    [M, 'Comment construire sa capacité d’emprunt plusieurs années à l’avance ?'],
  ],
  'PB-B07': [
    [F, 'Du paiement du client à l’argent sur mon compte : par où passe un encaissement ?'],
    [F, 'Pourquoi le montant reçu diffère-t-il du montant payé par le client ?'],
    [M, 'Frais, délais, réserves, contestations : comment lire ses relevés de paiement ?'],
    [CP, 'Comment rapprocher mes encaissements de ma comptabilité ?'],
  ],
  'PB-B08': [
    [M, 'Je quitte la France : quels comptes garder, quels comptes fermer ?'],
    [ER, 'Quels blocages bancaires voit-on après un départ mal préparé ?'],
    [F, 'Pourquoi la cohérence entre comptes et nouvelle situation compte-t-elle ?'],
    [CP, 'Comment organiser ses comptes pour garder une traçabilité claire de ses flux ?'],
  ],
  'PB-C01': [
    [F, 'L’argent de ma société est-il mon argent personnel ?'],
    [F, 'Par quelles voies un dirigeant peut-il légitimement recevoir l’argent de sa société ?'],
    [ER, 'Que risque un dirigeant qui se sert dans la trésorerie de sa société ?'],
    [CP, 'Je suis seul associé : pourquoi les règles s’appliquent-elles quand même ?'],
  ],
  'PB-C02': [
    [M, 'Comment séparer proprement la trésorerie de la société et celle du dirigeant ?'],
    [CO, 'Salaire, dividendes, remboursement de frais : quelles règles pour chacun ?'],
    [ER, 'Quelles erreurs de trésorerie voit-on chez les dirigeants de petites sociétés ?'],
    [M, 'Comment documenter chaque sortie d’argent de la société ?'],
  ],
  'PB-C03': [
    [F, 'Chiffre d’affaires, résultat, trésorerie : quelles différences ?'],
    [CP, 'Pourquoi je facture beaucoup mais n’ai presque rien sur mon compte ?'],
    [M, 'Comment lire la cascade du chiffre d’affaires jusqu’à la trésorerie ?'],
    [ER, 'Quelles décisions sont faussées quand on confond ces trois notions ?'],
  ],
  'PB-C04': [
    [F, 'Acheter en France en vivant à l’étranger : quels justificatifs la banque et le notaire demandent-ils ?'],
    [F, 'Qu’est-ce que la justification de l’origine des fonds, et pourquoi est-elle exigée ?'],
    [M, 'Comment préparer un achat immobilier dans ses comptes, bien avant la signature ?'],
    [CP, 'J’ai l’apport mais mon dossier est bloqué : que s’est-il passé ?'],
  ],
  'PB-C05': [
    [CO, 'Rémunération ou dividendes : comment sortir l’argent de sa société ?'],
    [F, 'Bénéfice, rémunération, dividendes : quelles différences et quel calendrier ?'],
    [M, 'Comment se rémunérer sans risque selon la forme de sa société et son pays ?'],
    [ER, 'Quelles erreurs de rémunération voit-on le plus souvent chez les dirigeants ?'],
  ],
  'PB-C06': [
    [M, 'Organiser, se rémunérer, investir : dans quel ordre construire son patrimoine ?'],
    [F, 'Pourquoi distinguer patrimoine professionnel et patrimoine personnel ?'],
    [ER, 'Quels risques quand on investit à titre personnel avec l’argent de sa société ?'],
    [CP, 'Mon activité fonctionne : par où commencer pour construire un patrimoine ?'],
  ],
  'PB-C07': [
    [F, 'Qu’est-ce qu’une holding, et à quoi sert-elle vraiment ?'],
    [M, 'Quand une holding devient-elle pertinente ? Quels critères examiner ?'],
    [ER, 'Pourquoi « il faut une holding » n’est-il pas un conseil valable pour tout le monde ?'],
    [CO, 'Holding ou détention directe : comment comparer selon sa situation ?'],
  ],
  'PB-C08': [
    [F, 'Pourquoi une entreprise rentable n’enrichit-elle pas forcément son dirigeant ?'],
    [CO, 'Rentabilité de l’entreprise et enrichissement personnel : deux sujets distincts ?'],
    [M, 'Comment un dirigeant transforme-t-il les résultats de sa société en patrimoine ?'],
    [CP, 'Ma société gagne de l’argent mais je n’en vois pas la couleur : que regarder ?'],
  ],
  'PB-D01': [
    [F, 'Qu’est-ce que la résidence fiscale, et comment se détermine-t-elle ?'],
    [F, 'Foyer, activité, intérêts économiques : quels sont les critères de résidence fiscale ?'],
    [F, 'Pourquoi un seul critère suffit-il à rester résident fiscal français ?'],
    [M, 'Que prévoit une convention fiscale quand deux pays vous considèrent comme résident ?'],
    [CP, 'J’ai quitté la France : comment savoir si j’y suis encore résident fiscal ?'],
  ],
  'PB-D02': [
    [F, 'Je pars à l’étranger : est-ce que je ne paie plus d’impôts en France ?'],
    [ER, 'Pourquoi partir physiquement ne suffit-il pas à changer de résidence fiscale ?'],
    [CP, 'Freelance en France, je veux m’installer à Dubaï : que dois-je vérifier ?'],
    [M, 'Quels liens avec la France faut-il regarder avant de partir ?'],
  ],
  'PB-D03': [
    [ER, 'Quelle est l’erreur la plus fréquente dans l’organisation d’un départ à l’étranger ?'],
    [M, 'Dans quel ordre organiser son départ pour éviter les mauvaises surprises ?'],
    [CP, 'J’ai déjà commencé mes démarches : comment remettre les étapes dans le bon ordre ?'],
  ],
  'PB-D04': [
    [M, 'Avant de partir : quelles vérifications faire, et pourquoi ?'],
    [F, 'Pourquoi faire un check-up complet de sa situation avant le départ ?'],
    [CP, 'Je pars dans trois mois : par quoi commencer ?'],
  ],
  'PB-D05': [
    [CO, 'Portugal, Espagne ou Dubaï : comment comparer au-delà du taux d’imposition ?'],
    [M, 'Quelle grille utiliser pour comparer des pays d’installation ?'],
    [ER, 'Pourquoi comparer les pays sur un seul critère mène-t-il à de mauvais choix ?'],
    [CP, 'Ma situation personnelle, mon activité, mes clients : comment les intégrer à la comparaison ?'],
  ],
  'PB-D06': [
    [M, 'Sortir de France proprement : quelles démarches clôturer ?'],
    [M, 'Quel calendrier suivre pour fermer une page sans rien laisser derrière ?'],
    [ER, 'Quelles démarches oubliées ressurgissent des années après un départ ?'],
    [F, 'Pourquoi la cohérence des justificatifs est-elle si importante après un départ ?'],
  ],
  'PB-D07': [
    [F, 'Peut-on vraiment éviter tout risque de contrôle fiscal ?'],
    [F, 'Qu’est-ce qu’une requalification, et dans quels cas peut-elle arriver ?'],
    [M, 'Qu’est-ce qu’un dossier « défendable » en cas de contrôle ?'],
    [CP, 'Et si mes comptes étaient bloqués ? Et si le fisc retraçait mes flux ?'],
    [M, 'Comment documenter sa situation pour être serein face à l’administration ?'],
  ],
  'PB-D08': [
    [F, 'Je voyage depuis des années : suis-je encore résident fiscal français ?'],
    [F, 'Pourquoi faut-il prouver qu’on est arrivé ailleurs, et pas seulement qu’on est parti ?'],
    [M, 'Comment officialiser une installation à l’étranger ?'],
    [ER, 'Quels risques pour les « nomades » qui n’ont jamais régularisé leur situation ?'],
  ],
  'PB-D09': [
    [F, 'Partir en cours d’année : quelles obligations restent en France ?'],
    [M, 'Comment fonctionne le calendrier déclaratif l’année d’un départ ?'],
    [CP, 'Je pars en juillet : que devrai-je déclarer l’année suivante ?'],
    [ER, 'Quelles erreurs voit-on dans la déclaration de l’année du départ ?'],
  ],
  'PB-D10': [
    [F, 'La règle des 183 jours : que dit-elle vraiment ?'],
    [ER, 'Pourquoi passer moins de 183 jours en France ne suffit-il pas ?'],
    [F, 'Comment l’administration apprécie-t-elle la résidence de façon globale ?'],
    [CP, 'Je partage mon année entre deux pays : comment analyser ma situation ?'],
  ],
  'PB-E01': [
    [M, 'Comment un cabinet analyse-t-il un dossier d’entrepreneur international, étape par étape ?'],
    [CP, 'Cas anonymisé : un e-commerçant au Portugal avec des clients dans toute l’Europe, que vérifier ?'],
    [F, 'Pourquoi comprendre l’activité réelle avant de recommander une structure ?'],
  ],
  'PB-E02': [
    [M, 'Comment se prépare un premier rendez-vous avec un cabinet de conseil fiscal ?'],
    [M, 'Quels documents envoyer avant un rendez-vous, et pourquoi ?'],
  ],
  'PB-E03': [
    [M, 'Pourquoi faire relire une recommandation par un second expert ?'],
    [F, 'Qu’est-ce qui garantit qu’un conseil n’est pas l’avis d’une seule personne ?'],
  ],
  'PB-E04': [
    [F, 'Fiscalité, TVA, comptabilité, banque, résidence : sur quels sujets un cabinet comme Fynovates intervient-il ?'],
    [M, 'Comment choisir un cabinet de conseil quand on est entrepreneur international ?'],
  ],
  'PB-E05': [
    [F, 'Pourquoi comprendre ses propres décisions fiscales plutôt que de tout déléguer ?'],
    [M, 'Quelles questions poser à son comptable pour garder du recul sur ce qui est fait ?'],
    [ER, 'Que se passe-t-il quand on délègue sans jamais comprendre ?'],
  ],
  'PB-E06': [
    [F, 'Réseaux sociaux, vidéos, IA : pourquoi les informations fiscales se contredisent-elles ?'],
    [M, 'Comment distinguer une règle générale d’une solution adaptée à sa situation ?'],
    [ER, 'Quelles idées reçues fiscales circulent le plus sur les réseaux ?'],
    [M, 'Comment vérifier une information fiscale trouvée en ligne ?'],
  ],
  'PB-E07': [
    [M, 'Que se passe-t-il lors d’un premier rendez-vous pour faire le point ?'],
    [F, 'Quand est-ce le bon moment pour consulter un cabinet ?'],
  ],
  'PB-F02': [
    [F, 'Pourquoi la recommandation reste-t-elle le premier canal de confiance dans le conseil ?'],
    [CP, 'Les vraies questions de rendez-vous : lesquelles reviennent le plus ?'],
  ],
  'PB-F03': [
    [F, 'Qui traite un dossier de fiscalité internationale, et avec quelles expertises ?'],
  ],
}

export const videoQuestions: VideoQuestion[] = Object.entries(raw).flatMap(([problem, list]) =>
  list.map(([angle, q], i) => ({ id: `${problem}-Q${i + 1}`, problem, q, angle })),
)

/* Plan type proposé pour une grande vidéo académique (format long YouTube) */
export const academicPlan = [
  ['La question', 'Poser la question telle que les entrepreneurs la formulent, et pourquoi elle se pose.'],
  ['Ce que dit la règle', 'Le cadre général, sourcé (textes officiels, administration), sans raccourci.'],
  ['Les situations concrètes', 'Deux ou trois cas anonymisés qui montrent que la réponse dépend de la situation.'],
  ['Les erreurs fréquentes', 'Les idées reçues et les raisonnements qui posent problème.'],
  ['La méthode', 'Les questions à se poser et les documents à réunir, dans l’ordre.'],
  ['Ce que cela change pour le reste', 'Les conséquences sur la structure, la banque, la résidence ou le patrimoine.'],
] as const
