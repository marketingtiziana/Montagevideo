export interface NavItem {
  path: string
  label: string
  locked?: boolean
}
export interface NavGroup {
  label: string
  items: NavItem[]
}

export const NAV: NavGroup[] = [
  {
    label: 'Fynovates',
    items: [
      { path: '/brand-book/fn', label: 'ADN' },
      { path: '/da/fn-textures', label: 'Branding' },
    ],
  },
  {
    label: 'Tiziana Caci',
    items: [
      { path: '/brand-book/tz', label: 'ADN' },
      { path: '/da/tz-palettes', label: 'Branding' },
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
    ],
  },
  {
    label: 'À réagir',
    items: [{ path: '/videos-inspiration', label: 'Les vidéos' }],
  },
  {
    label: 'Plateformes',
    items: [
      { path: '/channel/yt-fn', label: 'YouTube Fynovates', locked: true },
      { path: '/plaquettes/linkedin-fynovates', label: 'Identité LinkedIn Fynovates', locked: true },
      { path: '/channel/ig-fn', label: 'Instagram Fynovates', locked: true },
      { path: '/channel/tt-fn', label: 'TikTok Fynovates', locked: true },
      { path: '/channel/li-fn', label: 'LinkedIn Fynovates', locked: true },
      { path: '/channel/ig-tz', label: 'Instagram Tiziana', locked: true },
      { path: '/channel/li-tz', label: 'LinkedIn Tiziana', locked: true },
    ],
  },
]

export function findNav(pathname: string): { group: NavGroup; item: NavItem } | null {
  for (const group of NAV) for (const item of group.items) if (item.path === pathname) return { group, item }
  return null
}
