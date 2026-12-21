import type { FormatTournage, ScreenKind, SetItem } from '../lib/seed/formatsTournage'

/* Schémas des formats à tourner. Tiziana = pictogramme neutre, jamais une image.
   Couleurs : currentColor + variables CSS, donc lisibles en clair comme en sombre. */

const ACC = 'var(--c-tz)'
const FILL = 'var(--surface-2)'
const DASH = '3 2.5'

/* ---------- Plateau vu de dessus ---------- */

function Item({ i }: { i: SetItem }) {
  const sd = i.p ? DASH : undefined
  const op = i.p ? 0.75 : 1
  let g: React.ReactNode = null
  switch (i.k) {
    case 'desk':
      return <rect x={i.x - 56} y={i.y - 15} width={112} height={30} rx={3} fill={FILL} stroke="var(--line-strong)" />
    case 'tz':
      g = (
        <>
          <ellipse cx={0} cy={0} rx={17} ry={9} fill={ACC} opacity={0.22} stroke={ACC} />
          <circle cx={0} cy={0} r={7} fill={ACC} />
        </>
      )
      break
    case 'cam':
      g = (
        <g transform={`rotate(${i.r ?? 0})`}>
          <path d="M8 0 L70 -26 L70 26 Z" fill={ACC} opacity={0.08} />
          <rect x={-10} y={-7} width={16} height={14} rx={2} fill="currentColor" />
          <rect x={6} y={-4} width={6} height={8} rx={1} fill="currentColor" />
        </g>
      )
      break
    case 'tablet':
      g = (
        <>
          {i.r !== undefined && (
            <g transform={`rotate(${i.r})`}>
              <path d="M8 0 L40 -18 L40 18 Z" fill={ACC} opacity={0.12} />
            </g>
          )}
          <rect x={-13} y={-9} width={26} height={18} rx={2.5} fill="var(--surface)" stroke="currentColor" strokeWidth={1.6} />
          {i.r !== undefined && <circle cx={0} cy={-6} r={1.6} fill="currentColor" />}
        </>
      )
      break
    case 'tv':
      g = <rect x={-5} y={-26} width={10} height={52} rx={2} fill="var(--surface)" stroke="currentColor" strokeWidth={1.6} />
      break
    case 'screen':
      g = <rect x={-14} y={-10} width={28} height={20} rx={2} fill="var(--surface)" stroke="currentColor" strokeWidth={1.4} strokeDasharray={sd} />
      break
    case 'phone':
      g = <rect x={-5} y={-8} width={10} height={16} rx={2} fill="currentColor" />
      break
    case 'light':
      g = (
        <g transform={`rotate(${i.r ?? 0})`}>
          <path d="M6 0 L40 -16 L40 16 Z" fill="currentColor" opacity={0.07} />
          <circle r={7} fill="var(--surface)" stroke="currentColor" strokeWidth={1.4} strokeDasharray={sd} />
          <path d="M-3 0 h6 M0 -3 v6" stroke="currentColor" strokeWidth={1.2} />
        </g>
      )
      break
    case 'mic':
      g = (
        <g strokeDasharray={sd}>
          <rect x={-3} y={-7} width={6} height={10} rx={3} fill="var(--surface)" stroke="currentColor" strokeWidth={1.3} />
          <path d="M-5 0 a5 5 0 0 0 10 0 M0 5 v3" fill="none" stroke="currentColor" strokeWidth={1.1} />
        </g>
      )
      break
  }
  const below = i.k === 'cam' && (i.r ?? 0) === -90
  return (
    <g opacity={op}>
      <g transform={`translate(${i.x} ${i.y}) scale(1.3)`}>{g}</g>
      {i.label && (
        <text x={i.x} y={i.y + (below ? 22 : i.k === 'tv' ? 49 : i.k === 'tz' ? -18 : 26)} textAnchor="middle" fontSize={11} fill="currentColor" fontStyle={i.p ? 'italic' : undefined}>
          {i.label}
        </text>
      )}
    </g>
  )
}

export function SetSchema({ f }: { f: FormatTournage }) {
  const items = [...f.set].sort((a, b) => (a.k === 'desk' ? -1 : b.k === 'desk' ? 1 : 0))
  return (
    <svg viewBox="0 22 260 160" className="h-auto w-full text-ink-2" role="img" aria-label={`Plateau vu de dessus : ${f.name}`}>
      <defs>
        <marker id={`arr-${f.id}`} viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" orient="auto">
          <path d="M0 0 L8 4 L0 8 Z" fill={ACC} />
        </marker>
      </defs>
      {f.path && (
        <polyline points={f.path.map((p) => p.join(',')).join(' ')} fill="none" stroke={ACC} strokeWidth={1.4} strokeDasharray="4 3" markerEnd={`url(#arr-${f.id})`} />
      )}
      {f.path && <text x={f.path[0][0]} y={f.path[0][1] + 18} fontSize={11} fill="currentColor">Sa journée</text>}
      {items.map((i, n) => <Item key={n} i={i} />)}
      {f.links?.map(([x1, y1, x2, y2, l], n) => (
        <g key={n}>
          <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={ACC} strokeWidth={1.4} markerEnd={`url(#arr-${f.id})`} />
          <text x={(x1 + x2) / 2} y={(y1 + y2) / 2 - 5} textAnchor="middle" fontSize={11} fill={ACC}>{l}</text>
        </g>
      ))}
    </svg>
  )
}

/* ---------- Écran final ---------- */

/* Pictogramme buste, face. s = échelle */
function Bust({ x, y, s = 1, tone = ACC, o = 1 }: { x: number; y: number; s?: number; tone?: string; o?: number }) {
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}>
      <circle cx={0} cy={-14} r={8} fill={tone} />
      <path d="M-17 12 C-17 -2 -9 -5 0 -5 C9 -5 17 -2 17 12 Z" fill={tone} />
    </g>
  )
}

function Scribbles({ x, y, w }: { x: number; y: number; w: number }) {
  return (
    <g fill="none" stroke="currentColor" strokeWidth={1.4} strokeLinecap="round">
      <path d={`M${x} ${y} h${w * 0.45}`} />
      <path d={`M${x} ${y + 9} h${w * 0.3}`} />
      <circle cx={x + w * 0.72} cy={y + 18} r={w * 0.12} stroke={ACC} />
      <path d={`M${x + w * 0.1} ${y + 28} q${w * 0.2} -10 ${w * 0.45} 0`} markerEnd="" />
      <path d={`M${x} ${y + 40} h${w * 0.55} M${x} ${y + 49} h${w * 0.38}`} />
    </g>
  )
}

function Frame({ x = 0, y = 0, w = 192, h = 108, children }: { x?: number; y?: number; w?: number; h?: number; children?: React.ReactNode }) {
  return (
    <g transform={`translate(${x} ${y})`}>
      <rect width={w} height={h} rx={4} fill="var(--surface)" stroke="var(--line-strong)" />
      <svg width={w} height={h} viewBox={`0 0 ${w} ${h}`} overflow="hidden">{children}</svg>
    </g>
  )
}

function TextBar({ w, y }: { w: number; y: number }) {
  return (
    <g>
      <rect x={w * 0.12} y={y} width={w * 0.76} height={12} rx={2} fill="var(--ink)" />
      <text x={w / 2} y={y + 8.6} textAnchor="middle" fontSize={7} fontWeight={700} letterSpacing="0.06em" fill="var(--surface)">TEXTE ↓</text>
    </g>
  )
}

function Screen({ kind }: { kind: ScreenKind }) {
  switch (kind) {
    case 'pip-ipad':
      return (
        <Frame>
          <rect x={10} y={8} width={172} height={92} rx={3} fill={FILL} />
          <Scribbles x={22} y={22} w={120} />
          <text x={16} y={18} fontSize={6.5} fill="currentColor" opacity={0.7}>Écran de l’iPad</text>
          <rect x={128} y={58} width={56} height={42} rx={3} fill="var(--surface)" stroke={ACC} strokeWidth={1.3} />
          <Bust x={156} y={88} s={0.85} />
        </Frame>
      )
    case 'tv-side':
      return (
        <Frame>
          <Bust x={52} y={92} s={1.6} />
          <rect x={98} y={18} width={84} height={52} rx={3} fill={FILL} stroke="currentColor" strokeWidth={1.4} />
          <Scribbles x={106} y={28} w={66} />
          <rect x={64} y={70} width={22} height={15} rx={2} fill="var(--surface)" stroke="currentColor" strokeWidth={1.2} transform="rotate(-12 75 77)" />
          <text x={140} y={82} textAnchor="middle" fontSize={7} fill="currentColor">Télé</text>
        </Frame>
      )
    case 'reaction':
      return (
        <g>
          <Frame w={88} h={62} y={22}>
            <Bust x={44} y={58} s={1.1} tone="var(--ink-3)" />
            <path d="M8 8 l6 4 l-6 4 z" fill="var(--ink-3)" />
          </Frame>
          <text x={44} y={98} textAnchor="middle" fontSize={7.5} fill="currentColor">1. Sa vidéo</text>
          <path d="M92 53 h8" stroke={ACC} strokeWidth={1.5} markerEnd="url(#scr-arr)" />
          <Frame x={104} w={88} h={62} y={22}>
            <Bust x={44} y={58} s={1.1} />
          </Frame>
          <text x={148} y={98} textAnchor="middle" fontSize={7.5} fill="currentColor">2. Tiziana réagit</text>
        </g>
      )
    case 'vlog':
      return (
        <Frame>
          <g transform="rotate(-4 96 54)">
            <path d="M-10 78 L60 58 L120 70 L210 52 L210 120 L-10 120 Z" fill={FILL} />
            <Bust x={92} y={96} s={2.1} />
          </g>
          <circle cx={16} cy={14} r={3.5} fill="var(--v-expert)" />
          <text x={24} y={16.5} fontSize={7} fill="currentColor">REC</text>
        </Frame>
      )
    case 'facecam':
      return (
        <Frame>
          <Bust x={96} y={98} s={2.2} />
        </Frame>
      )
    case 'broll':
      return (
        <g>
          {[0, 1, 2].map((n) => (
            <g key={n}>
              <Frame x={n * 66} y={20} w={60} h={70}>
                {n === 0 && <Bust x={20} y={72} s={1.2} />}
                {n === 1 && <Bust x={32} y={64} s={0.9} />}
                {n === 2 && <Bust x={40} y={80} s={1.6} />}
                <TextBar w={60} y={12} />
              </Frame>
              <text x={n * 66 + 30} y={102} textAnchor="middle" fontSize={7.5} fill="currentColor">Plan lifestyle {n + 1}</text>
            </g>
          ))}
        </g>
      )
  }
}

export function ScreenSchema({ f }: { f: FormatTournage }) {
  return (
    <svg viewBox="0 0 192 108" className="h-auto w-full text-ink-2" role="img" aria-label={`Écran final : ${f.name}`}>
      <defs>
        <marker id="scr-arr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="5" markerHeight="5" orient="auto">
          <path d="M0 0 L8 4 L0 8 Z" fill={ACC} />
        </marker>
      </defs>
      <Screen kind={f.screen} />
    </svg>
  )
}
