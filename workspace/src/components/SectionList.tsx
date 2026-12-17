import { ValidationBadge } from './ui'
import type { StrategySection } from '../lib/types'

export function SectionList({ s }: { s: StrategySection }) {
  const isRules = s.kind === 'rules'
  return (
    <div className={`rounded-xl border bg-surface p-4 ${isRules ? 'border-[color-mix(in_srgb,var(--v-expert)_28%,var(--line))]' : 'border-line'}`}>
      <div className="mb-2.5 flex items-center gap-2">
        <h3 className="text-[12.5px] font-semibold">{s.title}</h3>
        {isRules && <span className="text-[10px] font-semibold tracking-[0.08em] text-[var(--v-expert)]">RÈGLE</span>}
      </div>
      <ul className="space-y-1">
        {s.items.map((it, i) => (
          <li key={it.id} className="flex items-start gap-2 text-[13px] leading-relaxed">
            {s.kind === 'pillars' ? (
              <span className="w-4 shrink-0 tabular text-ink-3">{i + 1}</span>
            ) : (
              <span className={`mt-[9px] h-1 w-1 shrink-0 rounded-full ${isRules ? 'bg-[var(--v-expert)]' : 'bg-ink-3'}`} />
            )}
            <span className="flex-1">{it.text}</span>
            {it.validation !== 'VALIDÉ' && <ValidationBadge value={it.validation} className="mt-0.5" />}
          </li>
        ))}
      </ul>
    </div>
  )
}

