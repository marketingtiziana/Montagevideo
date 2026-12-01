import { Check, Copy } from 'lucide-react'
import { useMemo, useState, type CSSProperties } from 'react'
import { Link } from 'react-router-dom'
import { Page } from '../components/AppShell'
import { PageHeader, Section } from '../components/ui'

/* Fynovates : le feed Instagram existant (maquette IMG-003, espace Instagram Fynovates) décliné en textures,
   et la charte (mêmes couleurs) proposée en plusieurs textures. Textures générées en CSS (bruit SVG en data URI). */

const BASE = import.meta.env.BASE_URL
const tile = (i: number) => `${BASE}da-fyn-feed/tile-${String(i).padStart(2, '0')}.jpg`

const COLORS = [
  { n: 'Bleu nuit', h: '#0D082E', note: 'officiel' },
  { n: 'Quasi-noir', h: '#0F0A13', note: 'officiel' },
  { n: 'Blanc', h: '#FFFFFF', note: 'officiel' },
  { n: 'Gris perle', h: '#F1F1F3', note: 'relevé, à valider' },
  { n: 'Beige', h: '#E7E4DD', note: 'relevé, à valider' },
]

/* ---------- générateur de textures ---------- */
type Ink = [number, number, number]
const WHITE: Ink = [255, 255, 255]
const NAVY: Ink = [13, 8, 46]
const rgba = (c: Ink, a: number) => `rgba(${c[0]},${c[1]},${c[2]},${a})`
const noise = (fr: string | number, oct: number, a: number, c: Ink, type = 'fractalNoise') => {
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600"><filter id="n"><feTurbulence type="${type}" baseFrequency="${fr}" numOctaves="${oct}" seed="7" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 ${c[0] / 255} 0 0 0 0 ${c[1] / 255} 0 0 0 0 ${c[2] / 255} ${a} 0 0 0 0"/></filter><rect width="100%" height="100%" filter="url(#n)"/></svg>`
  return `url("data:image/svg+xml,${encodeURIComponent(svg)}")`
}
/* chaque texture renvoie une liste de calques CSS pour une encre (claire ou foncée) et une intensité k */
interface Tex { id: string; name: string; fam: string; desc: string; layers: (c: Ink, k: number) => string }
const TEX: Tex[] = [
  { id: 'satin', name: 'Satin', fam: 'Tissus', desc: 'Plis lumineux en diagonale, comme la DA bleu satin.', layers: (c, k) => `linear-gradient(118deg,${rgba(c, 0)} 26%,${rgba(c, 0.16 * k)} 42%,${rgba(c, 0)} 56%),linear-gradient(64deg,${rgba(c, 0)} 48%,${rgba(c, 0.1 * k)} 68%,${rgba(c, 0)} 84%)` },
  { id: 'velours', name: 'Velours', fam: 'Tissus', desc: 'Côtes verticales douces.', layers: (c, k) => `repeating-linear-gradient(90deg,${rgba(c, 0)} 0 30px,${rgba(c, 0.09 * k)} 52px,${rgba(c, 0)} 80px),${noise(0.9, 2, 0.08 * k, c)}` },
  { id: 'rayure', name: 'Rayure tennis', fam: 'Tissus', desc: 'Fines rayures de costume.', layers: (c, k) => `repeating-linear-gradient(90deg,${rgba(c, 0)} 0 16px,${rgba(c, 0.12 * k)} 16px 17px)` },
  { id: 'lin', name: 'Lin', fam: 'Tissus', desc: 'Trame de lin fine.', layers: (c, k) => `repeating-linear-gradient(0deg,${rgba(c, 0.07 * k)} 0 1px,transparent 1px 4px),repeating-linear-gradient(90deg,${rgba(c, 0.06 * k)} 0 1px,transparent 1px 5px),${noise(0.6, 2, 0.08 * k, c)}` },
  { id: 'denim', name: 'Denim', fam: 'Tissus', desc: 'Sergé diagonal.', layers: (c, k) => `repeating-linear-gradient(45deg,${rgba(c, 0.1 * k)} 0 2px,transparent 2px 6px),${noise(1.1, 2, 0.1 * k, c)}` },
  { id: 'cuir', name: 'Cuir grainé', fam: 'Matières', desc: 'Grain de cuir serré, maroquinerie.', layers: (c, k) => `${noise(0.85, 3, 0.35 * k, c)},${noise(0.18, 2, 0.12 * k, c)}` },
  { id: 'papier', name: 'Papier coton', fam: 'Matières', desc: 'Fibre de papier épais.', layers: (c, k) => `${noise(0.75, 2, 0.16 * k, c)},${noise(0.035, 3, 0.12 * k, c)}` },
  { id: 'grain', name: 'Grain photo', fam: 'Matières', desc: 'Grain argentique fin.', layers: (c, k) => noise(1.6, 1, 0.28 * k, c) },
  { id: 'marbre', name: 'Marbre', fam: 'Minéraux', desc: 'Veines de marbre.', layers: (c, k) => `${noise('0.004 0.012', 5, 0.4 * k, c, 'turbulence')},${noise(0.5, 2, 0.05 * k, c)}` },
  { id: 'travertin', name: 'Travertin', fam: 'Minéraux', desc: 'Strates horizontales de pierre.', layers: (c, k) => `repeating-linear-gradient(178deg,${rgba(c, 0)} 0 14px,${rgba(c, 0.1 * k)} 15px,${rgba(c, 0)} 19px),${noise(0.45, 4, 0.16 * k, c)}` },
  { id: 'platre', name: 'Plâtre', fam: 'Minéraux', desc: 'Enduit mat irrégulier.', layers: (c, k) => `${noise(0.012, 5, 0.3 * k, c)},${noise(0.6, 2, 0.08 * k, c)}` },
  { id: 'beton', name: 'Béton', fam: 'Minéraux', desc: 'Béton brut contemporain.', layers: (c, k) => `${noise(0.5, 3, 0.28 * k, c)},${noise(0.05, 4, 0.14 * k, c)}` },
  { id: 'metal', name: 'Métal brossé', fam: 'Métal & laque', desc: 'Aluminium brossé avec reflet.', layers: (c, k) => `repeating-linear-gradient(90deg,${rgba(c, 0.07 * k)} 0 1px,transparent 1px 3px),${noise('0.002 0.8', 2, 0.2 * k, c)},linear-gradient(100deg,${rgba(c, 0)} 30%,${rgba(c, 0.12 * k)} 48%,${rgba(c, 0)} 62%)` },
  { id: 'laque', name: 'Laque', fam: 'Métal & laque', desc: 'Surface laquée à double reflet.', layers: (c, k) => `linear-gradient(165deg,${rgba(c, 0)} 18%,${rgba(c, 0.2 * k)} 30%,${rgba(c, 0)} 42%),linear-gradient(165deg,${rgba(c, 0)} 60%,${rgba(c, 0.09 * k)} 68%,${rgba(c, 0)} 76%)` },
  { id: 'carbone', name: 'Tissage carbone', fam: 'Métal & laque', desc: 'Tissage croisé.', layers: (c, k) => `repeating-linear-gradient(45deg,${rgba(c, 0.09 * k)} 0 4px,transparent 4px 8px),repeating-linear-gradient(-45deg,${rgba(c, 0.07 * k)} 0 4px,transparent 4px 8px)` },
  { id: 'guilloche', name: 'Guilloché', fam: 'Motifs', desc: 'Cercles concentriques façon billet de banque.', layers: (c, k) => `repeating-radial-gradient(circle at 0% 100%,${rgba(c, 0)} 0 9px,${rgba(c, 0.12 * k)} 9px 10px),repeating-radial-gradient(circle at 100% 100%,${rgba(c, 0)} 0 9px,${rgba(c, 0.09 * k)} 9px 10px)` },
  { id: 'filets', name: 'Filets diagonaux', fam: 'Motifs', desc: 'Deux filets fins en biais.', layers: (c, k) => `linear-gradient(135deg,transparent 0 12%,${rgba(c, 0.5 * k)} 12% 12.4%,transparent 12.4%),linear-gradient(135deg,transparent 0 86%,${rgba(c, 0.5 * k)} 86% 86.4%,transparent 86.4%)` },
  { id: 'grille', name: 'Grille fine', fam: 'Motifs', desc: 'Quadrillage discret, méthode et structure.', layers: (c, k) => `linear-gradient(${rgba(c, 0.1 * k)} 1px,transparent 1px) 0 0/36px 36px,linear-gradient(90deg,${rgba(c, 0.1 * k)} 1px,transparent 1px) 0 0/36px 36px` },
  { id: 'trame', name: 'Trame de points', fam: 'Motifs', desc: 'Trame d’impression, presse.', layers: (c, k) => `radial-gradient(${rgba(c, 0.14 * k)} 28%,transparent 32%) 0 0/9px 9px` },
  { id: 'artdeco', name: 'Rayons art déco', fam: 'Motifs', desc: 'Éventail de rayons fins.', layers: (c, k) => `repeating-conic-gradient(from -90deg at 50% 110%,${rgba(c, 0.08 * k)} 0 2deg,${rgba(c, 0)} 2deg 7deg)` },
]
const LEVELS = [
  { id: 'subtil', name: 'subtil', k: 0.7 },
  { id: 'marque', name: 'marqué', k: 1.5 },
]

/* calques sur une image : encre claire en « screen » (fonds bleu nuit), encre foncée en « multiply » (fonds blancs) */
function Overlay({ t, k }: { t: Tex; k: number }) {
  const base: CSSProperties = { position: 'absolute', inset: 0, pointerEvents: 'none' }
  return (
    <>
      <span style={{ ...base, background: t.layers(WHITE, k), mixBlendMode: 'screen' }} />
      <span style={{ ...base, background: t.layers(NAVY, k * 0.8), mixBlendMode: 'multiply' }} />
    </>
  )
}

function contrast(hex: string) {
  const n = parseInt(hex.slice(1), 16)
  return (0.299 * ((n >> 16) & 255) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255)) / 255 > 0.6 ? '#0D082E' : '#ffffff'
}

/* échantillon de charte : couleur pleine + texture dans l’encre adaptée */
function Swatch({ c, t, k }: { c: (typeof COLORS)[number]; t: Tex; k: number }) {
  const [ok, setOk] = useState(false)
  const light = contrast(c.h) === '#0D082E'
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
      className="relative flex aspect-[3/4] min-w-0 flex-1 flex-col justify-between overflow-hidden rounded-lg border border-line p-2 text-left"
      style={{ background: `${t.layers(light ? NAVY : WHITE, k * (light ? 0.9 : 1.2))},${c.h}`, color: contrast(c.h) }}
    >
      <span className="text-[10px] font-semibold">{c.n}</span>
      <span className="flex items-center justify-between font-mono text-[9.5px]">
        {c.h}
        {ok ? <Check size={11} /> : <Copy size={10} className="opacity-50" />}
      </span>
    </button>
  )
}

function Phone({ t, k, big = false }: { t: Tex; k: number; big?: boolean }) {
  const hl = ['FISCALITÉ', 'BANQUE', 'RÉSIDENCE', 'STRUCTURE']
  return (
    <div className={`mx-auto overflow-hidden rounded-[28px] border-[6px] border-[#111] bg-white text-[#111] shadow-lg ${big ? 'max-w-[440px]' : 'max-w-[300px]'}`}>
      <div className="flex items-center justify-between px-3 pb-1 pt-2 text-[10px] font-semibold"><span>9:41</span><span>fynovates</span><span>•••</span></div>
      <div className="flex items-center gap-3 px-3 py-2">
        <span className="relative flex h-14 w-14 shrink-0 items-center justify-center overflow-hidden rounded-full bg-[#0D082E] p-2.5">
          <Overlay t={t} k={k} />
          <img src={`${BASE}brand/fynovates-logo-white.svg`} alt="FYNOVATES" className="relative w-full" />
        </span>
        <div className="grid flex-1 grid-cols-3 text-center text-[10px] leading-tight">
          <div><b className="block text-[12px]">—</b>publications</div>
          <div><b className="block text-[12px]">—</b>followers</div>
          <div><b className="block text-[12px]">—</b>suivi(e)s</div>
        </div>
      </div>
      <div className="px-3 text-[10.5px] leading-snug">
        <b>FYNOVATES</b>
        <div className="text-[#777]">Service de conseil</div>
        <div>Cabinet de conseil fiscal &amp; structuration internationale.</div>
        <div>Fiscalité · Comptabilité · Banque · Résidence</div>
      </div>
      <div className="flex gap-2.5 px-3 py-2.5">
        {hl.map((h) => (
          <div key={h} className="flex w-12 flex-col items-center gap-0.5 text-[8.5px]">
            <span className="h-12 w-12 rounded-full border border-[#ddd] p-[2px]">
              <span className="relative flex h-full w-full items-center justify-center overflow-hidden rounded-full bg-[#0D082E] text-[5.5px] font-semibold tracking-[.12em] text-white">
                <Overlay t={t} k={k} />
                <span className="relative">{h}</span>
              </span>
            </span>
            <span className="truncate">{h.charAt(0) + h.slice(1).toLowerCase()}</span>
          </div>
        ))}
      </div>
      <div className="grid grid-cols-3 border-t border-[#eee] text-center text-[9px] text-[#777]"><span className="border-b-2 border-[#111] py-1 text-[#111]">Publications</span><span className="py-1">Reels</span><span className="py-1">Identifié(e)</span></div>
      <div className="grid grid-cols-3 gap-[2px] bg-white">
        {Array.from({ length: 12 }, (_, i) => (
          <div key={i} className="relative aspect-[3/4] overflow-hidden" style={{ isolation: 'isolate' }}>
            <img src={tile(i + 1)} alt="" loading="lazy" className="absolute inset-0 h-full w-full object-cover" />
            <Overlay t={t} k={k} />
          </div>
        ))}
      </div>
    </div>
  )
}

interface Prop { n: number; t: Tex; lv: (typeof LEVELS)[number] }
/* Propositions de logo : même numérotation que le feed (texture × intensité) */
function LogoCard({ p }: { p: Prop }) {
  const k = p.lv.k
  const dark = (bg: string): CSSProperties => ({ background: `${p.t.layers(WHITE, k * 1.1)},${bg}` })
  const light = (bg: string): CSSProperties => ({ background: `${p.t.layers(NAVY, k * 0.9)},${bg}` })
  return (
    <article className="overflow-hidden rounded-2xl border border-line bg-surface p-3">
      <div className="flex items-baseline justify-between gap-2">
        <div className="display text-[22px] leading-none">Proposition {p.n}</div>
        <span className="text-[10.5px] text-ink-3">{p.t.fam}</span>
      </div>
      <div className="pb-2 pt-1 text-[12.5px] font-semibold">Logo — {p.t.name}, {p.lv.name}</div>
      <div className="flex aspect-[16/7] items-center justify-center rounded-lg" style={dark('#0D082E')}>
        <img src={`${BASE}brand/fynovates-logo-white.svg`} alt="FYNOVATES" className="w-[58%]" />
      </div>
      <div className="mt-2 grid grid-cols-3 gap-2">
        <div className="flex aspect-square items-center justify-center rounded-lg border border-line" style={light('#F1F1F3')}>
          <img src={`${BASE}brand/fynovates-logo-navy.svg`} alt="" className="w-[80%]" />
        </div>
        <div className="flex aspect-square items-center justify-center rounded-lg" style={dark('#0F0A13')}>
          <img src={`${BASE}brand/fynovates-logo-white.svg`} alt="" className="w-[80%]" />
        </div>
        <div className="flex aspect-square items-center justify-center rounded-full" style={dark('#0D082E')}>
          <img src={`${BASE}brand/fynovates-logo-white.svg`} alt="" className="w-[70%]" />
        </div>
      </div>
      <div className="mt-2 flex aspect-[16/7] items-center justify-center rounded-lg border border-line" style={light('#E7E4DD')}>
        <img src={`${BASE}brand/fynovates-logo-navy.svg`} alt="" className="w-[50%]" />
      </div>
    </article>
  )
}

const PROPS: Prop[] = LEVELS.flatMap((lv) => TEX.map((t) => ({ t, lv, n: 0 }))).map((p, i) => ({ ...p, n: i + 1 }))
const FAMS = ['Tout', ...Array.from(new Set(TEX.map((t) => t.fam)))]

export default function FynTextures() {
  const [fam, setFam] = useState('Tout')
  const [lvl, setLvl] = useState('tous')
  const [open, setOpen] = useState<Prop | null>(null)
  const list = useMemo(() => PROPS.filter((p) => (fam === 'Tout' || p.t.fam === fam) && (lvl === 'tous' || p.lv.id === lvl)), [fam, lvl])
  return (
    <Page wide>
      <PageHeader
        eyebrow="Direction artistique · Fynovates"
        title="Fynovates — le feed et la charte en textures"
        description={
          <>
            Le feed est celui de l’espace <Link to="/channel/ig-fn" className="underline">Instagram Fynovates</Link> (maquette IMG-003, 12 publications). Les couleurs ne changent pas : bleu nuit #0D082E et blanc (officiels), quasi-noir #0F0A13, gris perle #F1F1F3 et beige #E7E4DD (relevés, à valider). Seule la texture change : {TEX.length} textures, chacune en version subtile et marquée, soit {PROPS.length} propositions. La texture s’applique en clair sur les fonds bleu nuit et en foncé sur les fonds blancs ; les photos et les textes restent ceux de la maquette.
          </>
        }
      />

      <Section title="Charte graphique — les couleurs Fynovates en textures" aside={<span className="text-[11.5px] text-ink-3">Clique sur une couleur pour copier son code</span>}>
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {TEX.map((t, i) => (
            <div key={t.id} className="rounded-xl border border-line bg-surface p-3">
              <div className="flex items-baseline justify-between">
                <div className="text-[13px] font-semibold">Texture {i + 1} · {t.name}</div>
                <span className="text-[10.5px] text-ink-3">{t.fam}</span>
              </div>
              <p className="mb-2 text-[11.5px] text-ink-3">{t.desc}</p>
              <div className="flex gap-1.5">{COLORS.map((c) => <Swatch key={c.h} c={c} t={t} k={1.2} />)}</div>
              <div className="relative mt-2 flex h-16 items-center justify-center overflow-hidden rounded-lg" style={{ background: `${t.layers(WHITE, 1.2)},#0D082E` }}>
                <img src={`${BASE}brand/fynovates-logo-white.svg`} alt="FYNOVATES" className="w-[46%]" />
              </div>
            </div>
          ))}
        </div>
      </Section>

      <div className="sticky top-0 z-10 -mx-1 mb-4 flex flex-wrap gap-1.5 bg-[var(--bg)] px-1 py-2">
          {FAMS.map((f) => (
            <button key={f} type="button" onClick={() => setFam(f)} className={`rounded-full border px-3 py-1 text-[12px] ${fam === f ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2 hover:text-ink'}`}>{f}</button>
          ))}
          <span className="mx-1 w-px bg-line" />
          {[['tous', 'Toutes intensités'], ['subtil', 'Subtil'], ['marque', 'Marqué']].map(([id, l]) => (
            <button key={id} type="button" onClick={() => setLvl(id)} className={`rounded-full border px-3 py-1 text-[12px] ${lvl === id ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2 hover:text-ink'}`}>{l}</button>
          ))}
        </div>
      <Section title="Logo Fynovates — déclinaisons en textures" aside={<span className="text-[11.5px] text-ink-3">Proposition 1 → {PROPS.length} · même numérotation que le feed</span>}>
        <p className="mb-3 text-[12.5px] text-ink-3">Le logo officiel (fichier vectoriel, jamais redessiné) sur chaque texture : bleu nuit, gris perle, quasi-noir, photo de profil ronde et beige. Les filtres (famille, intensité) trient le logo et le feed.</p>
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {list.map((p) => <LogoCard key={p.n} p={p} />)}
        </div>
      </Section>

      <Section title="Feed Instagram Fynovates — déclinaisons en textures" aside={<span className="text-[11.5px] text-ink-3">Proposition 1 → {PROPS.length}</span>}>
        <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-3">
          {list.map((p) => (
            <article key={p.n} className="overflow-hidden rounded-2xl border border-line bg-surface">
              <div className="flex items-baseline justify-between gap-3 px-4 pt-4">
                <div className="display text-[26px] leading-none">Proposition {p.n}</div>
                <span className="rounded-md bg-surface-2 px-2 py-0.5 text-[10.5px] text-ink-3">{p.t.fam}</span>
              </div>
              <div className="px-4 pt-1.5 text-[14px] font-semibold">{p.t.name} — {p.lv.name}</div>
              <p className="px-4 pt-1 text-[12px] text-ink-3">{p.t.desc}</p>
              <button type="button" onClick={() => setOpen(p)} className="mt-3 block w-full bg-surface-2 p-3" aria-label={`Agrandir la proposition ${p.n}`}>
                <Phone t={p.t} k={p.lv.k} />
              </button>
            </article>
          ))}
        </div>
      </Section>

      {open && (
        <div className="fixed inset-0 z-50 flex items-start justify-center overflow-y-auto bg-black/70 p-4 md:p-10" onClick={() => setOpen(null)} role="dialog" aria-modal="true">
          <div className="w-full max-w-[1100px] rounded-2xl bg-surface p-5" onClick={(e) => e.stopPropagation()}>
            <div className="flex items-baseline justify-between gap-3">
              <div className="display text-[30px] leading-none">Proposition {open.n} — {open.t.name}, {open.lv.name}</div>
              <button type="button" onClick={() => setOpen(null)} className="rounded-md border border-line px-3 py-1 text-[12px]">Fermer</button>
            </div>
            <div className="mt-4 grid gap-4 md:grid-cols-[1fr_1.2fr]">
              <Phone t={open.t} k={open.lv.k} big />
              <div className="grid grid-cols-2 gap-3 self-start">
                {[2, 4, 6, 10].map((i) => (
                  <div key={i} className="relative aspect-[3/4] overflow-hidden rounded-lg" style={{ isolation: 'isolate' }}>
                    <img src={tile(i)} alt="" className="absolute inset-0 h-full w-full object-cover" />
                    <Overlay t={open.t} k={open.lv.k} />
                  </div>
                ))}
                <div className="col-span-2 flex gap-1.5">{COLORS.map((c) => <Swatch key={c.h} c={c} t={open.t} k={open.lv.k} />)}</div>
              </div>
            </div>
          </div>
        </div>
      )}
    </Page>
  )
}
