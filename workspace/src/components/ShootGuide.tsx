import { Check, ChevronDown, Clapperboard, Copy } from 'lucide-react'
import { useState } from 'react'
import { Link } from 'react-router-dom'
import { formatsTournage } from '../lib/seed/formatsTournage'

/* Fiche de tournage horizontale (16:9, YouTube long format) générée à partir d’un sujet de vidéo académique :
   la question, son format de tournage et ses sous-thèmes. */

interface Item { q: string; format: string | null; subs: string[] }
interface Guide { install: string[]; cadrage: string[]; support: string; chap: string }

const FMT = new Map(formatsTournage.map((f) => [f.id, f]))

const GUIDES: Record<string, Guide> = {
  'ipad-facecam': {
    install: [
      'iPad en orientation paysage, sur un support incliné face à Tiziana, à hauteur de poitrine.',
      'La caméra frontale de l’iPad filme son visage pendant l’enregistrement de l’écran.',
      'Lumière face à elle, légèrement de côté, pour éviter les reflets sur l’écran.',
      'Micro-cravate ou micro posé hors champ.',
    ],
    cadrage: [
      'Écran de l’iPad en plein cadre 16:9.',
      'Visage en incrustation dans un coin, en bas à droite, environ un quart de la largeur.',
      'Ne rien écrire sous l’incrustation du visage.',
    ],
    support: 'Une page blanche par chapitre, avec le titre du chapitre déjà écrit en haut.',
    chap: 'Écris ce titre en haut de la page, puis dessine le schéma ou les étapes en expliquant.',
  },
  'tablette-tele': {
    install: [
      'Caméra sur trépied, à l’horizontale, à hauteur des yeux.',
      'Tiziana à gauche du cadre, la télé à droite ; la tablette est dupliquée sur la télé.',
      'Lumière de côté sur son visage, jamais face à la télé, pour éviter les reflets.',
      'Micro-cravate ou micro hors champ.',
    ],
    cadrage: [
      'Plan taille : Tiziana sur le tiers gauche, la télé entière et lisible sur le tiers droit.',
      'Exposition réglée sur son visage ; vérifier que l’écran de la télé n’est pas brûlé.',
    ],
    support: 'Une page par chapitre sur la tablette : le titre et trois mots-clés au maximum.',
    chap: 'Affiche ce titre sur la télé, puis écris les points clés en les expliquant.',
  },
  reaction: {
    install: [
      'Caméra face à Tiziana sur trépied, à l’horizontale, à hauteur des yeux.',
      'Un écran hors champ, à côté de la caméra, pour revoir la vidéo commentée.',
      'Lumière à 45° de son visage, micro hors champ.',
    ],
    cadrage: [
      'Plan poitrine centré pendant ses réactions.',
      'Au montage : la vidéo commentée en plein écran au début, puis de courts extraits entre ses réactions.',
    ],
    support: 'La vidéo à commenter, avec les passages minutés à reprendre (extraits courts uniquement).',
    chap: 'Lance l’extrait qui en parle, puis réagis : ce qui est juste, ce qui ne l’est pas, ce qu’il faut faire.',
  },
  vlog: {
    install: [
      'Téléphone ou caméra tenu à la main ou sur un mini-trépied, toujours à l’horizontale.',
      'Stabilisation activée, micro sans fil.',
      'Aucun document, écran ou dossier client lisible dans le champ.',
    ],
    cadrage: [
      'Plan rapproché quand Tiziana parle à la caméra.',
      'Plans d’ambiance de 5 à 10 secondes entre les prises de parole (bureau, déplacements, équipe).',
    ],
    support: 'La liste des moments réels de la journée à filmer, dans l’ordre des chapitres.',
    chap: 'Filme un moment réel qui l’illustre, puis explique face caméra ce qu’il montre.',
  },
  freestyle: {
    install: [
      'Caméra sur trépied, à l’horizontale, à hauteur des yeux, à 1,5–2 m de Tiziana.',
      'Lumière principale à 45° de son visage, fond du bureau rangé derrière elle.',
      'Micro-cravate ou micro hors champ.',
    ],
    cadrage: [
      'Plan poitrine, les yeux sur la ligne du tiers supérieur, un peu d’espace au-dessus de la tête.',
      'Tiziana regarde l’objectif, pas l’écran.',
    ],
    support: 'Une fiche avec les chapitres en mots-clés : pas de texte à lire.',
    chap: 'Explique en regardant l’objectif : l’idée, un exemple anonymisé, ce qu’il faut retenir.',
  },
}

const COMMUN = [
  'Format horizontal 16:9, en 4K ou en 1080p, même réglage du début à la fin.',
  'Téléphone ou caméra tourné à l’horizontale avant de lancer l’enregistrement.',
  'Mode avion, batterie chargée, assez de stockage.',
  'Test de 10 secondes, réécouté au casque, avant la vraie prise.',
]
const AVANT = [
  'Le fond du sujet est validé par un expert avant le tournage (réponse fiscale ou juridique).',
  'Les exemples sont anonymisés : aucun nom, montant ou pays qui permette de reconnaître un client.',
  'Le support du format est prêt (voir « À préparer »).',
]

function asText(it: Item, g: Guide, name: string) {
  const L: string[] = []
  L.push(`FICHE DE TOURNAGE · Horizontal 16:9 · YouTube`, `Sujet : ${it.q}`, `Format : ${name}`, '')
  L.push('RÉGLAGES', ...COMMUN.map((x) => `- ${x}`), '')
  L.push('INSTALLATION', ...g.install.map((x) => `- ${x}`), '')
  L.push('CADRAGE', ...g.cadrage.map((x) => `- ${x}`), '')
  L.push('À PRÉPARER', `- ${g.support}`, '')
  L.push('DÉROULÉ')
  L.push(`0. Accroche (30 premières secondes) : poser directement la question « ${it.q} » comme le problème du spectateur, puis annoncer ce qu’il saura à la fin.`)
  it.subs.forEach((s, i) => L.push(`${i + 1}. ${s} : ${g.chap}`))
  L.push(`${it.subs.length + 1}. Récap en trois phrases, puis l’appel à l’action de fin (voir Parcours & CTA).`, '')
  L.push('AVANT DE TOURNER', ...AVANT.map((x) => `- ${x}`), '')
  L.push('AU MONTAGE', '- Chapitres YouTube horodatés, avec les titres des chapitres ci-dessus.', '- Titre et miniature selon la charte YouTube Fynovates.')
  return L.join('\n')
}

export default function ShootGuide({ it, big }: { it: Item; big?: boolean }) {
  const [open, setOpen] = useState(false)
  const [copied, setCopied] = useState(false)
  const g = it.format ? GUIDES[it.format] : undefined
  const f = it.format ? FMT.get(it.format) : undefined
  if (!g || !f) return null

  const h = `text-[10.5px] font-semibold uppercase tracking-[.08em] text-ink-3`
  const li = (x: string) => (
    <li key={x} className="flex gap-2"><span className="mt-[7px] h-1 w-1 shrink-0 rounded-full bg-ink-3" />{x}</li>
  )

  return (
    <div className="mt-2" data-guide>
      <button
        type="button"
        data-guide-toggle
        onClick={() => setOpen(!open)}
        className={`inline-flex items-center gap-1.5 rounded-lg border border-[#0d082e]/20 bg-[#0d082e]/[0.04] font-medium text-[#0d082e] hover:bg-[#0d082e]/10 ${big ? 'px-3 py-2 text-[13px]' : 'px-2 py-1 text-[11.5px]'}`}
      >
        <Clapperboard size={big ? 14 : 12} />
        Fiche de tournage horizontale 16:9
        <ChevronDown size={big ? 14 : 12} className={`transition-transform ${open ? 'rotate-180' : ''}`} />
      </button>

      {open && (
        <div className={`mt-2 space-y-3 rounded-xl border border-line bg-white p-3 leading-snug text-ink-2 ${big ? 'text-[13px]' : 'text-[12.5px]'}`} data-guide-body>
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex flex-wrap items-center gap-1.5">
              <span className="rounded bg-[#0d082e] px-1.5 py-0.5 text-[10.5px] font-semibold text-white">16:9 · YouTube</span>
              <Link to={`/formats-tournage#${f.id}`} className="text-[11.5px] text-ink-2 underline underline-offset-2">{f.n} {f.name}</Link>
            </div>
            <button
              type="button"
              onClick={async () => {
                try {
                  await navigator.clipboard.writeText(asText(it, g, f.name))
                  setCopied(true)
                  setTimeout(() => setCopied(false), 1500)
                } catch {
                  /* presse-papiers indisponible */
                }
              }}
              className={`inline-flex items-center gap-1 rounded-md px-2 py-1 text-[11.5px] font-medium ${copied ? 'bg-emerald-600 text-white' : 'border border-line text-ink hover:bg-surface-2'}`}
            >
              {copied ? <Check size={12} /> : <Copy size={12} />}
              {copied ? 'Copiée' : 'Copier la fiche'}
            </button>
          </div>

          <div className="grid gap-3 md:grid-cols-2 [&>*]:min-w-0">
            <div><div className={h}>Réglages</div><ul className="mt-1 space-y-0.5">{COMMUN.map(li)}</ul></div>
            <div><div className={h}>Installation</div><ul className="mt-1 space-y-0.5">{g.install.map(li)}</ul></div>
            <div><div className={h}>Cadrage</div><ul className="mt-1 space-y-0.5">{g.cadrage.map(li)}</ul></div>
            <div><div className={h}>À préparer</div><ul className="mt-1 space-y-0.5">{li(g.support)}</ul></div>
          </div>

          <div>
            <div className={h}>Déroulé de la vidéo</div>
            <ol className="mt-1.5 space-y-1.5">
              <li className="flex gap-2">
                <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-[#6b1414] text-[10.5px] font-semibold text-white">0</span>
                <span><b className="text-ink">Accroche, 30 premières secondes.</b> Poser directement la question comme le problème du spectateur, puis annoncer ce qu’il saura à la fin. Pas de longue présentation.</span>
              </li>
              {it.subs.map((s, i) => (
                <li key={i} className="flex gap-2">
                  <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-[#0d082e] text-[10.5px] font-semibold text-white">{i + 1}</span>
                  <span><b className="text-ink">{s}.</b> {g.chap}</span>
                </li>
              ))}
              <li className="flex gap-2">
                <span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-[#123d2a] text-[10.5px] font-semibold text-white">{it.subs.length + 1}</span>
                <span><b className="text-ink">Fin.</b> Récap en trois phrases, puis l’appel à l’action de fin (voir <Link to="/journeys" className="underline underline-offset-2">Parcours & CTA</Link>).</span>
              </li>
            </ol>
          </div>

          <div className="grid gap-3 md:grid-cols-2 [&>*]:min-w-0">
            <div className="rounded-lg bg-amber-50 p-2.5 text-amber-950"><div className="text-[10.5px] font-semibold uppercase tracking-[.08em] text-amber-800">Avant de tourner</div><ul className="mt-1 space-y-0.5">{AVANT.map(li)}</ul></div>
            <div className="rounded-lg bg-surface-2 p-2.5"><div className={h}>Au montage</div><ul className="mt-1 space-y-0.5">{li('Chapitres YouTube horodatés, avec les titres des chapitres du déroulé.')}{li('Titre et miniature selon la charte YouTube Fynovates.')}</ul></div>
          </div>
        </div>
      )}
    </div>
  )
}
