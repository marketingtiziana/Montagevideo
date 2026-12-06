/* Formats vidéo à tourner par Tiziana. `def` = définition validée (texte donné, non modifié).
   Les éléments de plateau marqués p: true sont des propositions à valider. */

export type SetKind = 'tz' | 'cam' | 'tablet' | 'tv' | 'light' | 'mic' | 'phone' | 'screen' | 'desk'

export interface SetItem {
  k: SetKind
  x: number
  y: number
  /** orientation en degrés (caméra, lumière) : 0 = vers la droite, -90 = vers le haut */
  r?: number
  label?: string
  /** élément proposé, pas dans la définition validée */
  p?: boolean
}

export type ScreenKind = 'pip-ipad' | 'tv-side' | 'reaction' | 'vlog' | 'facecam' | 'broll'

export interface FormatTournage {
  id: string
  n: string
  name: string
  def: string
  set: SetItem[]
  /** flèches entre éléments : [x1, y1, x2, y2, libellé] */
  links?: [number, number, number, number, string][]
  /** trajet (vlog) */
  path?: [number, number][]
  screen: ScreenKind
  screenNote: string
  ratio: string
}

const MIC: SetItem = { k: 'mic', x: 0, y: 0, label: 'Micro', p: true }
const at = (i: SetItem, x: number, y: number): SetItem => ({ ...i, x, y })

export const formatsTournage: FormatTournage[] = [
  {
    id: 'ipad-facecam',
    n: '01',
    name: 'iPad + facecam',
    def: 'Tiziana est filmée face caméra et, en même temps, on voit l’écran de sa tablette où elle dessine et prend des notes pendant qu’elle explique. C’est directement l’iPad qui filme aussi son visage.',
    set: [
      { k: 'desk', x: 130, y: 118 },
      { k: 'tz', x: 130, y: 58, label: 'Tiziana' },
      { k: 'tablet', x: 130, y: 118, r: -90, label: 'iPad : filme son visage + l’écran' },
      { k: 'light', x: 50, y: 66, r: 0, label: 'Lumière', p: true },
      at(MIC, 176, 52),
    ],
    screen: 'pip-ipad',
    screenNote: 'L’écran de l’iPad en plein cadre, son visage (filmé par l’iPad) en incrustation.',
    ratio: 'À définir',
  },
  {
    id: 'tablette-tele',
    n: '02',
    name: 'Présentation tablette + télé',
    def: 'Elle écrit sur sa tablette et la télé à côté d’elle affiche tout en grand.',
    set: [
      { k: 'tz', x: 104, y: 62, label: 'Tiziana' },
      { k: 'tablet', x: 104, y: 92, label: 'Tablette' },
      { k: 'tv', x: 196, y: 58, label: 'Télé' },
      { k: 'cam', x: 146, y: 152, r: -90, label: 'Caméra' },
      { k: 'light', x: 40, y: 124, r: -40, label: 'Lumière', p: true },
      at(MIC, 50, 70),
    ],
    links: [[122, 88, 182, 66, 'affiche']],
    screen: 'tv-side',
    screenNote: 'Tiziana et la télé dans le même cadre : ce qu’elle écrit apparaît en grand.',
    ratio: 'À définir',
  },
  {
    id: 'reaction',
    n: '03',
    name: 'Réaction',
    def: 'La vidéo de quelqu’un passe au début, puis Tiziana réagit.',
    set: [
      { k: 'tz', x: 138, y: 62, label: 'Tiziana' },
      { k: 'screen', x: 66, y: 82, label: 'Écran (revoir la vidéo)', p: true },
      { k: 'cam', x: 138, y: 152, r: -90, label: 'Caméra' },
      { k: 'light', x: 214, y: 128, r: -140, label: 'Lumière', p: true },
      at(MIC, 180, 50),
    ],
    screen: 'reaction',
    screenNote: '1. La vidéo de quelqu’un · 2. Tiziana réagit.',
    ratio: 'À définir',
  },
  {
    id: 'vlog',
    n: '04',
    name: 'Vlog',
    def: 'Elle filme sa vie de dirigeante.',
    set: [
      { k: 'tz', x: 196, y: 70, label: 'Tiziana filme' },
      { k: 'phone', x: 196, y: 98, label: 'Caméra à la main' },
      at(MIC, 232, 50),
    ],
    path: [[30, 140], [70, 110], [120, 128], [160, 92], [196, 70]],
    screen: 'vlog',
    screenNote: 'Filmé par elle, au fil de sa journée.',
    ratio: 'À définir',
  },
  {
    id: 'freestyle',
    n: '05',
    name: 'Vidéo libre (freestyle) facecam',
    def: 'Face caméra, sans support.',
    set: [
      { k: 'tz', x: 130, y: 60, label: 'Tiziana' },
      { k: 'cam', x: 130, y: 152, r: -90, label: 'Caméra face' },
      { k: 'light', x: 52, y: 128, r: -40, label: 'Lumière', p: true },
      at(MIC, 176, 52),
    ],
    screen: 'facecam',
    screenNote: 'Tiziana seule, face caméra.',
    ratio: 'À définir',
  },
  {
    id: 'broll-texte',
    n: '06',
    name: 'B-roll Tiziana + texte à l’écran',
    def: 'Des plans lifestyle de Tiziana en vidéo, avec un texte ajouté par-dessus pour pousser les gens à lire la description.',
    set: [
      { k: 'tz', x: 130, y: 80, label: 'Tiziana' },
      { k: 'cam', x: 130, y: 152, r: -90, label: 'Plan lifestyle' },
      { k: 'cam', x: 36, y: 92, r: -8, label: 'Plan lifestyle' },
      { k: 'cam', x: 222, y: 40, r: 150, label: 'Plan lifestyle' },
    ],
    screen: 'broll',
    screenNote: 'Plans lifestyle de Tiziana + un texte par-dessus qui renvoie vers la description.',
    ratio: 'À définir',
  },
]
