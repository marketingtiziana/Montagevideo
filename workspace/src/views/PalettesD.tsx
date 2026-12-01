import { Check, Copy } from 'lucide-react'
import { useMemo, useState } from 'react'
import { Page } from '../components/AppShell'
import { PageHeader, Section } from '../components/ui'
import palettes from '../lib/seed/palettesD.json'

/* DA D « bleu satin & or » : la même DA déclinée dans toutes les propositions de code couleur vues depuis le début.
   Visuels générés depuis brand-explorations/tiziana-da-propositions/document-source (render-allpal.cjs). */

interface Pal {
  n: number
  id: string
  src: string
  name: string
  desc: string
  texture: string
  swatches: { n: string; h: string }[]
}
const ALL = palettes as Pal[]
const BASE = import.meta.env.BASE_URL
const img = (id: string, f: string) => `${BASE}da-palettes/${id}/${f}`

const family = (src: string) =>
  src.startsWith('Images partagées') ? 'Nouvelles — images partagées'
  : src.startsWith('Palette photo') ? 'Palette photo (denim & beige peau)'
  : src.startsWith('DA Y') ? 'Premium affaires & médias'
  : src.startsWith('DA W') ? 'Dossier & point de contrôle'
  : src.includes('satin') ? 'Bleu satin & or (référence)'
  : src.includes('bleu Fynovates') ? 'Bleu Fynovates'
  : src.includes('beige') ? 'Beige'
  : src.includes('12 palettes') ? '12 palettes'
  : 'DA D d’origine'
const FAMILIES = ['Tout', ...Array.from(new Set(ALL.map((p) => family(p.src))))]

function contrast(hex: string) {
  const n = parseInt(hex.slice(1), 16)
  return (0.299 * ((n >> 16) & 255) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255)) / 255 > 0.6 ? '#17171a' : '#ffffff'
}

function Chip({ n, h }: { n: string; h: string }) {
  const [ok, setOk] = useState(false)
  return (
    <button
      type="button"
      title={`Copier ${h}`}
      onClick={async () => {
        try {
          await navigator.clipboard.writeText(h)
          setOk(true)
          setTimeout(() => setOk(false), 1200)
        } catch {
          /* clipboard unavailable */
        }
      }}
      className="flex min-w-0 flex-1 flex-col overflow-hidden rounded-lg border border-line text-left"
    >
      <span className="flex h-12 items-end justify-end p-1.5" style={{ background: h, color: contrast(h) }}>
        {ok ? <Check size={12} /> : <Copy size={11} className="opacity-50" />}
      </span>
      <span className="truncate px-1.5 pt-1 text-[10.5px] font-medium">{n}</span>
      <span className="px-1.5 pb-1 font-mono text-[10px] text-ink-3">{h}</span>
    </button>
  )
}

function Card({ p, onOpen }: { p: Pal; onOpen: () => void }) {
  return (
    <article id={p.id} className="overflow-hidden rounded-2xl border border-line bg-surface">
      <div className="flex items-baseline justify-between gap-3 px-4 pt-4">
        <div className="display text-[26px] leading-none">Proposition {p.n}</div>
        <span className="rounded-md bg-surface-2 px-2 py-0.5 text-[10.5px] text-ink-3">{family(p.src)}</span>
      </div>
      <div className="px-4 pt-1.5 text-[14px] font-semibold">{p.name}</div>
      <p className="px-4 pt-1 text-[12px] leading-relaxed text-ink-3">{p.desc}</p>
      <div className="flex gap-1.5 px-4 pt-3">{p.swatches.map((s) => <Chip key={s.n + s.h} {...s} />)}</div>
      <button type="button" onClick={onOpen} className="mt-3 block w-full bg-surface-2 p-3" aria-label={`Voir la proposition ${p.n} en grand`}>
        <img src={img(p.id, 'board.jpg')} alt={`Feed DA D — proposition ${p.n}`} loading="lazy" className="mx-auto w-full rounded-md" />
      </button>
      <div className="px-4 py-2 text-[10.5px] text-ink-3">Source : {p.src}{p.texture !== 'satin' ? ` · fond ${p.texture === 'pinstripe' ? 'rayé' : 'filets diagonaux'}` : ' · fond satin'}</div>
    </article>
  )
}

export default function PalettesD() {
  const [fam, setFam] = useState('Tout')
  const [open, setOpen] = useState<Pal | null>(null)
  const list = useMemo(() => ALL.filter((p) => fam === 'Tout' || family(p.src) === fam), [fam])
  return (
    <Page wide>
      <PageHeader
        eyebrow="Direction artistique · Tiziana"
        title="DA D bleu satin & or — toutes les propositions de couleurs"
        description={
          <>
            La mise en page de la DA D « bleu satin & or » (fond satin, mots géants, liseré du cadre) reste la même ; seules les couleurs changent. Les {ALL.length} propositions reprennent tous les codes couleur vus depuis le début, plus ceux relevés sur les images partagées le 1er décembre (bannières satin or rose, bannières rayées, site Fynovates, portrait studio). Clique sur une couleur pour copier son code, sur un feed pour l’agrandir.
          </>
        }
      />
      <div className="mb-6 flex flex-wrap gap-1.5">
        {FAMILIES.map((f) => (
          <button key={f} type="button" onClick={() => setFam(f)} className={`rounded-full border px-3 py-1 text-[12px] ${fam === f ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2 hover:text-ink'}`}>
            {f}
            {f !== 'Tout' && <span className="ml-1 text-ink-3">{ALL.filter((p) => family(p.src) === f).length}</span>}
          </button>
        ))}
      </div>
      <Section title={`${list.length} proposition${list.length > 1 ? 's' : ''}`} aside={<span className="text-[11.5px] text-ink-3">Proposition 1 → {ALL.length}</span>}>
        <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-3">
          {list.map((p) => <Card key={p.id} p={p} onOpen={() => setOpen(p)} />)}
        </div>
      </Section>
      {open && (
        <div className="fixed inset-0 z-50 flex items-start justify-center overflow-y-auto bg-black/70 p-4 md:p-10" onClick={() => setOpen(null)} role="dialog" aria-modal="true">
          <div className="w-full max-w-[1100px] rounded-2xl bg-surface p-5" onClick={(e) => e.stopPropagation()}>
            <div className="flex items-baseline justify-between gap-3">
              <div>
                <div className="display text-[30px] leading-none">Proposition {open.n} — {open.name}</div>
                <p className="mt-1.5 text-[12.5px] text-ink-3">{open.desc} Source : {open.src}.</p>
              </div>
              <button type="button" onClick={() => setOpen(null)} className="rounded-md border border-line px-3 py-1 text-[12px]">Fermer</button>
            </div>
            <div className="mt-4 grid gap-4 md:grid-cols-[1fr_1.3fr]">
              <img src={img(open.id, 'board.jpg')} alt="" className="w-full rounded-lg" />
              <div className="grid grid-cols-2 gap-3 self-start">
                {['post-01.jpg', 'post-02.jpg', 'post-07.jpg', 'post-09.jpg'].map((f) => <img key={f} src={img(open.id, f)} alt="" loading="lazy" className="w-full rounded-lg" />)}
                <div className="col-span-2 flex gap-1.5">{open.swatches.map((s) => <Chip key={s.n + s.h} {...s} />)}</div>
              </div>
            </div>
          </div>
        </div>
      )}
    </Page>
  )
}
