export interface NavItem {
  path: string
  label: string
  locked?: boolean
  vote?: boolean
  /** symbole affiché à la place de l’icône (catégories minimalistes) */
  symbol?: string
  /** sous-partie à l’intérieur d’un bloc (ex. « À réagir » dans Espace Tiziana) */
  section?: string
}
export interface NavGroup {
  label: string
  highlight?: boolean
  /** titre de partie en blanc plein (bulle bleu foncé) */
  whiteLabel?: boolean
  /** couleur de la bulle (défaut : bleu foncé) */
  bg?: string
  /** parties regroupées dans une même bulle blanche (texte noir) */
  whiteBox?: 'top' | 'bottom'
  cinema?: boolean
  /** catégorie minimaliste : une seule ligne fine avec icône, sans bulle */
  minimal?: boolean
  items: NavItem[]
}

export const NAV: NavGroup[] = [
  {
    label: 'Espace Tiziana',
    highlight: true,
    whiteLabel: true,
    bg: '#6b1414',
    items: [
      { path: '/a-tourner', label: 'À tourner' },
      { path: '/dossiers-tournage', label: 'Dossiers de tournage' },
      { path: '/questions-videos', label: 'Questions pour vidéos académiques' },
      { path: '/videos-inspiration', label: 'Les vidéos', section: 'À réagir' },
      { path: '/a-reagir/extraits', label: 'Extraits', section: 'À réagir' },
      { path: '/a-reagir/commentaires', label: 'Commentaires', section: 'À réagir' },
    ],
  },
  {
    label: 'Setter',
    minimal: true,
    items: [{ path: '/setter', label: 'Espace Simon', symbol: '€' }],
  },
  {
    label: 'Espace Lupo',
    highlight: true,
    whiteLabel: true,
    bg: '#123d2a',
    items: [
      { path: '/journeys', label: 'Parcours & CTA' },
      { path: '/funnels', label: 'Liens des funnels' },
    ],
  },
  {
    label: 'Calendrier',
    minimal: true,
    items: [{ path: '/posts-planifies', label: 'Posts planifiés' }],
  },
  {
    label: 'Fynovates',
    whiteBox: 'top',
    items: [
      { path: '/brand-book/fn', label: 'ADN' },
      { path: '/da/fn-textures', label: 'Branding', vote: true },
    ],
  },
  {
    label: 'Tiziana Caci',
    whiteBox: 'bottom',
    items: [
      { path: '/brand-book/tz', label: 'ADN' },
      { path: '/da/tz-palettes', label: 'Branding', vote: true },
      { path: '/formats-tournage', label: 'Formats à tourner' },
    ],
  },
  {
    label: 'Plateformes',
    highlight: true,
    whiteLabel: true,
    items: [
      { path: '/channel/yt-fn', label: 'YouTube Fynovates', vote: true },
      { path: '/channel/ig-fn', label: 'Instagram Fynovates', vote: true },
      { path: '/channel/tt-fn', label: 'TikTok Fynovates', vote: true },
      { path: '/channel/li-fn', label: 'LinkedIn Fynovates', vote: true },
      { path: '/channel/ig-tz', label: 'Instagram Tiziana', vote: true },
      { path: '/channel/ig-tzb', label: 'Instagram Tiziana Business', vote: true },
      { path: '/channel/li-tz', label: 'LinkedIn Tiziana', vote: true },
    ],
  },
  {
    label: 'Indisponible',
    minimal: true,
    items: [{ path: '/rhythm', label: 'Rythme de publication', locked: true }],
  },
]

export function findNav(pathname: string): { group: NavGroup; item: NavItem } | null {
  for (const group of NAV) for (const item of group.items) if (item.path === pathname) return { group, item }
  return null
}
