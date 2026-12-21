import { Check, Clock, RotateCcw } from 'lucide-react'
import { useEffect, useState } from 'react'
import { ROUTINE, ROUTINE_HEBDO, ROUTINE_REGLES } from '../lib/seed/setterRoutine'

/* Routine quotidienne du setter. Les cases cochées ne sont gardées que dans ce navigateur, pour la journée en cours. */

const today = () => new Date().toISOString().slice(0, 10)
const KEY = 'setter-routine-'
const TAG: Record<string, string> = { Instagram: '#c13584', LinkedIn: '#0a66c2', TikTok: '#111111', YouTube: '#cc0000' }
const TONE = { ok: 'border-emerald-200 bg-emerald-50/60', warn: 'border-amber-200 bg-amber-50/70', stop: 'border-red-200 bg-red-50/60' }

function load(day: string): string[] {
  try {
    return JSON.parse(localStorage.getItem(KEY + day) || '[]')
  } catch {
    return []
  }
}

export default function SetterRoutine() {
  const [day, setDay] = useState(today)
  const [done, setDone] = useState<string[]>(() => load(today()))

  /* nouveau jour : on repart de zéro */
  useEffect(() => {
    const t = setInterval(() => {
      const d = today()
      if (d !== day) {
        setDay(d)
        setDone(load(d))
      }
    }, 60_000)
    return () => clearInterval(t)
  }, [day])

  const save = (next: string[]) => {
    setDone(next)
    try {
      localStorage.setItem(KEY + day, JSON.stringify(next))
    } catch {
      /* stockage indisponible */
    }
  }
  const toggle = (id: string) => save(done.includes(id) ? done.filter((x) => x !== id) : [...done, id])

  const total = ROUTINE.reduce((n, b) => n + b.steps.length, 0)
  const pct = Math.round((done.length / total) * 100)
  const raw = new Date(day + 'T12:00:00').toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' })
  const dateLabel = raw.charAt(0).toUpperCase() + raw.slice(1)

  return (
    <div data-routine>
      <div className="mb-4 flex flex-wrap items-center gap-3 rounded-xl border border-line bg-surface px-4 py-3">
        <div className="min-w-0 flex-1">
          <div className="text-[13px] font-semibold text-ink">{dateLabel}</div>
          <div className="mt-1.5 h-2 overflow-hidden rounded-full bg-surface-2">
            <div className="h-full rounded-full bg-[#123d2a] transition-all" style={{ width: `${pct}%` }} />
          </div>
        </div>
        <div className="text-[13px] font-semibold tabular-nums text-ink" data-routine-count>{done.length}/{total}</div>
        <button type="button" onClick={() => save([])} className="inline-flex items-center gap-1 text-[12px] text-ink-3 hover:text-ink">
          <RotateCcw size={12} /> Remettre à zéro
        </button>
      </div>

      <div className="grid items-start gap-4 xl:grid-cols-2 [&>*]:min-w-0">
        {ROUTINE.map((b, bi) => {
          const n = b.steps.filter((s) => done.includes(s.id)).length
          return (
            <article key={b.id} className={`rounded-2xl border border-line bg-surface p-4 ${b.id === 'matin' ? 'xl:row-span-2' : ''}`}>
              <div className="flex items-start gap-3">
                <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg bg-[#0d082e] text-[13px] font-semibold text-white">{bi + 1}</span>
                <div className="min-w-0 flex-1">
                  <h3 className="text-[15.5px] font-semibold leading-snug text-ink">{b.title}</h3>
                  <div className="mt-0.5 flex flex-wrap items-center gap-x-2 text-[12px] text-ink-3">
                    <span className="inline-flex items-center gap-1"><Clock size={12} />{b.when}</span>
                    <span>· {b.dur}</span>
                    <span>· {n}/{b.steps.length}</span>
                  </div>
                </div>
              </div>
              <p className="mt-2 text-[12.5px] leading-relaxed text-ink-2">{b.goal}</p>
              <ul className="mt-3 space-y-2">
                {b.steps.map((s) => {
                  const on = done.includes(s.id)
                  return (
                    <li key={s.id}>
                      <button
                        type="button"
                        data-step={s.id}
                        onClick={() => toggle(s.id)}
                        className={`flex w-full items-start gap-3 rounded-xl border px-3 py-2.5 text-left transition ${on ? 'border-emerald-200 bg-emerald-50/70' : 'border-line bg-white hover:bg-surface-2'}`}
                      >
                        <span className={`mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-md border ${on ? 'border-emerald-600 bg-emerald-600 text-white' : 'border-ink-3/40 bg-white'}`}>
                          {on && <Check size={13} strokeWidth={3} />}
                        </span>
                        <span className="min-w-0 flex-1">
                          <span className="flex flex-wrap items-center gap-2">
                            {s.tag && <span className="rounded px-1.5 py-0.5 text-[10px] font-semibold uppercase tracking-wide text-white" style={{ background: TAG[s.tag] }}>{s.tag}</span>}
                            <span className={`text-[13.5px] font-medium leading-snug ${on ? 'text-ink-3 line-through' : 'text-ink'}`}>{s.label}</span>
                          </span>
                          {s.where && (
                            <span className="mt-1.5 block space-y-0.5">
                              {s.where.map((w) => (
                                <span key={w} className="flex gap-2 text-[12.5px] leading-snug text-ink-2">
                                  <span className="mt-[7px] h-1 w-1 shrink-0 rounded-full bg-ink-3" />
                                  {w}
                                </span>
                              ))}
                            </span>
                          )}
                        </span>
                      </button>
                    </li>
                  )
                })}
              </ul>
            </article>
          )
        })}
      </div>

      <h3 className="mb-2 mt-8 text-[15px] font-semibold text-ink">Que répondre selon le commentaire ou le message</h3>
      <div className="grid gap-2.5 sm:grid-cols-2 xl:grid-cols-3 [&>*]:min-w-0">
        {ROUTINE_REGLES.map((r) => (
          <div key={r.t} className={`rounded-xl border p-3 ${TONE[r.tone]}`}>
            <div className="text-[13px] font-semibold leading-snug text-ink">{r.t}</div>
            <p className="mt-1 text-[12.5px] leading-snug text-ink-2">{r.d}</p>
          </div>
        ))}
      </div>

      <div className="mt-6 rounded-2xl border border-line bg-surface p-4">
        <h3 className="mb-2 text-[13.5px] font-semibold text-ink">Une fois par semaine</h3>
        <ul className="space-y-1.5 text-[13px] leading-snug text-ink-2">
          {ROUTINE_HEBDO.map((h) => (
            <li key={h} className="flex gap-2"><span className="mt-[7px] h-1 w-1 shrink-0 rounded-full bg-[#0d082e]" />{h}</li>
          ))}
        </ul>
        <p className="mt-3 text-[11.5px] text-ink-3">Routine proposée : ordre et durées à ajuster avec l’équipe. Les cases cochées restent dans ce navigateur pour la journée et repartent à zéro le lendemain.</p>
      </div>
    </div>
  )
}
