/* Prescripteurs et partenaires à contacter sur LinkedIn.
   Liste de travail proposée (stratégie, pas de données validées) : profils, gains réciproques, formats et angle d’approche.
   Les cibles viennent de l’ADN Fynovates (section Clients) et des services de la page LinkedIn Fynovates. */

export type PFam = 'online' | 'expat' | 'finance' | 'droit' | 'outils' | 'medias'
export interface Prescripteur {
  id: string
  fam: PFam
  name: string
  /** 1 = à contacter en premier, 2 = ensuite, 3 = opportuniste */
  prio: 1 | 2 | 3
  /** intitulés et mots-clés à taper dans la recherche LinkedIn */
  search: string[]
  /** pourquoi leurs clients sont nos clients */
  why: string
  them: string[]
  us: string[]
  formats: string[]
  /** angle du premier message */
  hook: string
  care?: string
}

export const P_FAMS: { id: PFam; label: string; desc: string }[] = [
  { id: 'online', label: 'Business en ligne', desc: 'Ceux qui accompagnent nos clients avant qu’ils aient besoin d’une structure.' },
  { id: 'expat', label: 'Expatriation & mobilité', desc: 'Ceux qui accompagnent le départ et l’installation.' },
  { id: 'finance', label: 'Banque, paiement & patrimoine', desc: 'Ceux qui touchent à l’argent qui doit être encaissé, placé ou débloqué.' },
  { id: 'droit', label: 'Chiffre & droit', desc: 'Professionnels complémentaires : ce qu’ils ne traitent pas, nous le traitons, et inversement.' },
  { id: 'outils', label: 'Outils & plateformes', desc: 'Logiciels et plateformes utilisés par nos clients.' },
  { id: 'medias', label: 'Médias, communautés & événements', desc: 'Ceux qui rassemblent notre cible et cherchent du contenu expert.' },
]

export const PRESCRIPTEURS: Prescripteur[] = [
  /* ---------- Business en ligne ---------- */
  {
    id: 'coach-business',
    fam: 'online',
    name: 'Coachs business et mentors d’entrepreneurs en ligne',
    prio: 1,
    search: ['coach business', 'mentor entrepreneurs', 'accompagnement coachs', 'scale coaching', 'business en ligne'],
    why: 'Ils font passer des coachs, formateurs et consultants de 0 à 50–100K de chiffre d’affaires : exactement le « futur expatrié » de l’ADN, au moment où il doit encaisser et se structurer.',
    them: [
      'Une réponse experte aux questions fiscales et bancaires de leurs élèves, qu’ils ne peuvent pas traiter eux-mêmes.',
      'Un bonus à forte valeur pour leur programme (masterclass « structurer son activité et son encaissement »).',
      'Moins de clients bloqués (compte gelé, plafond micro dépassé) qui ralentissent les résultats de leur accompagnement.',
      'Du contenu expert co-signé pour leur audience, sans le produire.',
    ],
    us: [
      'Un flux régulier de leads déjà qualifiés : en croissance, avec un budget, et qui ont confiance dans celui qui les recommande.',
      'L’accès à des cohortes entières (10, 50, 100 élèves) en une seule intervention.',
      'La crédibilité d’une recommandation par une figure suivie par notre cible.',
    ],
    formats: ['Masterclass dans leur programme', 'Live LinkedIn ou webinaire commun', 'Page de prise de rendez-vous dédiée à leurs élèves', 'Renvoi mutuel de clients'],
    hook: 'Tes élèves qui passent les 50K finissent tous avec la même question : comment encaisser et se structurer. Je te propose de leur faire une session gratuite là-dessus.',
  },
  {
    id: 'lanceurs',
    fam: 'online',
    name: 'Agences de lancement et experts tunnels de vente',
    prio: 1,
    search: ['agence de lancement', 'lancement formation en ligne', 'expert tunnel de vente', 'expert systeme.io', 'infopreneur'],
    why: 'Ils lancent des formations et des offres en ligne : leurs clients vont encaisser vite et souvent depuis ou vers l’étranger (TVA des services électroniques, compte qui bloque à l’afflux de paiements).',
    them: [
      'Un lancement qui ne s’arrête pas parce que le compte de paiement de leur client est suspendu.',
      'Un argument commercial : « on te met en relation avec un cabinet qui sécurise ton encaissement ».',
      'Une checklist « avant de lancer » co-brandée à donner à leurs clients.',
    ],
    us: [
      'Des clients au moment exact du déclencheur « il doit encaisser » (ADN).',
      'Des chiffres d’affaires qui montent vite, donc des besoins de structuration et de TVA.',
    ],
    formats: ['Checklist co-brandée « avant de lancer »', 'Appel diagnostic proposé dans leur onboarding', 'Renvoi mutuel de clients'],
    hook: 'Quand un lancement cartonne, le premier problème est souvent le compte qui bloque. On peut sécuriser ça en amont pour tes clients.',
  },
  {
    id: 'ecom',
    fam: 'online',
    name: 'Agences et formateurs e-commerce',
    prio: 1,
    search: ['agence shopify', 'expert e-commerce', 'formation e-commerce', 'amazon FBA', 'dropshipping', 'marque e-commerce'],
    why: 'Leurs clients correspondent au profil « e-commerçant » de l’ADN (500K à 1M, expatrié ou qui l’envisage) et vendent dans plusieurs pays européens : TVA, guichet OSS, structure.',
    them: [
      'Des clients qui restent en activité : les sujets TVA et banque mal gérés tuent des boutiques rentables.',
      'Une expertise TVA européenne à mettre en avant sans l’avoir en interne.',
      'Un partenaire à citer dans leurs formations et audits.',
    ],
    us: [
      'Les clients aux plus gros chiffres d’affaires de nos cibles.',
      'Des dossiers récurrents : obligations TVA, comptabilité, organisation des encaissements.',
    ],
    formats: ['Module TVA dans leur formation', 'Live « vendre en Europe : 3 questions avant de facturer »', 'Renvoi mutuel de clients'],
    hook: 'Tes clients qui vendent dans plusieurs pays d’Europe ont tous un sujet TVA en attente. On peut le traiter avant qu’il ne devienne un redressement.',
  },
  {
    id: 'closing',
    fam: 'online',
    name: 'Agences de closing, setters et closers freelances',
    prio: 2,
    search: ['closer', 'setter', 'agence de closing', 'sales high ticket', 'closing'],
    why: 'Ils travaillent pour des infopreneurs et des coachs, donc au cœur de notre cible, et sont eux-mêmes des indépendants souvent à l’international.',
    them: [
      'Pour eux-mêmes : une structure et une organisation bancaire propres pour encaisser leurs commissions.',
      'Une ressource à recommander aux infopreneurs pour qui ils closent.',
    ],
    us: [
      'Des clients directs (indépendants mobiles) et des introductions auprès de leurs donneurs d’ordre.',
      'Un retour terrain sur les objections de notre cible.',
    ],
    formats: ['Session collective pour leur équipe', 'Renvoi de clients'],
    hook: 'Tu encaisses des commissions de plusieurs clients et parfois depuis l’étranger : tu as fait le point sur ta structure ?',
  },
  {
    id: 'ghost',
    fam: 'online',
    name: 'Ghostwriters, copywriters et agences de personal branding',
    prio: 3,
    search: ['ghostwriter linkedin', 'copywriter', 'personal branding', 'agence contenu linkedin'],
    why: 'Ils écrivent pour des dirigeants et des créateurs qui réussissent, souvent nos cibles, et ont besoin d’experts à citer.',
    them: ['Du contenu expert vérifié à intégrer pour leurs clients.', 'Un expert disponible pour des posts collaboratifs.'],
    us: ['De la visibilité auprès d’audiences de dirigeants.', 'Des introductions auprès de leurs clients.'],
    formats: ['Post collaboratif', 'Interview pour leurs clients'],
    hook: 'Tes clients parlent d’expatriation ou de structuration ? Je peux t’apporter un angle expert vérifié pour leurs posts.',
  },

  /* ---------- Expatriation & mobilité ---------- */
  {
    id: 'relocation',
    fam: 'expat',
    name: 'Consultants en relocation et accompagnement à l’expatriation',
    prio: 1,
    search: ['relocation', 'expatriation', 'consultant expatriation', 'installation à l’étranger', 'mobilité internationale'],
    why: 'Ils gèrent la partie logement, visa et installation de personnes qui partent : nos clients au moment exact du déclencheur « il s’expatrie et a besoin d’une structure ».',
    them: [
      'Une offre complète pour leurs clients (installation + fiscalité + structure) sans recruter un fiscaliste.',
      'Des clients mieux préparés, donc moins de mauvaises surprises après l’installation.',
      'Des clients que nous leur renvoyons quand ils ont choisi un pays.',
    ],
    us: [
      'Le flux le plus direct vers notre client cœur de cible.',
      'Des recommandations réciproques : nos clients ont aussi besoin d’un logement et d’un visa.',
    ],
    formats: ['Renvoi mutuel de clients', 'Webinaire « partir sereinement : fiscalité et installation »', 'Guide co-brandé « avant le départ »'],
    hook: 'Tes clients règlent le logement et le visa avec toi ; la question fiscale et bancaire, ils la règlent souvent trop tard. On peut la traiter ensemble.',
  },
  {
    id: 'immobilier',
    fam: 'expat',
    name: 'Agents immobiliers internationaux et chasseurs immobiliers pour expatriés',
    prio: 2,
    search: ['immobilier expatriés', 'chasseur immobilier', 'real estate expat', 'agent immobilier international'],
    why: 'Ils voient arriver des entrepreneurs qui s’installent ou investissent à l’étranger.',
    them: [
      'Des acheteurs et locataires dont le dossier bancaire et les revenus sont clairs, donc des transactions qui aboutissent.',
      'Un partenaire à proposer aux clients qui demandent « comment je justifie mes revenus ? ».',
    ],
    us: ['Des entrepreneurs déjà décidés à s’installer.', 'Des introductions locales dans les pays d’accueil.'],
    formats: ['Renvoi mutuel de clients', 'Fiche « préparer son dossier » co-brandée'],
    hook: 'Tes clients entrepreneurs ont souvent du mal à justifier leurs revenus auprès des banques et des bailleurs. C’est exactement ce qu’on structure.',
  },
  {
    id: 'visa',
    fam: 'expat',
    name: 'Conseillers et avocats en immigration et visas (pays d’accueil)',
    prio: 2,
    search: ['immigration lawyer', 'visa consultant', 'avocat immigration', 'golden visa', 'digital nomad visa'],
    why: 'Un visa ou un titre de séjour d’entrepreneur suppose souvent une activité et des revenus démontrables : le sujet de la structure arrive en même temps.',
    them: ['Des dossiers de clients plus solides (activité et revenus documentés).', 'Un interlocuteur pour la partie fiscale et structure.'],
    us: ['Des clients qualifiés juste avant leur départ.', 'Un réseau local dans les pays d’accueil.'],
    formats: ['Renvoi mutuel de clients', 'Live commun en anglais ou en français'],
    hook: 'Tes clients doivent prouver une activité et des revenus : on peut leur bâtir une structure cohérente avec leur dossier.',
  },
  {
    id: 'reseaux-expat',
    fam: 'expat',
    name: 'Réseaux d’expatriés francophones et chambres de commerce françaises à l’étranger',
    prio: 2,
    search: ['chambre de commerce française', 'french tech', 'réseau expatriés', 'français de l’étranger', 'business club français'],
    why: 'Ils rassemblent les Français installés dans un pays et organisent des événements pour entrepreneurs.',
    them: ['Un intervenant expert gratuit pour leurs événements et contenus.', 'Une réponse aux questions récurrentes de leurs membres.'],
    us: ['Une audience entière de « déjà expatriés » (profil de l’ADN : remise en ordre, reprise de comptabilité).', 'De la notoriété locale.'],
    formats: ['Conférence ou atelier pour leurs membres', 'Article dans leur newsletter', 'Permanence questions-réponses en ligne'],
    hook: 'Vos membres entrepreneurs ont tous les mêmes questions sur leur structure et leur résidence fiscale. On peut animer une session pour eux.',
  },
  {
    id: 'assurance',
    fam: 'expat',
    name: 'Courtiers en assurance santé et prévoyance internationale',
    prio: 3,
    search: ['assurance expatrié', 'courtier assurance internationale', 'prévoyance expatriés', 'santé internationale'],
    why: 'Toute personne qui part doit régler sa protection sociale : ils voient nos clients au même moment que nous.',
    them: ['Un partenaire à recommander pour la partie structure et fiscalité.', 'Des clients que nous leur renvoyons.'],
    us: ['Des expatriés en préparation de départ.', 'Un réseau réciproque simple, sans concurrence.'],
    formats: ['Renvoi mutuel de clients', 'Checklist « 6 points avant de partir » co-brandée'],
    hook: 'Tes clients partent : la protection sociale, c’est toi ; la structure et la fiscalité, c’est nous. On s’envoie les dossiers ?',
  },
  {
    id: 'coliving',
    fam: 'expat',
    name: 'Coworkings et colivings pour nomades et entrepreneurs',
    prio: 3,
    search: ['coliving', 'coworking', 'digital nomad', 'nomad community manager'],
    why: 'Ils accueillent des entrepreneurs digitaux mobiles, souvent sans structure adaptée.',
    them: ['Des ateliers à proposer à leurs résidents.', 'Un service en plus pour fidéliser leur communauté.'],
    us: ['Une concentration de notre cible au même endroit.', 'Des contenus tournés sur place (vidéos, interviews).'],
    formats: ['Atelier sur place ou en ligne', 'Interview de résidents pour nos contenus'],
    hook: 'Tes résidents travaillent depuis partout, mais leur structure est restée en France ou n’existe pas. On peut organiser un atelier.',
  },

  /* ---------- Banque, paiement & patrimoine ---------- */
  {
    id: 'banques',
    fam: 'finance',
    name: 'Responsables partenariats de néobanques business et solutions de paiement',
    prio: 1,
    search: ['partnerships manager fintech', 'responsable partenariats banque', 'business development néobanque', 'payment partnerships'],
    why: 'La peur dominante de notre cible est l’argent bloqué (ADN) : la banque est au centre de nos dossiers.',
    them: [
      'Des ouvertures de comptes de clients au dossier préparé et cohérent, donc moins de refus et de clôtures.',
      'Un cabinet prescripteur qui leur apporte des clients professionnels.',
    ],
    us: [
      'Des interlocuteurs pour débloquer ou accélérer les dossiers de nos clients.',
      'Un argument fort : « on sait où et comment ouvrir ».',
      'Parfois des leads quand la banque refuse un dossier mal structuré.',
    ],
    formats: ['Partenariat d’apport référencé', 'Contact dédié pour nos dossiers', 'Contenu commun « ce que la banque examine »'],
    hook: 'On prépare des dossiers d’entrepreneurs internationaux propres et documentés. On peut vous en apporter régulièrement.',
    care: 'Toute rémunération ou exclusivité avec un établissement doit être validée juridiquement et rester transparente pour le client.',
  },
  {
    id: 'cgp',
    fam: 'finance',
    name: 'Conseillers en gestion de patrimoine et family officers',
    prio: 1,
    search: ['conseiller en gestion de patrimoine', 'CGP', 'family office', 'gestion de patrimoine expatriés', 'private banker'],
    why: 'Leurs clients entrepreneurs qui partent ont besoin de la partie structure, résidence fiscale et encaissement avant toute stratégie patrimoniale.',
    them: [
      'Des clients dont la situation fiscale et la structure sont clarifiées, donc des placements possibles.',
      'Un partenaire spécialisé international qu’ils n’ont pas en interne.',
      'Des clients que nous leur renvoyons une fois l’activité structurée et rentable.',
    ],
    us: [
      'Des clients à fort potentiel (profil « lanceur de projet avec des fonds »).',
      'Une relation réciproque durable et non concurrente.',
    ],
    formats: ['Renvoi mutuel de clients', 'Webinaire commun « partir : activité et patrimoine »', 'Rendez-vous à trois avec le client'],
    hook: 'Vos clients entrepreneurs qui s’expatrient ont besoin d’une structure claire avant de parler patrimoine. On peut travailler en binôme.',
  },
  {
    id: 'credit',
    fam: 'finance',
    name: 'Courtiers en crédit et en financement professionnel',
    prio: 3,
    search: ['courtier crédit professionnel', 'financement entreprise', 'courtier immobilier expatriés'],
    why: 'Un financement suppose une structure lisible et un historique bancaire : ils voient passer des dossiers qui ne passent pas.',
    them: ['Des dossiers finançables.', 'Un partenaire pour remettre en ordre les dossiers refusés.'],
    us: ['Des clients qui ont un projet concret et urgent.'],
    formats: ['Renvoi mutuel de clients'],
    hook: 'Quand un dossier d’entrepreneur international est refusé pour manque de lisibilité, on peut le remettre en ordre.',
  },

  /* ---------- Chiffre & droit ---------- */
  {
    id: 'ec-france',
    fam: 'droit',
    name: 'Experts-comptables en France',
    prio: 1,
    search: ['expert-comptable', 'cabinet comptable', 'expert-comptable freelances', 'expert-comptable e-commerce'],
    why: 'Ils voient leurs clients atteindre le plafond de la micro ou annoncer un départ à l’étranger, des dossiers hors de leur périmètre habituel.',
    them: [
      'Garder la relation avec un client qui part au lieu de le perdre sans solution.',
      'Ne pas engager leur responsabilité sur un sujet international qu’ils ne maîtrisent pas.',
      'Des clients que nous leur renvoyons pour les obligations françaises (avant le départ ou pour une activité qui reste en France).',
    ],
    us: [
      'Les dossiers internationaux de toute une clientèle.',
      'Un partenaire pour la partie française de nos dossiers.',
      'Une forte crédibilité : un expert-comptable qui recommande, ça rassure.',
    ],
    formats: ['Renvoi mutuel de clients', 'Rendez-vous à trois avec le client', 'Fiche de transmission de dossier'],
    hook: 'Quand un de tes clients part à l’étranger, tu le perds souvent. On peut traiter la partie internationale et te laisser la partie française.',
    care: 'Les professions réglementées encadrent les rémunérations d’apport : ne proposer que du renvoi réciproque sans commission, sauf validation juridique.',
  },
  {
    id: 'avocats',
    fam: 'droit',
    name: 'Avocats fiscalistes et avocats d’affaires',
    prio: 2,
    search: ['avocat fiscaliste', 'avocat droit des sociétés', 'avocat fiscalité internationale', 'avocat d’affaires'],
    why: 'Complémentarité : contentieux, rescrits, montages juridiques complexes chez eux ; structuration opérationnelle, banque et suivi chez nous.',
    them: ['Des dossiers à forte valeur juridique que nous leur renvoyons.', 'Un partenaire pour l’exécution opérationnelle après leur conseil.'],
    us: ['La sécurité d’un avis juridique pour les dossiers sensibles.', 'Des clients déjà conseillés qui ont besoin d’être accompagnés.'],
    formats: ['Renvoi mutuel de clients', 'Live ou article commun sur un sujet technique', 'Relecture croisée de contenus'],
    hook: 'On renvoie régulièrement des dossiers qui demandent un avocat. On cherche un partenaire de confiance pour ces cas.',
    care: 'Pas de commission d’apport avec un avocat (règles déontologiques) : renvoi réciproque uniquement.',
  },
  {
    id: 'notaires',
    fam: 'droit',
    name: 'Notaires',
    prio: 3,
    search: ['notaire', 'notaire international', 'notaire patrimoine'],
    why: 'Départs à l’étranger avec vente d’un bien, donation ou réorganisation familiale : ils voient le départ avant tout le monde.',
    them: ['Un partenaire à recommander pour la partie activité et structure.'],
    us: ['Des clients en préparation de départ.', 'Une caution institutionnelle.'],
    formats: ['Renvoi mutuel de clients'],
    hook: 'Vos clients qui vendent avant de partir à l’étranger ont souvent une activité à réorganiser. On peut prendre ce relais.',
  },
  {
    id: 'cabinets-etrangers',
    fam: 'droit',
    name: 'Cabinets comptables et fiscaux dans les pays d’accueil',
    prio: 2,
    search: ['accountant', 'tax advisor', 'corporate services', 'company formation', 'comptable francophone'],
    why: 'Ils tiennent la comptabilité locale de sociétés de francophones, mais n’ont souvent pas d’interlocuteur côté France.',
    them: ['Des clients francophones que nous leur apportons pour la partie locale.', 'Un interlocuteur qui parle la langue et connaît le côté français.'],
    us: ['Des partenaires locaux fiables pour exécuter.', 'Des clients francophones qu’ils nous renvoient pour la partie française et la coordination.'],
    formats: ['Accord de partenariat', 'Renvoi mutuel de clients'],
    hook: 'Vous avez des clients francophones ; nous avons des clients qui s’installent chez vous. On travaille ensemble ?',
  },

  /* ---------- Outils & plateformes ---------- */
  {
    id: 'creation-societe',
    fam: 'outils',
    name: 'Plateformes de création d’entreprise, de domiciliation et legaltech',
    prio: 2,
    search: ['legaltech', 'création d’entreprise en ligne', 'domiciliation', 'partnerships legaltech'],
    why: 'Elles créent des structures en masse, mais ne conseillent pas sur l’international.',
    them: ['Un partenaire expert pour les clients hors de leur périmètre.', 'Un contenu expert pour leur blog et leur audience.'],
    us: ['Du volume de leads au moment de la création.', 'De la visibilité sur leurs supports.'],
    formats: ['Partenariat de renvoi', 'Article invité', 'Webinaire pour leurs utilisateurs'],
    hook: 'Vos utilisateurs qui vivent ou partent à l’étranger sortent de votre périmètre : on peut les prendre en charge.',
  },
  {
    id: 'saas',
    fam: 'outils',
    name: 'Logiciels de facturation, comptabilité et TVA pour indépendants et e-commerçants',
    prio: 2,
    search: ['partnerships SaaS facturation', 'logiciel comptable freelances', 'VAT compliance software', 'customer success e-commerce'],
    why: 'Leurs utilisateurs sont nos clients : indépendants, coachs, e-commerçants.',
    them: ['Des contenus experts pour éduquer leurs utilisateurs.', 'Un partenaire de référence pour les cas complexes.'],
    us: ['Visibilité dans leurs annuaires de partenaires et newsletters.', 'Des leads qualifiés par l’usage de l’outil.'],
    formats: ['Fiche dans leur annuaire de partenaires', 'Webinaire commun', 'Article invité'],
    hook: 'Vos utilisateurs qui vendent à l’international posent des questions que votre support ne peut pas traiter. On peut devenir votre partenaire expert.',
  },
  {
    id: 'portage',
    fam: 'outils',
    name: 'Sociétés de portage salarial et plateformes freelances',
    prio: 3,
    search: ['portage salarial', 'plateforme freelance', 'freelance international'],
    why: 'Un freelance qui dépasse ses plafonds ou part à l’étranger quitte souvent le portage et doit se structurer.',
    them: ['Une solution à proposer aux freelances qui sortent de leur cadre.', 'Du contenu expert pour leur communauté.'],
    us: ['Des indépendants au moment du changement de statut.'],
    formats: ['Webinaire pour leur communauté', 'Article invité'],
    hook: 'Vos freelances qui partent à l’étranger sortent souvent du portage : on peut les accompagner pour la suite.',
  },

  /* ---------- Médias, communautés & événements ---------- */
  {
    id: 'createurs',
    fam: 'medias',
    name: 'Créateurs de contenu entrepreneuriat, nomadisme et expatriation (YouTube, podcast, LinkedIn)',
    prio: 1,
    search: ['podcast entrepreneuriat', 'youtubeur business', 'digital nomad', 'expatriation entrepreneur', 'créateur de contenu business'],
    why: 'Leur audience est notre cible, déjà convaincue par l’idée de partir et d’entreprendre.',
    them: [
      'Un invité expert qui répond aux questions que leur audience leur pose sans arrêt.',
      'Un épisode à forte valeur, à moindre effort de préparation.',
      'Une invitation en retour sur nos chaînes (YouTube, Instagram, LinkedIn).',
    ],
    us: [
      'De l’audience qualifiée et de la notoriété pour Tiziana.',
      'Du contenu réutilisable (extraits courts, citations).',
      'Des leads directs avec un lien de prise de rendez-vous dédié.',
    ],
    formats: ['Interview ou podcast croisé', 'Vidéo collaborative', 'Live LinkedIn commun', 'Post collaboratif'],
    hook: 'Ton audience te demande souvent comment partir et se structurer. Je peux venir répondre en détail, et t’inviter en retour.',
  },
  {
    id: 'communautes',
    fam: 'medias',
    name: 'Fondateurs de communautés et masterminds d’entrepreneurs digitaux',
    prio: 1,
    search: ['communauté entrepreneurs', 'mastermind', 'club entrepreneurs', 'communauté skool', 'cercle de dirigeants'],
    why: 'Ils réunissent des entrepreneurs en ligne qui avancent et paient pour progresser.',
    them: ['Une intervention experte à offrir à leurs membres.', 'Une réponse aux questions récurrentes de la communauté.'],
    us: ['L’accès à un groupe entier de notre cible.', 'Une posture de référence dans la communauté.'],
    formats: ['Masterclass membres', 'Session questions-réponses mensuelle', 'Offre de diagnostic pour les membres'],
    hook: 'Je peux animer une session sur la structuration et l’encaissement à l’international pour tes membres.',
  },
  {
    id: 'evenements',
    fam: 'medias',
    name: 'Organisateurs d’événements et de salons (e-commerce, entrepreneuriat, expatriation)',
    prio: 2,
    search: ['organisateur événements entrepreneurs', 'salon e-commerce', 'salon expatriation', 'event manager business'],
    why: 'Ils rassemblent notre cible en un seul lieu et cherchent des intervenants experts.',
    them: ['Une conférence experte pour leur programme.', 'Un intervenant qui fait venir sa propre audience.'],
    us: ['De la notoriété et du contenu tourné sur scène.', 'Des rencontres directes avec des prospects.'],
    formats: ['Conférence', 'Table ronde', 'Atelier'],
    hook: 'Vos participants posent tous la même question : où et comment se structurer. Je peux en faire une conférence.',
  },
  {
    id: 'newsletters',
    fam: 'medias',
    name: 'Newsletters, médias et journalistes business et expatriation',
    prio: 3,
    search: ['newsletter entrepreneurs', 'journaliste économie', 'rédacteur en chef expatriation', 'média business'],
    why: 'Ils cherchent des experts fiables à citer.',
    them: ['Un expert disponible et pédagogue pour leurs sujets.'],
    us: ['De la crédibilité et du référencement.', 'Des citations à réutiliser dans nos contenus.'],
    formats: ['Interview', 'Tribune', 'Citation d’expert'],
    hook: 'Si vous traitez de l’expatriation des entrepreneurs, je peux vous apporter un regard d’expert terrain.',
  },
]

/* ce que l’on peut proposer à tous */
export const P_LEVIERS: { t: string; d: string }[] = [
  { t: 'Contenu expert co-signé', d: 'Live LinkedIn, post collaboratif, carrousel ou guide avec les deux logos.' },
  { t: 'Masterclass pour leur audience', d: 'Une session sur un problème concret (encaisser, se structurer, partir), sans pitch.' },
  { t: 'Invitation sur nos chaînes', d: 'Interview vidéo ou mise en avant sur YouTube, Instagram et LinkedIn Fynovates.' },
  { t: 'Renvoi réciproque de clients', d: 'On leur envoie ce qui sort de notre périmètre, ils nous envoient l’international.' },
  { t: 'Prise de rendez-vous dédiée', d: 'Un lien ou un code pour reconnaître leurs contacts et les traiter avec soin.' },
  { t: 'Rémunération d’apport', d: 'Seulement après validation juridique, jamais avec un avocat, et transparente pour le client.' },
]

/* méthode d’approche sur LinkedIn */
export const P_METHODE: string[] = [
  'Suivre le profil et lire ses derniers posts pour comprendre son audience.',
  'Commenter deux ou trois posts avec un vrai apport, sans parler de Fynovates.',
  'Envoyer l’invitation sans argumentaire commercial.',
  'Une fois connecté : un message court avec l’angle de la fiche et un bénéfice pour sa clientèle.',
  'Proposer un format précis (une masterclass, un live, un appel de 15 minutes), jamais un « partenariat » flou.',
  'Après l’échange : noter ce qui est convenu et faire un premier geste (un contenu, un renvoi de client).',
]

/* à vérifier avant tout partenariat */
export const P_GARDEFOUS: string[] = [
  'Leurs clients ne correspondent pas aux profils que nous refusons (ADN, section Clients).',
  'Pas d’activité contraire à « ce que nous ne ferons jamais, quel que soit le prix ».',
  'Toute collaboration publique (post, live, logo) passe par la validation de Tiziana.',
  'Aucune promesse de résultat, de délai ou de chiffre sans validation.',
  'Les rémunérations d’apport avec les professions réglementées sont à valider juridiquement avant toute proposition.',
]
