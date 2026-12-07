import { Check, Copy } from 'lucide-react'
import { useMemo, useState, type CSSProperties, type ReactNode } from 'react'
import { Page } from '../components/AppShell'
import { PageHeader, Section } from '../components/ui'
import palettes from '../lib/seed/palettesD.json'
import { VoteBar, VoteButton, VoteProvider } from '../components/TextureVote'
import { TEX, type Ink, type Tex } from './FynTextures'

/* DA D « bleu satin & or » : la même DA déclinée dans toutes les propositions de code couleur vues depuis le début.
   Visuels générés depuis brand-explorations/tiziana-da-propositions/document-source (render-allpal.cjs). */

export interface Pal {
  fam?: string
  tone?: string
  n: number
  id: string
  src: string
  name: string
  desc: string
  texture: string
  swatches: { n: string; h: string }[]
}
const BASE = import.meta.env.BASE_URL
interface Profile { handle: string; name: string; bio: string[]; avatar: 'tiziana' | 'fynovates'; hl: string[] }
interface Cfg { all: Pal[]; dir: string; family: (p: Pal) => string; profile: Profile; eyebrow: string; title: string; description: ReactNode; note: (p: Pal) => string }

const tzFamily = (src: string) =>
  src.startsWith('Images partagées') ? 'Nouvelles — images partagées'
  : src.startsWith('Palette photo') ? 'Palette photo (denim & beige peau)'
  : src.startsWith('DA Y') ? 'Premium affaires & médias'
  : src.startsWith('DA W') ? 'Dossier & point de contrôle'
  : src.includes('satin') ? 'Bleu satin & or (référence)'
  : src.includes('bleu Fynovates') ? 'Bleu Fynovates'
  : src.includes('beige') ? 'Beige'
  : src.includes('12 palettes') ? '12 palettes'
  : 'DA D d’origine'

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


/* encres de texture tirées du code couleur : la teinte la plus claire (sur les zones sombres) et la plus foncée (sur les zones claires) */
const rgb = (h: string): Ink => { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255] }
const L = (c: Ink) => (0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]) / 255
function inks(p: Pal): [Ink, Ink] {
  const cs = p.swatches.map((s) => rgb(s.h)).sort((a, b) => L(a) - L(b))
  return [cs[cs.length - 1], cs[0]]
}
function TexOverlay({ t, p, k = 1.25 }: { t: Tex; p: Pal; k?: number }) {
  const [light, dark] = inks(p)
  const base: CSSProperties = { position: 'absolute', inset: 0, pointerEvents: 'none' }
  return (
    <>
      <span style={{ ...base, background: t.layers(light, k), mixBlendMode: 'screen' }} />
      <span style={{ ...base, background: t.layers(dark, k * 0.8), mixBlendMode: 'multiply' }} />
    </>
  )
}

/* Aperçu « profil Instagram » sur téléphone : en-tête, bio, stories à la une, grille des 12 posts. */
function Phone({ p, big = false, c, tex, small = false }: { p: Pal; big?: boolean; c: Cfg; tex?: Tex; small?: boolean }) {
  const img = (id: string, f: string) => `${BASE}${c.dir}/${id}/${f}`
  const hl = p.swatches.slice(0, 4)
  return (
    <div className={`mx-auto overflow-hidden rounded-[28px] border-[6px] border-[#111] bg-white text-[#111] shadow-lg ${big ? 'max-w-[420px]' : small ? 'max-w-[240px]' : 'max-w-[300px]'}`}>
      <div className="flex items-center justify-between px-3 pb-1 pt-2 text-[10px] font-semibold"><span>9:41</span><span>{c.profile.handle}</span><span>•••</span></div>
      <div className="flex items-center gap-3 px-3 py-2">
        {c.profile.avatar === 'tiziana' ? (
          <img src={`${BASE}da-palettes/avatar.jpg`} alt="" className="h-14 w-14 rounded-full object-cover" style={{ boxShadow: `0 0 0 2px #fff, 0 0 0 4px ${p.swatches[p.swatches.length - 1].h}` }} />
        ) : (
          <span className="flex h-14 w-14 shrink-0 items-center justify-center rounded-full bg-[#0D082E] p-2" style={{ boxShadow: '0 0 0 2px #fff, 0 0 0 4px #E7E4DD' }}>
            <img src={`${BASE}brand/fynovates-logo-white.svg`} alt="FYNOVATES" className="w-full" />
          </span>
        )}
        <div className={`grid flex-1 grid-cols-3 text-center leading-tight ${small ? 'text-[7.5px]' : 'text-[10px]'}`}>
          <div><b className="block text-[12px]">12</b>publications</div>
          <div><b className="block text-[12px]">—</b>followers</div>
          <div><b className="block text-[12px]">—</b>suivi(e)s</div>
        </div>
      </div>
      <div className="px-3 text-[10.5px] leading-snug">
        <b>{c.profile.name}</b>
        {c.profile.bio.map((b, i) => <div key={i} className={i ? 'text-[#555]' : ''}>{b}</div>)}
      </div>
      <div className="flex gap-2.5 px-3 py-2.5">
        {hl.map((s, i) => (
          <div key={i} className="flex w-11 flex-col items-center gap-0.5 text-[8.5px]">
            <span className="h-11 w-11 rounded-full border border-[#ddd] p-[2px]"><span className="block h-full w-full rounded-full" style={{ background: s.h }} /></span>
            <span className="truncate">{c.profile.hl[i]}</span>
          </div>
        ))}
      </div>
      <div className="grid grid-cols-3 border-t border-[#eee] text-center text-[9px] text-[#777]"><span className="border-b-2 border-[#111] py-1 text-[#111]">▦</span><span className="py-1">▷</span><span className="py-1">◎</span></div>
      <div className="relative" style={{ isolation: 'isolate' }}>
        <img src={img(p.id, 'board.jpg')} alt={`Feed Instagram — proposition ${p.n}`} loading="lazy" className="block w-full" />
        {tex && <TexOverlay t={tex} p={p} />}
      </div>
    </div>
  )
}

function Card({ p, onOpen, c, onTex }: { p: Pal; onOpen: () => void; c: Cfg; onTex?: () => void }) {
  const [ti, setTi] = useState(0)
  const t = ti ? TEX[ti - 1] : undefined
  return (
    <article id={p.id} className="overflow-hidden rounded-2xl border border-line bg-surface">
      <div className="flex items-baseline justify-between gap-3 px-4 pt-4">
        <div className="display text-[26px] leading-none">Proposition {p.n}</div>
        <span className="rounded-md bg-surface-2 px-2 py-0.5 text-[10.5px] text-ink-3">{c.family(p)}</span>
      </div>
      <div className="px-4 pt-1.5 text-[14px] font-semibold">{p.name}</div>
      <p className="px-4 pt-1 text-[12px] leading-relaxed text-ink-3">{p.desc}</p>
      <div className="flex gap-1.5 px-4 pt-3">{p.swatches.map((s) => <Chip key={s.n + s.h} {...s} />)}</div>
      {onTex && (
        <div className="flex items-center gap-1.5 px-4 pt-3">
          <button type="button" onClick={() => setTi((v) => (v + TEX.length) % (TEX.length + 1))} aria-label="Texture précédente" className="rounded-lg border border-line px-2.5 py-1.5 text-[13px]">‹</button>
          <select value={ti} onChange={(e) => setTi(Number(e.target.value))} className="min-w-0 flex-1 rounded-lg border border-line bg-surface-2 px-2 py-1.5 text-[12.5px]">
            <option value={0}>Sans texture</option>
            {TEX.map((x, i) => <option key={x.id} value={i + 1}>Texture {i + 1} · {x.name}</option>)}
          </select>
          <button type="button" onClick={() => setTi((v) => (v + 1) % (TEX.length + 1))} aria-label="Texture suivante" className="rounded-lg border border-line px-2.5 py-1.5 text-[13px]">›</button>
        </div>
      )}
      <button type="button" onClick={onOpen} className="mt-3 block w-full bg-surface-2 p-3" aria-label={`Voir la proposition ${p.n} en grand`}>
        <Phone p={p} c={c} tex={t} />
      </button>
      {onTex && (
        <div className="px-4 pt-3">
          <button type="button" onClick={onTex} className="w-full rounded-lg bg-ink px-3 py-2 text-[12.5px] font-semibold text-surface">Comparer les {TEX.length} textures côte à côte</button>
        </div>
      )}
      {onTex && (
        <div className="px-4 pt-3">
          <VoteButton value={p.n * 100 + ti} text={ti ? `Voter : couleur ${p.n} + texture ${ti}` : `Voter : couleur ${p.n} sans texture`} />
        </div>
      )}
      <div className="px-4 py-2 text-[10.5px] text-ink-3">{c.note(p)}</div>
    </article>
  )
}

function Gallery({ c }: { c: Cfg }) {
  const ALL = c.all
  const FAMILIES = ['Tout', ...Array.from(new Set(ALL.map(c.family)))]
  const img = (id: string, f: string) => `${BASE}${c.dir}/${id}/${f}`
  const [fam, setFam] = useState('Tout')
  const [open, setOpen] = useState<Pal | null>(null)
  const [texOf, setTexOf] = useState<Pal | null>(null)
  const isTZ = c.dir === 'da-palettes'
  const list = useMemo(() => ALL.filter((p) => fam === 'Tout' || c.family(p) === fam), [fam, ALL, c])
  const label = (v: number) => {
    const col = Math.floor(v / 100)
    const t = v % 100
    return `Couleur ${col} · ${ALL[col - 1]?.name ?? ''} — ${t ? `texture ${t} · ${TEX[t - 1]?.name ?? ''}` : 'sans texture'}`
  }
  return (
    <VoteProvider board="tz" label={label}>
    <Page wide>
      <PageHeader eyebrow={c.eyebrow} title={c.title} description={c.description} />
      {isTZ && (
        <VoteBar title="Vote — le meilleur branding Tiziana (code couleur + texture)" />
      )}
      <div className="mb-6 flex flex-wrap gap-1.5">
        {FAMILIES.map((f) => (
          <button key={f} type="button" onClick={() => setFam(f)} className={`rounded-full border px-3 py-1 text-[12px] ${fam === f ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2 hover:text-ink'}`}>
            {f}
            {f !== 'Tout' && <span className="ml-1 text-ink-3">{ALL.filter((p) => c.family(p) === f).length}</span>}
          </button>
        ))}
      </div>
      <Section title={`${list.length} proposition${list.length > 1 ? 's' : ''}`} aside={<span className="text-[11.5px] text-ink-3">Proposition 1 → {ALL.length}</span>}>
        <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-3">
          {list.map((p) => <Card key={p.id} p={p} c={c} onOpen={() => setOpen(p)} onTex={isTZ ? () => setTexOf(p) : undefined} />)}
        </div>
      </Section>
      {texOf && (
        <div className="fixed inset-0 z-50 overflow-y-auto bg-black/70 p-4 md:p-8" onClick={() => setTexOf(null)} role="dialog" aria-modal="true">
          <div className="mx-auto w-full max-w-[1400px] rounded-2xl bg-surface p-5" onClick={(e) => e.stopPropagation()}>
            <div className="sticky top-0 z-10 -mx-5 -mt-5 mb-4 flex flex-wrap items-center justify-between gap-3 rounded-t-2xl border-b border-line bg-surface px-5 py-3">
              <div>
                <div className="display text-[28px] leading-none">Couleur {texOf.n} — {texOf.name} : les {TEX.length} textures</div>
                <p className="mt-1 text-[12px] text-ink-3">Même code couleur, même feed : seule la texture change. Pour voter, choisis « Couleur {texOf.n} » puis le numéro de texture dans le vote en haut de page.</p>
              </div>
              <div className="flex items-center gap-2">
                <div className="flex gap-1">{texOf.swatches.map((s) => <span key={s.n + s.h} title={`${s.n} ${s.h}`} className="h-6 w-6 rounded border border-line" style={{ background: s.h }} />)}</div>
                <button type="button" onClick={() => setTexOf(null)} className="rounded-md border border-line px-3 py-1 text-[12px]">Fermer</button>
              </div>
            </div>
            <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5">
              <div className="rounded-xl border-2 border-ink bg-surface-2 p-2">
                <div className="px-1 pb-2 text-[12.5px] font-semibold">Sans texture <span className="font-normal text-ink-3">(référence)</span></div>
                <Phone p={texOf} c={c} small />
              </div>
              {TEX.map((t, i) => (
                <div key={t.id} className="rounded-xl border border-line bg-surface-2 p-2">
                  <div className="px-1 pb-2 text-[12.5px] font-semibold">Texture {i + 1} · {t.name}</div>
                  <Phone p={texOf} c={c} tex={t} small />
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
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
              <Phone p={open} big c={c} />
              <div className="grid grid-cols-2 gap-3 self-start">
                {['post-01.jpg', 'post-02.jpg', 'post-07.jpg', 'post-09.jpg'].map((f) => <img key={f} src={img(open.id, f)} alt="" loading="lazy" className="w-full rounded-lg" />)}
                <div className="col-span-2 flex gap-1.5">{open.swatches.map((s) => <Chip key={s.n + s.h} {...s} />)}</div>
              </div>
            </div>
          </div>
        </div>
      )}
    </Page>
    </VoteProvider>
  )
}

const TZ: Cfg = {
  all: palettes as Pal[],
  dir: 'da-palettes',
  family: (p) => tzFamily(p.src),
  profile: { handle: 'tiziana.caci', name: 'Tiziana Caci', bio: ['Fondatrice & directrice de @fynovates', 'The reality behind business.'], avatar: 'tiziana', hl: ['À propos', 'Méthode', 'Cabinet', 'Actus'] },
  eyebrow: 'Direction artistique · Tiziana',
  title: 'Branding',
  description: (
    <>
      La mise en page de la DA D « bleu satin & or » (fond satin, mots géants, liseré du cadre) reste la même ; seules les couleurs changent. Les {(palettes as Pal[]).length} propositions reprennent tous les codes couleur vus depuis le début, plus ceux relevés sur les images partagées le 1er décembre (bannières satin or rose, bannières rayées, site Fynovates, portrait studio). Chaque proposition est montrée comme un vrai profil Instagram sur téléphone. Clique sur une couleur pour copier son code, sur un feed pour l’agrandir. Chaque feed s’affiche d’abord sans texture ; le sélecteur de chaque carte applique l’une des 40 textures au même feed, dans le même code couleur, et « Comparer les 40 textures » les montre toutes côte à côte.
    </>
  ),
  note: (p) => `Source : ${p.src}${p.texture !== 'satin' ? ` · fond ${p.texture === 'pinstripe' ? 'rayé' : 'filets diagonaux'}` : ' · fond satin'}`,
}

export default function PalettesD() {
  return <Gallery c={TZ} />
}
