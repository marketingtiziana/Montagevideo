/* Routine quotidienne du setter : tour des 6 comptes, réponses, remontées.
   Proposition de routine : durées et ordre à ajuster avec l’équipe. */

export interface RoutineStep {
  id: string
  label: string
  /** où regarder, précisément */
  where?: string[]
  tag?: string
}
export interface RoutineBlock {
  id: string
  title: string
  when: string
  dur: string
  goal: string
  steps: RoutineStep[]
}

export const ROUTINE: RoutineBlock[] = [
  {
    id: 'matin',
    title: 'Tour complet des 6 comptes',
    when: 'Matin, à heure fixe',
    dur: '≈ 45 min',
    goal: 'Personne n’attend plus de 24 h une réponse. On commence par les messages privés, là où sont les prospects chauds, puis les commentaires publics.',
    steps: [
      {
        id: 'ig-tz',
        tag: 'Instagram',
        label: 'Instagram Tiziana',
        where: ['Messages, y compris le dossier « Demandes »', 'Réponses aux stories', 'Commentaires des 3 derniers posts et reels', 'Mentions et identifications'],
      },
      {
        id: 'ig-fn',
        tag: 'Instagram',
        label: 'Instagram Fynovates',
        where: ['Messages, y compris le dossier « Demandes »', 'Réponses aux stories', 'Commentaires des 3 derniers posts et reels', 'Mentions et identifications'],
      },
      {
        id: 'li-tz',
        tag: 'LinkedIn',
        label: 'LinkedIn Tiziana',
        where: ['Messagerie', 'Commentaires des posts de la semaine', 'Invitations reçues accompagnées d’une note', 'Mentions dans les notifications'],
      },
      {
        id: 'li-fn',
        tag: 'LinkedIn',
        label: 'Page LinkedIn Fynovates',
        where: ['Commentaires des publications de la page', 'Mentions de la page (onglet Activité)', 'Messages de la page, s’ils sont activés'],
      },
      {
        id: 'tt-fn',
        tag: 'TikTok',
        label: 'TikTok Fynovates',
        where: ['Commentaires des 5 dernières vidéos', 'Messages', 'Questions qui méritent une réponse en vidéo : à noter'],
      },
      {
        id: 'yt-fn',
        tag: 'YouTube',
        label: 'YouTube Fynovates',
        where: ['YouTube Studio › Communauté › Commentaires, filtre « non répondus »', 'Commentaires sous les Shorts', 'Questions sous les vidéos longues les plus vues'],
      },
    ],
  },
  {
    id: 'publication',
    title: 'Veille du post du jour',
    when: 'Dans l’heure qui suit chaque publication',
    dur: '≈ 10 min',
    goal: 'Les premiers commentaires d’un post sont ceux qu’on voit en premier : on y répond vite, et on lance la conversation. Les jours et heures sont dans « Rythme de publication ».',
    steps: [
      { id: 'pub-rep', label: 'Répondre à chaque commentaire arrivé depuis la publication' },
      { id: 'pub-dm', label: 'Passer en message privé avec ceux qui posent une question personnelle' },
    ],
  },
  {
    id: 'prescripteurs',
    title: 'Prescripteurs LinkedIn',
    when: 'Après le tour du matin',
    dur: '≈ 15 min',
    goal: 'Construire le réseau de partenaires sans démarchage agressif (voir la liste plus bas).',
    steps: [
      { id: 'pr-com', label: 'Commenter 3 posts de prescripteurs avec un vrai apport, sans parler de Fynovates' },
      { id: 'pr-inv', label: 'Envoyer 5 invitations à des profils de priorité 1, sans argumentaire commercial' },
      { id: 'pr-msg', label: 'Écrire aux nouvelles connexions avec l’angle de leur fiche' },
    ],
  },
  {
    id: 'soir',
    title: 'Relances et remontées',
    when: 'Fin de journée',
    dur: '≈ 20 min',
    goal: 'Rien ne se perd : chaque conversation a une suite, chaque question utile remonte à l’équipe.',
    steps: [
      { id: 'soir-tour', label: 'Dernier passage rapide sur les messages des 6 comptes' },
      { id: 'soir-relance', label: 'Relancer les conversations restées sans réponse depuis la veille' },
      { id: 'soir-retours', label: 'Noter les problématiques entendues dans « Problématiques prospects »' },
      { id: 'soir-dyn', label: 'Noter ce que tu observes dans « Dynamiques de l’audience »' },
      { id: 'soir-tourner', label: 'Question posée plusieurs fois ? L’ajouter dans « À tourner »' },
    ],
  },
]

export const ROUTINE_HEBDO: string[] = [
  'Le vendredi : relire les problématiques de la semaine et faire ressortir les 5 questions les plus fréquentes pour Tiziana.',
  'Vérifier que chaque question fréquente a une vidéo à envoyer ; sinon, l’ajouter dans « À tourner ».',
  'Faire le point sur les prescripteurs : qui a accepté, qui a répondu, quel format proposer.',
]

/* que répondre selon le type de commentaire ou de message */
export const ROUTINE_REGLES: { t: string; d: string; tone: 'ok' | 'warn' | 'stop' }[] = [
  { t: 'Question fiscale ou bancaire précise', d: 'Jamais de réponse technique en public. Remercier, donner une réponse générale, proposer d’en parler en message privé. En privé : envoyer la vidéo de la thématique, puis proposer un appel.', tone: 'warn' },
  { t: '« Comment travailler avec vous ? », « Combien ça coûte ? »', d: 'Prospect chaud : message privé immédiat et proposition d’appel. Aucun prix ni promesse non validés.', tone: 'ok' },
  { t: 'Compliment, remerciement, témoignage', d: 'Aimer et répondre personnellement, avec son prénom. Un témoignage intéressant : le signaler à l’équipe.', tone: 'ok' },
  { t: 'Question générale sur le sujet du post', d: 'Répondre en public en une ou deux phrases et renvoyer vers la vidéo qui traite le sujet.', tone: 'ok' },
  { t: 'Critique ou commentaire négatif', d: 'Ne pas supprimer, ne pas débattre. Faire remonter à Tiziana avant toute réponse.', tone: 'warn' },
  { t: 'Spam, arnaque, faux compte', d: 'Masquer ou supprimer, puis signaler le compte.', tone: 'stop' },
  { t: 'Demande hors cible (pas d’expatriation, contournement fiscal, prête-nom…)', d: 'Réponse polie et courte, sans accompagnement : ce sont les profils que nous refusons (ADN, section Clients).', tone: 'stop' },
]
