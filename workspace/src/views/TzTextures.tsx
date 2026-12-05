import { Check, Copy } from 'lucide-react'
import { useMemo, useState, type CSSProperties } from 'react'
import { Section } from '../components/ui'
import TextureVote from '../components/TextureVote'
import { TEX, type Ink, type Tex } from './FynTextures'

/* DA D bleu satin & or (Tiziana) : le même travail de textures que pour Fynovates, appliqué à la palette de la DA D satin
   et à son feed (les 12 posts de la plaquette DA D bleu satin & or, variante satin nuit). Intégré à la page « DA D satin — toutes les couleurs ». */

const BASE = import.meta.env.BASE_URL
const tile = (i: number) => `${BASE}da-tz-satin-feed/tile-${String(i).padStart(2, '0')}.jpg`
const COLORS = [
  { n: 'Bleu nuit', h: '#061125' },
  { n: 'Bleu marine', h: '#1F2D4B' },
  { n: 'Bleu satin', h: '#1D2942' },
  { n: 'Bandeau', h: '#0E1220' },
  { n: 'Or rosé', h: '#E5B08A' },
  { n: 'Or du drapé', h: '#B1856A' },
  { n: 'Liseré', h: '#9F7F71' },
]
const IVORY: Ink = [240, 214, 192]
const DENIM: Ink = [6, 17, 37]
const K = 1.25

const lum = (hex: string) => {
  const n = parseInt(hex.slice(1), 16)
  return (0.299 * ((n >> 16) & 255) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255)) / 255
}
const onBg = (t: Tex, hex: string, k = K): CSSProperties => ({ background: `${t.layers(lum(hex) > 0.5 ? DENIM : IVORY, lum(hex) > 0.5 ? k * 0.9 : k * 1.1)},${hex}` })

function Overlay({ t, k = K }: { t: Tex; k?: number }) {
  const base: CSSProperties = { position: 'absolute', inset: 0, pointerEvents: 'none' }
  return (
    <>
      <span style={{ ...base, background: t.layers(IVORY, k), mixBlendMode: 'screen' }} />
      <span style={{ ...base, background: t.layers(DENIM, k * 0.8), mixBlendMode: 'multiply' }} />
    </>
  )
}

function Swatch({ c, t }: { c: (typeof COLORS)[number]; t: Tex }) {
  const [ok, setOk] = useState(false)
  return (
    <button
      type="button"
      title={`Copier ${c.h}`}
      onClick={async () => {
        try {
          await navigator.clipboard.writeText(c.h)
          setOk(true)
          setTimeout(() => setOk(false), 1200)
        } catch {
          /* clipboard unavailable */
        }
      }}
      className="relative flex aspect-square min-w-0 flex-col justify-between overflow-hidden rounded-lg border border-line p-2 text-left"
      style={{ ...onBg(t, c.h), color: lum(c.h) > 0.5 ? '#061125' : '#F0D6C0' }}
    >
      <span className="text-[10px] font-semibold">{c.n}</span>
      <span className="flex items-center justify-between font-mono text-[9.5px]">
        {c.h}
        {ok ? <Check size={11} /> : <Copy size={10} className="opacity-50" />}
      </span>
    </button>
  )
}

function Phone({ t, big = false }: { t: Tex; big?: boolean }) {
  return (
    <div className={`mx-auto overflow-hidden rounded-[28px] border-[6px] border-[#111] bg-white text-[#111] shadow-lg ${big ? 'max-w-[440px]' : 'max-w-[300px]'}`}>
      <div className="flex items-center justify-between px-3 pb-1 pt-2 text-[10px] font-semibold"><span>9:41</span><span>[identifiant]</span><span>•••</span></div>
      <div className="flex items-center gap-3 px-3 py-2">
        <span className="relative h-14 w-14 shrink-0 overflow-hidden rounded-full" style={{ isolation: 'isolate', boxShadow: '0 0 0 2px #fff, 0 0 0 4px #E5B08A' }}>
          <img src={`${BASE}da-palettes/avatar.jpg`} alt="" className="h-full w-full object-cover" />
          <Overlay t={t} />
        </span>
        <div className="grid flex-1 grid-cols-3 text-center text-[10px] leading-tight">
          <div><b className="block text-[12px]">12</b>publications</div>
          <div><b className="block text-[12px]">—</b>followers</div>
          <div><b className="block text-[12px]">—</b>suivi(e)s</div>
        </div>
      </div>
      <div className="px-3 text-[10.5px] leading-snug">
        <b>Tiziana Caci</b>
        <div>Fondatrice &amp; directrice de @fynovates</div>
      </div>
      <div className="flex gap-2.5 px-3 py-2.5">
        {[['À PROPOS', 1], ['CABINET', 4]].map(([h, i]) => (
          <div key={h} className="flex w-12 flex-col items-center gap-0.5 text-[8.5px]">
            <span className="h-12 w-12 rounded-full border border-[#ddd] p-[2px]">
              <span className="relative block h-full w-full overflow-hidden rounded-full" style={{ isolation: 'isolate' }}>
                <img src={tile(i as number)} alt="" className="h-full w-full object-cover" />
                <Overlay t={t} />
              </span>
            </span>
            <span className="truncate">{h === 'À PROPOS' ? 'À propos' : 'Mon cabinet'}</span>
          </div>
        ))}
      </div>
      <div className="grid grid-cols-3 border-t border-[#eee] text-center text-[9px] text-[#777]"><span className="border-b-2 border-[#111] py-1 text-[#111]">▦</span><span className="py-1">▷</span><span className="py-1">◎</span></div>
      <div className="grid grid-cols-3 gap-[2px] bg-white">
        {Array.from({ length: 12 }, (_, i) => (
          <div key={i} className="relative aspect-[3/4] overflow-hidden" style={{ isolation: 'isolate' }}>
            <img src={tile(i + 1)} alt="" loading="lazy" className="absolute inset-0 h-full w-full object-cover" />
            <Overlay t={t} />
          </div>
        ))}
      </div>
    </div>
  )
}

/* « logo » de Tiziana : il n’existe pas de logo ; on montre son nom en signature typographique (proposition) */
function NameCard({ t, n }: { t: Tex; n: number }) {
  const serif: CSSProperties = { fontFamily: '"Instrument Serif", Georgia, serif', lineHeight: 1 }
  return (
    <article className="overflow-hidden rounded-2xl border border-line bg-surface p-3">
      <div className="flex items-baseline justify-between gap-2">
        <div className="display text-[22px] leading-none">Proposition {n}</div>
        <span className="text-[10.5px] text-ink-3">{t.fam}</span>
      </div>
      <div className="pb-2 pt-1 text-[12.5px] font-semibold">Signature — {t.name}</div>
      <div className="flex aspect-[16/7] flex-col items-center justify-center rounded-lg" style={onBg(t, '#1F2D4B')}>
        <span style={{ ...serif, fontSize: 34, color: '#E5B08A' }}>Tiziana Caci</span>
        <span className="mt-1 whitespace-nowrap text-center text-[7px] tracking-[.22em] text-[#E5B08A]/80">FONDATRICE &amp; DIRECTRICE · FYNOVATES</span>
      </div>
      <div className="mt-2 grid grid-cols-3 gap-2">
        <div className="flex aspect-square items-center justify-center rounded-lg border border-line" style={onBg(t, '#E5B08A')}>
          <span style={{ ...serif, fontSize: 30, color: '#061125' }}>TC</span>
        </div>
        <div className="flex aspect-square items-center justify-center rounded-lg" style={onBg(t, '#061125')}>
          <span style={{ ...serif, fontSize: 30, color: '#E5B08A' }}>TC</span>
        </div>
        <div className="relative aspect-square overflow-hidden rounded-full" style={{ isolation: 'isolate' }}>
          <img src={`${BASE}da-palettes/avatar.jpg`} alt="" className="h-full w-full object-cover" />
          <Overlay t={t} />
        </div>
      </div>
      <div className="mt-2 flex aspect-[16/7] items-center justify-center rounded-lg" style={onBg(t, '#0E1220')}>
        <span style={{ ...serif, fontSize: 28, color: '#E5B08A' }}>Tiziana Caci</span>
      </div>
    </article>
  )
}

const PROPS = TEX.map((t, i) => ({ t, n: i + 1 }))
const FAMS = ['Tout', ...Array.from(new Set(TEX.map((t) => t.fam)))]

export default function TzTextureStudio() {
  const [fam, setFam] = useState('Tout')
  const [open, setOpen] = useState<(typeof PROPS)[number] | null>(null)
  const list = useMemo(() => PROPS.filter((p) => fam === 'Tout' || p.t.fam === fam), [fam])
  const chip = (on: boolean) => `rounded-full border px-3 py-1 text-[12px] ${on ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2 hover:text-ink'}`
  return (
    <div className="mt-10">
      <Section title={`Textures — ${TEX.length} propositions sur la DA D bleu satin & or`}>
        <p className="mb-3 max-w-[900px] text-[12.5px] leading-relaxed text-ink-2">
          Exactement le même travail que la page Fynovates — feed &amp; charte en textures : {TEX.length} textures, numérotées de 1 à {TEX.length}. Chaque numéro a sa charte (les 7 couleurs de la DA D bleu satin &amp; or), sa signature et son rendu sur le feed DA D (les 12 posts de la variante satin nuit) : la proposition 12 correspond partout à la même texture. Tiziana n’a pas de logo : la signature « Tiziana Caci » / « TC » est une proposition typographique. Les textures sont des propositions à valider.
        </p>
        <TextureVote board="tz" title="Vote — le meilleur branding Tiziana (DA D satin)" labels={TEX.map((t) => t.name)} />
        <div className="sticky top-0 z-10 -mx-1 mb-4 flex flex-wrap gap-1.5 bg-[var(--bg)] px-1 py-2">
          {FAMS.map((f) => (
            <button key={f} type="button" onClick={() => setFam(f)} className={chip(fam === f)}>{f}</button>
          ))}
        </div>
      </Section>

      <Section title="Charte DA D satin — les couleurs en textures" aside={<span className="text-[11.5px] text-ink-3">Clique sur une couleur pour copier son code</span>}>
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {list.map(({ t, n }) => (
            <div key={t.id} className="rounded-xl border border-line bg-surface p-3">
              <div className="flex items-baseline justify-between">
                <div className="text-[13px] font-semibold">Proposition {n} · {t.name}</div>
                <span className="text-[10.5px] text-ink-3">{t.fam}</span>
              </div>
              <p className="mb-2 text-[11.5px] text-ink-3">{t.desc}</p>
              <div className="grid grid-cols-4 gap-1.5">{COLORS.map((c) => <Swatch key={c.h} c={c} t={t} />)}</div>
            </div>
          ))}
        </div>
      </Section>

      <Section title="Signature Tiziana — déclinaisons en textures" aside={<span className="text-[11.5px] text-ink-3">Même numérotation</span>}>
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {list.map(({ t, n }) => <NameCard key={t.id} t={t} n={n} />)}
        </div>
      </Section>

      <Section title="Feed DA D satin — déclinaisons en textures" aside={<span className="text-[11.5px] text-ink-3">Même numérotation</span>}>
        <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-3">
          {list.map((p) => (
            <article key={p.n} className="overflow-hidden rounded-2xl border border-line bg-surface">
              <div className="flex items-baseline justify-between gap-3 px-4 pt-4">
                <div className="display text-[26px] leading-none">Proposition {p.n}</div>
                <span className="rounded-md bg-surface-2 px-2 py-0.5 text-[10.5px] text-ink-3">{p.t.fam}</span>
              </div>
              <div className="px-4 pt-1.5 text-[14px] font-semibold">Texture {p.n} · {p.t.name}</div>
              <p className="px-4 pt-1 text-[12px] text-ink-3">{p.t.desc}</p>
              <button type="button" onClick={() => setOpen(p)} className="mt-3 block w-full bg-surface-2 p-3" aria-label={`Agrandir la proposition ${p.n}`}>
                <Phone t={p.t} />
              </button>
            </article>
          ))}
        </div>
      </Section>

      {open && (
        <div className="fixed inset-0 z-50 flex items-start justify-center overflow-y-auto bg-black/70 p-4 md:p-10" onClick={() => setOpen(null)} role="dialog" aria-modal="true">
          <div className="w-full max-w-[1100px] rounded-2xl bg-surface p-5" onClick={(e) => e.stopPropagation()}>
            <div className="flex items-baseline justify-between gap-3">
              <div className="display text-[30px] leading-none">Proposition {open.n} — {open.t.name}</div>
              <button type="button" onClick={() => setOpen(null)} className="rounded-md border border-line px-3 py-1 text-[12px]">Fermer</button>
            </div>
            <div className="mt-4 grid gap-4 md:grid-cols-[1fr_1.2fr]">
              <Phone t={open.t} big />
              <div className="grid grid-cols-2 gap-3 self-start">
                {[1, 2, 7, 9].map((i) => (
                  <div key={i} className="relative aspect-[3/4] overflow-hidden rounded-lg" style={{ isolation: 'isolate' }}>
                    <img src={tile(i)} alt="" className="absolute inset-0 h-full w-full object-cover" />
                    <Overlay t={open.t} />
                  </div>
                ))}
                <div className="col-span-2 grid grid-cols-4 gap-1.5">{COLORS.map((c) => <Swatch key={c.h} c={c} t={open.t} />)}</div>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
