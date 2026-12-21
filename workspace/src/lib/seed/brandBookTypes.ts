/* Transcription fidèle des documents de marque (PDF fournis) : un document = des sections faites de blocs. */

export interface BBCard {
  k?: string
  title?: string
  body?: string
  says?: string
  list?: string[]
}

export type BBBlock =
  | { t: 'p'; x: string }
  | { t: 'lead'; x: string }
  | { t: 'h'; x: string }
  | { t: 'ul'; items: string[] }
  | { t: 'ol'; items: string[] }
  | { t: 'table'; head: string[]; rows: string[][] }
  | { t: 'cards'; cols?: 2 | 3 | 4; items: BBCard[] }
  | { t: 'quote'; label?: string; x: string }
  | { t: 'chips'; items: string[]; tone?: 'ok' | 'no' }
  | { t: 'stats'; items: [string, string][] }
  | { t: 'note'; x: string }

export interface BBSection {
  id: string
  n: string
  kicker?: string
  title: string
  sub?: string
  blocks: BBBlock[]
}

export interface BrandBookDoc {
  eyebrow: string
  title: string
  intro: string
  source: string
  sections: BBSection[]
}
