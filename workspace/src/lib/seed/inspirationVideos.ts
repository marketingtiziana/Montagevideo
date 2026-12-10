/* Vidéos d’inspiration (réseaux sociaux et autres) : fichiers dans public/inspirations/.
   Pour en ajouter une : déposer le .mp4 (et une vignette .jpg) dans public/inspirations/ puis ajouter une ligne ici. */

export interface InspirationVideo {
  id: string
  file: string
  poster?: string
  source: string
  added: string
  format: string
}

export const inspirationVideos: InspirationVideo[] = [
  { id: 'video-001', file: 'inspirations/video-001.mp4', poster: 'inspirations/video-001.jpg', source: 'Instagram', added: '2026-12-05', format: 'Vertical 9:16 · 42 s' },
  { id: 'video-002', file: 'inspirations/video-002.mp4', poster: 'inspirations/video-002.jpg', source: 'Instagram', added: '2026-12-07', format: 'Vertical 9:16 · 34 s' },
  { id: 'video-003', file: 'inspirations/video-003.mp4', poster: 'inspirations/video-003.jpg', source: 'Instagram', added: '2026-12-09', format: 'Vertical 9:16 · 31 s' },
]
