/* Formats vidéo à tourner par Tiziana. `def` = définition validée (texte donné, non modifié).
   Tout le reste (étapes, matériel marqué p: true) est une proposition à valider. */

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

export interface Line {
  x: string
  p?: boolean
}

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
  steps: Line[]
  gear: Line[]
}

const MIC: SetItem = { k: 'mic', x: 0, y: 0, label: 'Micro', p: true }
const at = (i: SetItem, x: number, y: number): SetItem => ({ ...i, x, y })

export const formatsTournage: FormatTournage[] = [
  {
    id: 'ipad-facecam',
    n: '01',
    name: 'iPad + facecam',
    def: 'Tiziana est filmée face caméra et, en même temps, on voit l’écran de sa tablette où elle dessine et prend des notes pendant qu’elle explique.',
    set: [
      { k: 'desk', x: 130, y: 96 },
      { k: 'tz', x: 130, y: 58, label: 'Tiziana' },
      { k: 'tablet', x: 130, y: 96, label: 'Tablette · écran enregistré' },
      { k: 'cam', x: 130, y: 152, r: -90, label: 'Caméra face' },
      { k: 'light', x: 52, y: 128, r: -40, label: 'Lumière', p: true },
      at(MIC, 176, 52),
    ],
    screen: 'pip-ipad',
    screenNote: 'L’écran de la tablette en plein cadre, Tiziana en incrustation.',
    ratio: 'À définir',
    steps: [
      { x: 'Préparer le sujet et une page vierge sur la tablette', p: true },
      { x: 'Lancer l’enregistrement de l’écran de la tablette' },
      { x: 'Filmer Tiziana face caméra pendant qu’elle explique, dessine et note' },
      { x: 'Envoyer au montage la vidéo caméra et l’enregistrement d’écran', p: true },
    ],
    gear: [{ x: 'Caméra (face)' }, { x: 'Tablette + stylet' }, { x: 'Enregistrement de l’écran de la tablette' }, { x: 'Micro', p: true }, { x: 'Lumière', p: true }],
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
    steps: [
      { x: 'Relier la tablette à la télé et vérifier l’affichage', p: true },
      { x: 'Cadrer Tiziana et la télé ensemble', p: true },
      { x: 'Elle écrit sur la tablette, la télé affiche tout en grand' },
      { x: 'Envoyer au montage la vidéo caméra', p: true },
    ],
    gear: [{ x: 'Caméra' }, { x: 'Tablette + stylet' }, { x: 'Télé' }, { x: 'Liaison tablette → télé' }, { x: 'Micro', p: true }, { x: 'Lumière', p: true }],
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
    steps: [
      { x: 'Choisir la vidéo à commenter (page « Les vidéos », statut « À tourner »)', p: true },
      { x: 'La regarder avant de tourner', p: true },
      { x: 'Filmer la réaction de Tiziana' },
      { x: 'Envoyer au montage la vidéo d’origine et la réaction : la vidéo passe au début' },
    ],
    gear: [{ x: 'Caméra' }, { x: 'La vidéo de la personne' }, { x: 'Micro', p: true }, { x: 'Lumière', p: true }],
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
    steps: [
      { x: 'Garder la caméra ou le téléphone sur soi', p: true },
      { x: 'Elle filme les moments de sa vie de dirigeante' },
      { x: 'Envoyer tous les rushs au montage', p: true },
    ],
    gear: [{ x: 'Caméra ou téléphone tenu à la main' }, { x: 'Micro', p: true }],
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
    steps: [
      { x: 'Choisir le sujet', p: true },
      { x: 'Filmer Tiziana face caméra, sans support' },
      { x: 'Envoyer la vidéo au montage', p: true },
    ],
    gear: [{ x: 'Caméra (face)' }, { x: 'Micro', p: true }, { x: 'Lumière', p: true }],
  },
  {
    id: 'broll-texte',
    n: '06',
    name: 'B-roll Tiziana + texte à l’écran',
    def: 'Plans d’illustration de Tiziana, le message est porté par le texte incrusté.',
    set: [
      { k: 'tz', x: 130, y: 80, label: 'Tiziana' },
      { k: 'cam', x: 130, y: 152, r: -90, label: 'Plan 1' },
      { k: 'cam', x: 36, y: 92, r: -8, label: 'Plan 2' },
      { k: 'cam', x: 222, y: 40, r: 150, label: 'Plan 3' },
    ],
    screen: 'broll',
    screenNote: 'Des plans de Tiziana, le message écrit par-dessus.',
    ratio: 'À définir',
    steps: [
      { x: 'Écrire le texte qui portera le message', p: true },
      { x: 'Tourner plusieurs plans d’illustration de Tiziana (angles différents)' },
      { x: 'Envoyer au montage les plans et le texte à incruster' },
    ],
    gear: [{ x: 'Caméra' }, { x: 'Texte à incruster (au montage)' }],
  },
]
