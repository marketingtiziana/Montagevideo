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
    label: 'Stratégie',
    items: [
      { path: '/brand-book/fn', label: 'ADN Fynovates' },
      { path: '/brand-book/tz', label: 'Brand book Tiziana' },
      { path: '/insights', label: 'Problématiques prospects' },
      { path: '/journeys', label: 'Parcours & CTA' },
      { path: '/rhythm', label: 'Rythme de publication' },
    ],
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
  {
    label: 'Direction artistique',
    items: [
      { path: '/da/FN', label: 'Charte Fynovates' },
      { path: '/da/fn-textures', label: 'Fynovates — feed & charte en textures' },
      { path: '/da/TZ', label: 'Charte Tiziana' },
      { path: '/da/tz-palettes', label: 'DA D satin — toutes les couleurs' },
      { path: '/templates', label: 'Templates' },
      { path: '/gallery', label: 'Galerie visuelle' },
    ],
  },
  {
    label: 'Idées de contenus',
    items: [
      { path: '/longform', label: 'Long formats YouTube' },
      { path: '/questions-videos', label: 'Questions pour vidéos académiques' },
      { path: '/ideas', label: 'Idées par plateforme' },
      { path: '/matrix', label: 'Déclinaisons' },
    ],
  },
]

export function findNav(pathname: string): { group: NavGroup; item: NavItem } | null {
  for (const group of NAV) for (const item of group.items) if (item.path === pathname) return { group, item }
  return null
}
