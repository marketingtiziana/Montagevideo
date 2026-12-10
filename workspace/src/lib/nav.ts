export interface NavItem {
  path: string
  label: string
  locked?: boolean
  vote?: boolean
}
export interface NavGroup {
  label: string
  highlight?: boolean
  cinema?: boolean
  items: NavItem[]
}

export const NAV: NavGroup[] = [
  {
    label: 'Prioritaire',
    highlight: true,
    items: [
      { path: '/setter', label: 'Espace setter' },
      { path: '/a-tourner', label: 'À tourner' },
    ],
  },
  {
    label: 'À réagir',
    cinema: true,
    items: [{ path: '/videos-inspiration', label: 'Les vidéos' }],
  },
  {
    label: 'Fynovates',
    items: [
      { path: '/brand-book/fn', label: 'ADN' },
      { path: '/da/fn-textures', label: 'Branding', vote: true },
    ],
  },
  {
    label: 'Tiziana Caci',
    items: [
      { path: '/brand-book/tz', label: 'ADN' },
      { path: '/da/tz-palettes', label: 'Branding', vote: true },
      { path: '/formats-tournage', label: 'Formats à tourner' },
    ],
  },
  {
    label: 'Problèmes prospects',
    items: [
      { path: '/insights', label: 'Problématiques prospects' },
      { path: '/longform', label: 'Long formats YouTube' },
      { path: '/questions-videos', label: 'Questions pour vidéos académiques' },
    ],
  },
  {
    label: 'Organisation',
    items: [
      { path: '/journeys', label: 'Parcours & CTA' },
      { path: '/rhythm', label: 'Rythme de publication' },
      { path: '/funnels', label: 'Liens des funnels' },
    ],
  },
  {
    label: 'Plateformes',
    items: [
      { path: '/channel/yt-fn', label: 'YouTube Fynovates', vote: true },
      { path: '/plaquettes/linkedin-fynovates', label: 'Identité LinkedIn Fynovates', locked: true },
      { path: '/channel/ig-fn', label: 'Instagram Fynovates', vote: true },
      { path: '/channel/tt-fn', label: 'TikTok Fynovates', vote: true },
      { path: '/channel/li-fn', label: 'LinkedIn Fynovates', vote: true },
      { path: '/channel/ig-tz', label: 'Instagram Tiziana', vote: true },
      { path: '/channel/li-tz', label: 'LinkedIn Tiziana', vote: true },
    ],
  },
]

export function findNav(pathname: string): { group: NavGroup; item: NavItem } | null {
  for (const group of NAV) for (const item of group.items) if (item.path === pathname) return { group, item }
  return null
}
