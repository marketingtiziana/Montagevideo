import type { BrandBookDoc } from './brandBookTypes'

/* Transcription de « ADN Fynovates V1 » (PDF, 27 novembre 2026, @Team Fynovates). Texte repris tel quel. */

export const adnFynovates: BrandBookDoc = {
  eyebrow: 'ADN Fynovates V1 · 27 novembre 2026 · @Team Fynovates',
  title: 'ADN Fynovates',
  intro:
    "Fynovates donne aux entrepreneurs du digital qui s'expatrient une structure qui encaisse, une comptabilité en ordre et une équipe humaine qui répond. Cette V1 est écrite à partir des réponses de Tiziana (23 novembre) et de Greg (24 novembre). Tout ce qui n'est pas tranché est marqué « à trancher » et regroupé en fin de document.",
  source: 'ADN_Fynovates_V1_3.pdf (9 pages)',
  sections: [
    {
      id: 'qui',
      n: '1',
      title: 'Qui nous sommes',
      blocks: [
        { t: 'lead', x: 'Fynovates est un cabinet de conseil en structuration fiscale internationale et expatriation pour entrepreneurs francophones du digital. Tiziana et Greg valident tous les deux cette définition.' },
        {
          t: 'table',
          head: ['Fait', 'Statut'],
          rows: [
            ["8 ans d'activité", 'Validé par les deux'],
            ['50 avis Trustpilot, tous 5 étoiles (septembre 2026)', 'Validé par les deux'],
            ['Croissance par le bouche-à-oreille et Trustpilot', 'Validé par les deux'],
            ["C'est Fynovates qui choisit ses clients", 'Validé par les deux'],
            ['Plus de 800 entrepreneurs structurés', "Chiffre non contesté. Tiziana hésite à l'afficher : à trancher"],
            ["Taille de l'équipe", '12 selon Tiziana : encodrices, comptables, secrétaires, deux associés, tax advisors. Décompte exact à confirmer'],
            ['Pôle France', "Existe, mais n'est pas mis en avant (Tiziana)"],
            ["Cibles et cœur d'offre", 'Validés par Tiziana, cochés « à corriger » par Greg sans précision : à trancher'],
          ],
        },
        { t: 'p', x: "Nous nous présentons comme l'un des premiers et des plus anciens acteurs du marché, avec un accompagnement à 360 degrés." },
      ],
    },
    {
      id: 'raison',
      n: '2',
      title: "Raison d'être et promesse",
      blocks: [
        { t: 'lead', x: 'Nous existons parce que les entrepreneurs du digital ne comprennent pas la fiscalité, ne sont pas accompagnés, et ne trouvent ni conseil global ni vraie solution bancaire.' },
        { t: 'quote', label: 'Notre mission, dans les mots de Tiziana', x: '« On leur donne de la sérénité pour se concentrer sur leurs affaires. C\'est un partenariat. »' },
        {
          t: 'cards',
          cols: 2,
          items: [
            { title: 'Ce que nous garantissons', list: ['La création de la société.', 'Le suivi administratif et comptable.', 'Un accompagnement : on tient la main du client et on trouve des solutions.'] },
            {
              title: 'Ce que nous refusons de promettre',
              list: [
                "Gagner de l'argent à la place du client.",
                "L'ouverture d'un compte dans une banque donnée : nous déposons la demande, la décision appartient à la banque.",
                'Une solution bancaire pour un client déjà refusé par les banques et les plateformes de paiement.',
              ],
            },
          ],
        },
        { t: 'p', x: "Ce qui manquerait si nous disparaissions : l'accompagnement, la réactivité, les solutions." },
        { t: 'p', x: 'Où nous allons en 3 ans : plus de partenaires, une notoriété plus forte, un cabinet reconnu dans son secteur.' },
        { t: 'note', x: "Aucun objectif chiffré n'a été donné : à trancher." },
      ],
    },
    {
      id: 'positionnement',
      n: '3',
      title: 'Positionnement et différence',
      blocks: [
        { t: 'lead', x: 'Un client doit nous décrire en trois mots : efficacité, solution, humain.' },
        { t: 'chips', items: ['efficacité', 'solution', 'humain'] },
        { t: 'h', x: 'Pourquoi on nous choisit' },
        { t: 'ul', items: ['Réactivité, solutions efficaces, interlocuteurs humains et expérimentés (Tiziana).', 'La recommandation et la langue (Greg).'] },
        { t: 'p', x: "Les deux lectures se complètent : le client arrive par recommandation, il reste pour la réactivité et l'humain." },
        { t: 'h', x: 'Ce contre quoi nous nous battons' },
        {
          t: 'ul',
          items: [
            "Un système fiscal et administratif qui n'a pas été pensé pour les métiers et les modes de vie du digital. Tiziana parle de « manipulation gouvernementale » : formulation publique à trancher.",
            "Les réponses toutes faites de l'IA, que les clients suivent à la lettre et qui n'ont aucune expérience du terrain.",
          ],
        },
        { t: 'p', x: 'Ce qui justifie nos prix : un service de qualité rendu par des experts. Nous ne baissons pas nos prix, parce que baisser le prix baisse la valeur.' },
        { t: 'p', x: "Humain, pas IA. Les clients satisfaits citent le fait d'avoir des personnes disponibles et non une IA. Conséquence pour nos outils : l'IA peut préparer et assister, la relation client reste portée par l'équipe. Règle précise à trancher." },
        {
          t: 'note',
          x: "Interne ou partenaires : à trancher. Tiziana écrit « on fait tout en interne, nous sommes les intermédiaires des autorités et des banques ». Greg écrit « avec l'aide de nos partenaires si nécessaire ». Le positionnement actuel dit « architecte qui coordonne des professionnels réglementés ». Il faut une seule version.",
        },
      ],
    },
    {
      id: 'principes',
      n: '4',
      title: 'Principes de travail',
      sub: 'Cinq principes ressortent des réponses.',
      blocks: [
        {
          t: 'ol',
          items: [
            'Nous ne faisons pas de fausse promesse. C\'est le regret cité par Greg et la base de nos lignes rouges.',
            'Nous tenons les délais. Un délai manqué se voit immédiatement côté client.',
            'Nous communiquons entre nous. Un manque de coordination interne se lit comme un manque de sérieux.',
            'Nous gardons notre posture. Nous pouvons être proches du client, sans être « trop gentils » ni brader.',
            "Nous choisissons nos clients. Nous refusons ceux qui consomment l'énergie de l'équipe.",
          ],
        },
        {
          t: 'quote',
          label: 'Une leçon à appliquer en appel et en contenu',
          x: "Tiziana : trop d'information donnée par passion laisse le client plus perdu qu'au départ, ou soulagé sur le moment sans passer à l'action. Donc une idée par échange, et toujours une étape suivante.",
        },
        {
          t: 'p',
          x: "Ce qui n'a pas sa place dans l'équipe : le manque de loyauté, le détournement de clients, l'absence d'implication dans le développement du cabinet, le refus de s'adapter, le silence, le manque d'empathie, l'absence.",
        },
        { t: 'p', x: "Ce que nous ne ferons jamais, quel que soit le prix : blanchir de l'argent ou travailler avec une activité illégale." },
      ],
    },
    {
      id: 'clients',
      n: '5',
      title: 'Clients',
      blocks: [
        { t: 'lead', x: "Notre client est un entrepreneur du digital qui s'expatrie ou l'a déjà fait, et qui a besoin d'encaisser." },
        { t: 'h', x: 'Profils idéaux' },
        {
          t: 'table',
          head: ['Profil', 'Activité', 'CA annuel', 'Situation', 'Source'],
          rows: [
            ['Le futur expatrié', 'Coach en ligne, formateur, consultant, vendeur de services', '50K à 100K', "Réside encore en Europe, s'expatrie dans les 6 mois", 'Tiziana et Greg'],
            ["L'e-commerçant", 'E-commerce', '500K à 1M', 'Expatrié ou expatriation envisagée', 'Greg'],
            ['Le lanceur de projet', 'Projet en démarrage, avec des fonds', 'Non précisé', "S'expatriera ensuite. Peut devoir dissoudre si le projet ou l'expatriation échoue. Le plus rentable selon Tiziana", 'Tiziana'],
            ['Le déjà expatrié', 'Variable', 'Non précisé', 'A déjà une structure ou non : reprise de comptabilité, remise en ordre', 'Tiziana'],
          ],
        },
        {
          t: 'note',
          x: 'La liste finale des trois profils prioritaires est à trancher. Tiziana cite la France, la Belgique, l\'Allemagne et les Pays-Bas dans sa description du premier profil : pays de départ visés ou exclus, à confirmer.',
        },
        {
          t: 'cards',
          cols: 2,
          items: [
            {
              title: "Ce qui déclenche l'appel",
              list: [
                "Il doit encaisser et a besoin d'une solution bancaire.",
                'Il lui faut une structure pour être pris au sérieux par ses clients.',
                'Il atteint le plafond de la micro-entreprise.',
                "Il s'expatrie et a besoin d'une structure.",
              ],
            },
            {
              title: 'Ses peurs, dans ses mots',
              list: ['« Je ne comprends rien. »', '« Je ne suis pas papiers. »', '« Mon compte est bloqué. »', "« J'ai besoin d'un accompagnement. »", "« J'ai besoin qu'on m'assiste. »"],
            },
          ],
        },
        { t: 'p', x: "La peur dominante est l'argent bloqué. Les transcriptions d'appels Fireflies sont la source à exploiter pour enrichir cette liste." },
        { t: 'h', x: "Ce qu'il croit à tort" },
        { t: 'ul', items: ["Qu'une société n'entraîne pas de responsabilités.", "Qu'il n'y a pas de comptabilité à tenir.", 'Que ChatGPT a raison.'] },
        { t: 'p', x: "Objections avant signature : une seule remontée, « l'IA m'a dit que ». Réponse : l'IA n'a pas d'expérience du terrain. Les autres objections sont à collecter auprès des closers." },
        { t: 'p', x: 'Six mois après : il a son compte en banque et une structure stable qui encaisse. Il est rassuré, soulagé, et sait qu\'il peut compter sur une équipe disponible.' },
        { t: 'p', x: 'Pourquoi certains partent : leur activité ne fonctionne plus (Greg).' },
        { t: 'h', x: 'Profils que nous refusons' },
        {
          t: 'ul',
          items: [
            "Celui qui ne compte pas s'expatrier, sauf validation interne.",
            "Celui qui veut une société étrangère pour sortir l'argent de sa structure française.",
            'Celui qui ne veut pas payer la TVA ou ne veut rien déclarer.',
            'Celui qui demande un nominé.',
            'Celui qui perçoit des aides publiques dans son pays de résidence et veut les cumuler sans déclarer.',
            'Les activités physiques.',
            "Le client qui consomme l'énergie de l'équipe.",
          ],
        },
      ],
    },
    {
      id: 'marche',
      n: '6',
      title: 'Marché et concurrents',
      blocks: [
        { t: 'lead', x: "Notre premier concurrent est le client qui pense le faire seul : la plupart essaient, puis n'arrivent pas à mettre en place ou activer leurs plateformes bancaires (Greg)." },
        {
          t: 'p',
          x: "Concurrents cités par Tiziana : Louis, Emile, Quentin Cellerier. Elle parle d'une autre philosophie et d'une autre stratégie, et d'une « guerre » entre services présentés différemment. Noms complets et différences précises à compléter.",
        },
        { t: 'quote', label: 'Face à « je garde mon comptable », « je le fais seul » ou « je ne fais rien »', x: '« Tu es libre de choisir avec qui tu travailles. » Nous ne courons pas après le client.' },
        { t: 'h', x: 'Ce qui change dans les deux ans' },
        { t: 'ul', items: ['Les banques se durcissent, pendant que de nouvelles apparaissent.', 'La pression fiscale française augmente.', "De plus en plus d'expatriés ont besoin d'un conseil global."] },
        { t: 'p', x: "Périmètre de la marque : le marché francophone. Le Pôle France n'est pas mis en avant. Le compte hispanophone n'est pas relié à Fynovates." },
      ],
    },
    {
      id: 'voix',
      n: '7',
      title: 'Voix et ton',
      blocks: [
        { t: 'lead', x: "Fynovates parle comme un avocat fiscaliste de 45 ans qui s'exprime et se positionne avec autorité. La référence donnée par Tiziana est la série Suits." },
        { t: 'note', x: "Attention : nous avons le ton d'un avocat, nous ne disons jamais que nous sommes avocats." },
        {
          t: 'table',
          head: ['Axe', 'Position', 'Lecture'],
          rows: [
            ['Sérieux ↔ Décontracté', '2 sur 5', 'Sérieux, sans raideur'],
            ['Technique ↔ Vulgarisé', '3 sur 5', "À l'équilibre : précis mais compréhensible"],
            ['Rassurant ↔ Provocant', '1 sur 5', 'Toujours rassurant'],
            ['Élitiste ↔ Accessible', '2 sur 5', 'Plutôt sélectif'],
            ['Discret ↔ Affirmé', '4 sur 5', 'Affirmé'],
          ],
        },
        { t: 'p', x: 'Tu ou vous : vous partout, tu sur WhatsApp.' },
        { t: 'p', x: 'Proximité : nous pouvons devenir familiers avec le client, en gardant notre posture.' },
        { t: 'note', x: 'Non renseigné, à compléter : les mots et expressions maison, les mots bannis, un exemple de contenu qui sonne juste et un qui sonne faux.' },
      ],
    },
    {
      id: 'lignes-rouges',
      n: '8',
      title: 'Lignes rouges',
      sub: 'Aucun contenu, aucun closer, aucun setter et aucun agent IA ne franchit ces lignes.',
      blocks: [
        { t: 'h', x: 'Affirmations interdites' },
        {
          t: 'chips',
          tone: 'no',
          items: ['« Aucun risque. »', '« On vous ouvre un compte dans la banque de votre choix » ou « compte accepté à 100 % ».', '« On est avocats. »', '« Aucun contrôle ni justificatif nécessaire. »', '« Aucune obligation fiscale. »'],
        },
        { t: 'h', x: 'Mots à remplacer' },
        {
          t: 'table',
          head: ['À éviter', 'À dire'],
          rows: [
            ["0 % d'impôt", 'Fiscalité potentiellement avantageuse'],
            ['Anonymat total', 'Confidentialité dans les limites prévues par la réglementation de chaque juridiction'],
          ],
        },
        {
          t: 'cards',
          cols: 3,
          items: [
            {
              title: "Ce sur quoi personne ne s'engage en conversation",
              list: ['Une remise.', 'Un remboursement.', 'Une information sur un autre client.', 'Une exonération fiscale garantie.', "L'absence de déclaration de TVA ou d'impôts."],
            },
            {
              title: 'Sujets que nous ne traitons pas publiquement',
              list: [
                'Les nominés.',
                "L'optimisation fiscale présentée comme une recette interne.",
                "Les dépenses personnelles passées par l'entreprise.",
                'Les procédures internes de Fynovates.',
                'Les procédures KYC : nous n\'expliquons jamais comment les contourner. Formulation à valider par Greg.',
              ],
            },
            {
              title: 'Demandes que nous refusons de traiter',
              list: ["Une holding étrangère pour sortir l'argent d'une structure française.", 'Les activités physiques.', "Le client qui ne veut pas s'expatrier, sauf validation interne."],
            },
          ],
        },
        {
          t: 'p',
          x: "Validation avant publication : tout ce qui touche à l'image, aux services ou au cabinet passe par Tiziana. Greg cite un circuit Tiziana, Greg, Lupo, et la publicité éducative comme catégorie à part. Circuit, délai et contenus dispensés de validation : à trancher.",
        },
        { t: 'note', x: 'Mentions obligatoires par canal : non renseigné. Mentions légales et CGV à définir.' },
      ],
    },
    {
      id: 'tiziana-comptes',
      n: '9',
      title: 'Tiziana et les comptes',
      blocks: [
        {
          t: 'lead',
          x: "Fynovates doit pouvoir exister sans Tiziana à l'écran : c'est une marque indépendante, reconnue pour la qualité de ses services, dont Tiziana reste l'image principale. Associés, collaborateurs, partenaires et clients peuvent aussi l'incarner.",
        },
        {
          t: 'cards',
          cols: 2,
          items: [
            { k: 'Je', title: '« Je »', body: 'La fondation du cabinet, le leadership.' },
            { k: 'Nous', title: '« Nous »', body: 'Les services du cabinet.' },
          ],
        },
        {
          t: 'table',
          head: ['Compte', 'Rôle'],
          rows: [
            ['@tizianacaci', "Femme d'affaires, leadership, collaborations"],
            ['@madamecaci', 'Tiziana chez Fynovates'],
            ['Fynovates', 'Le cabinet et ses services'],
            ['Compte hispanophone', 'Séparé, à ne pas relier au reste'],
          ],
        },
        {
          t: 'p',
          x: "Légitimité que l'on peut citer : 6 ans directrice générale de cabinet en France, au Royaume-Uni et en Belgique. Le master en comptabilité et finance n'est pas terminé : recommandation, ne pas le citer comme diplôme.",
        },
        {
          t: 'cards',
          cols: 2,
          items: [
            { title: 'Public', body: "L'évolution de l'entreprise, l'équipe, les collaborations, les services." },
            { title: 'Privé', body: 'La vie amoureuse, le train de vie.' },
          ],
        },
        { t: 'note', x: 'Non renseigné, à compléter : ses expressions et tournures à garder ou à éviter dans les textes écrits en son nom.' },
      ],
    },
    {
      id: 'a-trancher',
      n: '10',
      title: 'À trancher',
      sub: 'Quatorze points bloquent la version finale. Les quatre premiers changent le fond du document.',
      blocks: [
        {
          t: 'table',
          head: ['#', 'Point', "Ce qu'on a", 'Qui'],
          rows: [
            ['1', 'Interne ou partenaires', '« Tout en interne » (Tiziana), « avec nos partenaires » (Greg), « architecte qui coordonne » (positionnement actuel)', 'Tiziana'],
            ['2', "Place de l'IA face au client", 'Les clients valorisent « humain, pas d\'IA », alors que des agents IA sont prévus', 'Tiziana, Lupo'],
            ['3', 'Trois profils prioritaires', 'Quatre profils remontés, découpés par situation (Tiziana) ou par CA (Greg)', 'Tiziana, Greg'],
            ['4', 'Client non expatrié et Pôle France', "Refusé « sauf validation interne », Pôle France non mis en avant : critère d'acceptation à écrire", 'Tiziana'],
            ['5', 'Afficher « 800 entrepreneurs »', 'Tiziana hésite sur la formulation', 'Tiziana'],
            ['6', "Taille de l'équipe", '12 annoncés, décompte à confirmer', 'Tiziana'],
            ['7', 'Corrections de Greg', '« À corriger » coché sur cibles, offre, Pôle France, équipe, sans détail', 'Greg'],
            ['8', 'Circuit de validation', 'Tiziana seule, ou Tiziana, Greg, Lupo. Délai non donné', 'Tiziana'],
            ['9', '« Manipulation gouvernementale »', 'Formulation publique de notre combat', 'Tiziana'],
            ['10', 'Sujet KYC', 'Formulation de la règle', 'Greg'],
            ['11', 'Aides publiques', 'Lecture de la réponse de Greg sur les profils refusés à confirmer', 'Greg'],
            ['12', 'Voix', 'Mots maison, mots bannis, exemples de contenus, expressions de Tiziana', 'Tiziana'],
            ['13', 'Objections et concurrents', 'Une objection sur cinq, trois noms sans différences', 'Closers, Tiziana'],
            ['14', 'Mentions obligatoires et vision à 3 ans', 'Non renseignées ou sans chiffre', 'Greg, Tiziana'],
          ],
        },
      ],
    },
  ],
}
