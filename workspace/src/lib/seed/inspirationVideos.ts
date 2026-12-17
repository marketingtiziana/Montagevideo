/* Contenus « À réagir » : fichiers dans public/inspirations/.
   - Les vidéos : .mp4 (+ vignette .jpg), id « video-NNN », kind 'video'
   - Extraits d’émission : .mp4 (+ vignette .jpg), id « extrait-NNN », kind 'extrait'
   - Commentaires : capture .jpg/.png, id « comment-NNN », kind 'commentaire'
   Pour en ajouter un : déposer le fichier dans public/inspirations/ puis ajouter une ligne ici. */

export type ReactKind = 'video' | 'extrait' | 'commentaire'

export interface InspirationVideo {
  id: string
  file: string
  poster?: string
  source: string
  added: string
  format: string
  kind?: ReactKind
  /** paysage 16:9 (extraits d’émission) */
  wide?: boolean
}

export const inspirationVideos: InspirationVideo[] = [
  { id: 'video-001', file: 'inspirations/video-001.mp4', poster: 'inspirations/video-001.jpg', source: 'Instagram', added: '2026-12-05', format: 'Vertical 9:16 · 42 s' },
  { id: 'video-002', file: 'inspirations/video-002.mp4', poster: 'inspirations/video-002.jpg', source: 'Instagram', added: '2026-12-07', format: 'Vertical 9:16 · 34 s' },
  { id: 'video-003', file: 'inspirations/video-003.mp4', poster: 'inspirations/video-003.jpg', source: 'Instagram', added: '2026-12-09', format: 'Vertical 9:16 · 31 s' },
]

export const extraits: InspirationVideo[] = []

export const commentaires: InspirationVideo[] = []

export const REACT_KINDS: Record<ReactKind, { items: InspirationVideo[]; path: string; title: string; one: string; prefix: string; desc: string }> = {
  video: { items: inspirationVideos, path: '/videos-inspiration', title: 'Les vidéos', one: 'Vidéo', prefix: 'video-', desc: 'Vidéos repérées sur les réseaux sociaux et ailleurs.' },
  extrait: { items: extraits, path: '/a-reagir/extraits', title: 'Extraits', one: 'Extrait', prefix: 'extrait-', desc: 'Extraits d’émissions (TV, podcasts, interviews) auxquels réagir.' },
  commentaire: { items: commentaires, path: '/a-reagir/commentaires', title: 'Commentaires', one: 'Commentaire', prefix: 'comment-', desc: 'Captures de commentaires (questions, objections, idées reçues) auxquels répondre en vidéo.' },
}

export const ALL_REACT: InspirationVideo[] = [
  ...inspirationVideos.map((v) => ({ ...v, kind: 'video' as const })),
  ...extraits.map((v) => ({ ...v, kind: 'extrait' as const })),
  ...commentaires.map((v) => ({ ...v, kind: 'commentaire' as const })),
]
