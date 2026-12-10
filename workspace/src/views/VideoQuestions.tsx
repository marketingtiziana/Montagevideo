import { Check, ChevronDown, Clapperboard, Copy, Search, Trash2 } from 'lucide-react'
import { useCallback, useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { Page } from '../components/AppShell'
import { PageHeader } from '../components/ui'
import { PILLAR_IDS, PILLARS } from '../lib/constants'
import { formatsTournage } from '../lib/seed/formatsTournage'
import { problems } from '../lib/seed/problems'
import { academicPlan, videoQuestions, type QAngle } from '../lib/seed/videoQuestions'
import { questionPlan, QFORMAT_IDS, type QFormatId } from '../lib/seed/videoQuestionsPlan'
import type { PillarId } from '../lib/types'

/* Questions des grandes vidéos académiques, classées par thème (pilier) → sous-thème (problématique) → question,
   avec pour chaque question les sous-thèmes à aborder et le format de tournage proposé.
   La sélection de Tiziana reste dans ce navigateur (confort de lecture). */

const KEY = 'fyn-video-questions-selection'
const TODO_API = 'https://rscnqkmeczicigxvgtxf.supabase.co/rest/v1/shoot_todo'
const SB = { apikey: 'sb_publishable_ZRFyPyUJEUMWpaxnESChaA_j3EZGLV2', 'Content-Type': 'application/json' }
const ANGLES: QAngle[] = ['Fondamentaux', 'Méthode', 'Cas pratique', 'Erreurs fréquentes', 'Comparatif']
const byProblem = new Map(problems.map((p) => [p.id, p]))
const FMT = new Map(formatsTournage.map((f) => [f.id, f]))
const FMT_SHORT: Record<QFormatId, string> = {
  'ipad-facecam': 'iPad + facecam',
  'tablette-tele': 'Tablette + télé',
  freestyle: 'Freestyle facecam',
  reaction: 'Réaction',
  vlog: 'Vlog',
}
const FMT_USE: Record<QFormatId, string> = {
  'ipad-facecam': 'Mécanismes, méthodes pas à pas, schémas dessinés en direct',
  'tablette-tele': 'Comparatifs, calendriers, cas à plusieurs scénarios',
  freestyle: 'Notions, « pourquoi », erreurs et idées reçues',
  reaction: 'Idées reçues qui circulent en ligne',
  vlog: 'Coulisses réelles du cabinet',
}

function load(): string[] {
  try {
    return JSON.parse(localStorage.getItem(KEY) || '[]')
  } catch {
    return []
  }
}

const norm = (s: string) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')

function FormatTag({ id }: { id: QFormatId }) {
  const f = FMT.get(id)
  return (
    <Link
      to={`/formats-tournage#${id}`}
      onClick={(e) => e.stopPropagation()}
      title={f?.def}
      className="inline-flex shrink-0 items-center gap-1 rounded-md border border-line bg-surface px-1.5 py-0.5 text-[10.5px] font-medium text-ink-2 hover:border-ink hover:text-ink"
    >
      <span className="text-ink-3">{f?.n}</span> {FMT_SHORT[id]}
    </Link>
  )
}

export default function VideoQuestions() {
  const [sel, setSel] = useState<string[]>(load)
  const [pillar, setPillar] = useState<'tous' | PillarId>('tous')
  const [angle, setAngle] = useState<'tous' | QAngle>('tous')
  const [fmt, setFmt] = useState<'tous' | QFormatId>('tous')
  const [view, setView] = useState<'theme' | 'format'>('theme')
  const [q, setQ] = useState('')
  const [copied, setCopied] = useState(false)
  const [planOpen, setPlanOpen] = useState(false)
  /* thématiques déjà envoyées dans « À tourner » : source → tourné ou non */
  const [sent, setSent] = useState<Map<string, boolean>>(new Map())
  const [sending, setSending] = useState('')
  const [sendErr, setSendErr] = useState('')
  const loadSent = useCallback(async () => {
    try {
      const r = await fetch(`${TODO_API}?select=source,done&source=not.is.null`, { headers: SB })
      if (r.ok) setSent(new Map((await r.json()).map((x: { source: string; done: boolean }) => [x.source, x.done])))
    } catch {
      /* hors ligne */
    }
  }, [])
  useEffect(() => {
    loadSent()
  }, [loadSent])
  const sendToShoot = async (problemId: string) => {
    const p = byProblem.get(problemId)
    if (!p || sending) return
    const qs = videoQuestions.filter((v) => v.problem === problemId)
    setSending(problemId)
    setSendErr('')
    try {
      const r = await fetch(TODO_API, {
        method: 'POST',
        headers: SB,
        body: JSON.stringify({
          title: `Vidéo académique : ${p.title}`,
          brand: 'fn',
          priority: 2,
          note: `${PILLARS[p.pillar].short} · ${qs.length} question${qs.length > 1 ? 's' : ''}`,
          source: problemId,
          items: qs.map((v) => ({ q: v.q, format: questionPlan[v.id]?.format ?? null, subs: questionPlan[v.id]?.subs ?? [], done: false })),
        }),
      })
      if (!r.ok) throw new Error()
      await loadSent()
    } catch {
      setSendErr('Envoi impossible pour le moment, réessaie.')
    }
    setSending('')
  }
  useEffect(() => {
    try {
      localStorage.setItem(KEY, JSON.stringify(sel))
    } catch {
      /* storage unavailable */
    }
  }, [sel])
  const toggle = (id: string) => setSel((s) => (s.includes(id) ? s.filter((x) => x !== id) : [...s, id]))

  const list = useMemo(
    () =>
      videoQuestions.filter((v) => {
        const p = byProblem.get(v.problem)
        const plan = questionPlan[v.id]
        if (!p) return false
        if (pillar !== 'tous' && p.pillar !== pillar) return false
        if (angle !== 'tous' && v.angle !== angle) return false
        if (fmt !== 'tous' && plan?.format !== fmt) return false
        if (q && !norm([v.q, p.title, ...(plan?.subs || [])].join(' ')).includes(norm(q))) return false
        return true
      }),
    [pillar, angle, fmt, q],
  )

  /* thème → sous-thème (problématique) → questions */
  const tree = useMemo(() => {
    const out: { pillar: PillarId; subs: { pid: string; qs: typeof list }[]; n: number }[] = []
    for (const id of PILLAR_IDS) {
      const m = new Map<string, typeof list>()
      for (const v of list) if (byProblem.get(v.problem)?.pillar === id) m.set(v.problem, [...(m.get(v.problem) || []), v])
      if (m.size) out.push({ pillar: id, subs: [...m.entries()].map(([pid, qs]) => ({ pid, qs })), n: [...m.values()].reduce((a, x) => a + x.length, 0) })
    }
    return out
  }, [list])
  const byFormat = useMemo(
    () => QFORMAT_IDS.map((f) => ({ f, qs: list.filter((v) => questionPlan[v.id]?.format === f) })).filter((g) => g.qs.length),
    [list],
  )
  const fmtCount = useMemo(() => {
    const c = new Map<string, number>()
    for (const v of videoQuestions) {
      const f = questionPlan[v.id]?.format
      if (f) c.set(f, (c.get(f) || 0) + 1)
    }
    return c
  }, [])

  const chosen = videoQuestions.filter((v) => sel.includes(v.id))
  const copy = async () => {
    const txt = chosen
      .map((v, i) => {
        const plan = questionPlan[v.id]
        const p = byProblem.get(v.problem)
        return [
          `${i + 1}. ${v.q}`,
          `   Thème : ${p ? PILLARS[p.pillar].short : ''} › ${p?.title ?? ''}`,
          plan ? `   Format : ${FMT_SHORT[plan.format]}` : '',
          ...(plan?.subs || []).map((s) => `   – ${s}`),
        ]
          .filter(Boolean)
          .join('\n')
      })
      .join('\n\n')
    try {
      await navigator.clipboard.writeText(txt)
      setCopied(true)
      setTimeout(() => setCopied(false), 1400)
    } catch {
      /* clipboard unavailable */
    }
  }
  const chip = (on: boolean) => `rounded-full border px-3 py-1 text-[12px] ${on ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2 hover:text-ink'}`

  const QuestionRow = ({ v, showTheme }: { v: (typeof videoQuestions)[number]; showTheme?: boolean }) => {
    const on = sel.includes(v.id)
    const plan = questionPlan[v.id]
    const p = byProblem.get(v.problem)!
    return (
      <li className="py-3" data-q={v.id}>
        <div className="flex items-start gap-3">
          <button type="button" onClick={() => toggle(v.id)} aria-label={on ? 'Retirer de la sélection' : 'Ajouter à la sélection'} className={`mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-md border ${on ? 'border-ink bg-ink text-surface' : 'border-line-strong hover:border-ink'}`}>
            {on && <Check size={13} />}
          </button>
          <div className="min-w-0 flex-1">
            <div className="flex flex-wrap items-start justify-between gap-x-3 gap-y-1.5">
              <button type="button" onClick={() => toggle(v.id)} className="min-w-0 flex-1 text-left text-[14px] font-medium leading-snug">
                {v.q}
              </button>
              <div className="flex shrink-0 items-center gap-1.5">
                <span className="rounded-md bg-surface-2 px-1.5 py-0.5 text-[10.5px] text-ink-3">{v.angle}</span>
                {plan && <FormatTag id={plan.format} />}
              </div>
            </div>
            {showTheme && (
              <div className="mt-1 flex items-center gap-1.5 text-[11.5px] text-ink-3">
                <span className="h-2 w-2 rounded-full" style={{ background: PILLARS[p.pillar].color }} />
                {PILLARS[p.pillar].short} › {p.title}
              </div>
            )}
            {plan && (
              <ol className="mt-2 grid gap-x-6 gap-y-1 text-[12.5px] leading-snug text-ink-2 sm:grid-cols-2">
                {plan.subs.map((s, i) => (
                  <li key={i} className="flex gap-2">
                    <span className="w-3 shrink-0 text-right tabular-nums text-ink-3">{i + 1}</span>
                    <span>{s}</span>
                  </li>
                ))}
              </ol>
            )}
          </div>
        </div>
      </li>
    )
  }

  return (
    <Page wide>
      <PageHeader
        eyebrow="Idées de contenus · YouTube long format"
        title="Questions pour les grandes vidéos académiques"
        description={
          <>
            {videoQuestions.length} questions classées par thème puis par sous-thème (chaque <Link to="/insights" className="underline">problématique prospect</Link>). Pour chaque question : les sous-thèmes à aborder dans la vidéo et le <Link to="/formats-tournage" className="underline">format de tournage</Link> proposé. Ce sont des propositions : les réponses fiscales et juridiques restent à valider par un expert, et les sujets sur le cabinet ne s’alimentent qu’avec des informations réelles.
          </>
        }
      />

      {/* Formats de tournage : répartition + filtre */}
      <section className="mb-6">
        <div className="eyebrow mb-2">Répondre par format de tournage</div>
        <div className="grid gap-2 sm:grid-cols-2 lg:grid-cols-5">
          {QFORMAT_IDS.map((id) => {
            const f = FMT.get(id)!
            const on = fmt === id
            return (
              <button
                key={id}
                type="button"
                onClick={() => setFmt(on ? 'tous' : id)}
                className={`rounded-xl border p-3 text-left transition-colors ${on ? 'border-ink bg-ink text-surface' : 'border-line bg-surface hover:border-ink'}`}
              >
                <div className="flex items-baseline justify-between gap-2">
                  <span className={`display text-[20px] leading-none ${on ? 'text-surface/60' : 'text-ink-3'}`}>{f.n}</span>
                  <span className={`text-[11.5px] tabular-nums ${on ? 'text-surface/70' : 'text-ink-3'}`}>{fmtCount.get(id) || 0} questions</span>
                </div>
                <div className="mt-1.5 text-[13px] font-semibold">{f.name}</div>
                <p className={`mt-0.5 text-[11.5px] leading-snug ${on ? 'text-surface/75' : 'text-ink-3'}`}>{FMT_USE[id]}</p>
              </button>
            )
          })}
        </div>
      </section>

      <div className="grid gap-6 xl:grid-cols-[1fr_320px]">
        <div className="min-w-0">
          <div className="sticky top-0 z-10 -mx-1 mb-4 space-y-2 bg-[var(--bg)] px-1 py-2">
            <div className="flex flex-wrap items-center gap-2">
              <div className="flex min-w-[220px] flex-1 items-center gap-2 rounded-lg border border-line bg-surface px-3 py-1.5">
                <Search size={14} className="text-ink-3" />
                <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Rechercher une question, un sous-thème (TVA, banque, résidence…)" className="w-full bg-transparent text-[13px] outline-none" />
              </div>
              <div className="flex rounded-lg border border-line bg-surface p-0.5 text-[12px]">
                {(['theme', 'format'] as const).map((k) => (
                  <button key={k} type="button" onClick={() => setView(k)} className={`rounded-md px-3 py-1 ${view === k ? 'bg-ink text-surface' : 'text-ink-2 hover:text-ink'}`}>
                    {k === 'theme' ? 'Par thème' : 'Par format'}
                  </button>
                ))}
              </div>
            </div>
            <div className="flex flex-wrap gap-1.5">
              <button type="button" onClick={() => setPillar('tous')} className={chip(pillar === 'tous')}>Tous les thèmes</button>
              {PILLAR_IDS.map((id) => (
                <button key={id} type="button" onClick={() => setPillar(id)} className={chip(pillar === id)}>{PILLARS[id].short}</button>
              ))}
            </div>
            <div className="flex flex-wrap items-center gap-1.5">
              <button type="button" onClick={() => setAngle('tous')} className={chip(angle === 'tous')}>Tous les angles</button>
              {ANGLES.map((a) => (
                <button key={a} type="button" onClick={() => setAngle(a)} className={chip(angle === a)}>{a}</button>
              ))}
              {fmt !== 'tous' && (
                <button type="button" onClick={() => setFmt('tous')} className="ml-auto text-[12px] text-ink-3 underline hover:text-ink">
                  Format : {FMT_SHORT[fmt]} ×
                </button>
              )}
            </div>
            <div className="text-[12px] text-ink-3">{list.length} question{list.length > 1 ? 's' : ''}</div>
          </div>

          {sendErr && <p className="mb-3 text-[13px] text-red-600">{sendErr}</p>}
                    {list.length === 0 && <p className="rounded-xl border border-line bg-surface p-6 text-center text-[13px] text-ink-3">Aucune question ne correspond à ces filtres.</p>}

          {view === 'theme' ? (
            <div className="space-y-8">
              {tree.map(({ pillar: pid, subs, n }) => (
                <section key={pid} data-theme={pid}>
                  <header className="mb-3 flex items-end justify-between gap-3 border-b-2 pb-2" style={{ borderColor: PILLARS[pid].color }}>
                    <div>
                      <div className="text-[11px] font-semibold uppercase tracking-[0.12em]" style={{ color: PILLARS[pid].color }}>Thème {pid}</div>
                      <h2 className="text-[19px] font-semibold leading-tight">{PILLARS[pid].label}</h2>
                    </div>
                    <span className="shrink-0 text-[12px] text-ink-3">{subs.length} sous-thème{subs.length > 1 ? 's' : ''} · {n} question{n > 1 ? 's' : ''}</span>
                  </header>
                  <div className="space-y-3">
                    {subs.map(({ pid: problemId, qs }) => {
                      const p = byProblem.get(problemId)!
                      return (
                        <article key={problemId} className="rounded-2xl border border-line bg-surface px-4 pt-3.5 pb-1">
                          <div className="flex flex-wrap items-baseline justify-between gap-2">
                            <h3 className="text-[15px] font-semibold">
                              <span className="mr-2 text-[11px] font-normal tabular-nums text-ink-3">{p.id.replace('PB-', '')}</span>
                              {p.title}
                            </h3>
                            <div className="flex items-center gap-2">
                              <span className="text-[11.5px] text-ink-3">{qs.length} question{qs.length > 1 ? 's' : ''}</span>
                              {sent.has(problemId) ? (
                                <Link to="/a-tourner" className="inline-flex items-center gap-1 rounded-md border border-line bg-surface-2 px-2 py-1 text-[11.5px] text-ink-2 hover:text-ink" data-sent={problemId}>
                                  <Check size={12} /> {sent.get(problemId) ? 'Tourné' : 'Dans « À tourner »'}
                                </Link>
                              ) : (
                                <button type="button" onClick={() => sendToShoot(problemId)} disabled={!!sending} data-send={problemId} className="inline-flex items-center gap-1 rounded-md bg-ink px-2 py-1 text-[11.5px] font-medium text-surface hover:opacity-90 disabled:opacity-50">
                                  <Clapperboard size={12} /> {sending === problemId ? 'Envoi…' : 'Ajouter à « À tourner »'}
                                </button>
                              )}
                            </div>
                          </div>
                          <p className="mt-1 text-[12px] leading-relaxed text-ink-3">{p.situation}</p>
                          <ul className="mt-1 divide-y divide-line">
                            {qs.map((v) => (
                              <QuestionRow key={v.id} v={v} />
                            ))}
                          </ul>
                          {(p.pillar === 'E' || p.pillar === 'F') && <p className="border-t border-line py-2 text-[11.5px] text-ink-3">Sujet sur le cabinet : à traiter uniquement avec des informations réelles (équipe, process, exemples anonymisés validés).</p>}
                        </article>
                      )
                    })}
                  </div>
                </section>
              ))}
            </div>
          ) : (
            <div className="space-y-8">
              {byFormat.map(({ f, qs }) => {
                const ft = FMT.get(f)!
                return (
                  <section key={f}>
                    <header className="mb-3 flex items-end justify-between gap-3 border-b-2 border-ink pb-2">
                      <div>
                        <div className="text-[11px] font-semibold uppercase tracking-[0.12em] text-ink-3">Format {ft.n}</div>
                        <h2 className="text-[19px] font-semibold leading-tight">{ft.name}</h2>
                        <p className="mt-0.5 text-[12px] text-ink-3">{ft.def}</p>
                      </div>
                      <span className="shrink-0 text-[12px] text-ink-3">{qs.length} question{qs.length > 1 ? 's' : ''}</span>
                    </header>
                    <ul className="divide-y divide-line rounded-2xl border border-line bg-surface px-4">
                      {qs.map((v) => (
                        <QuestionRow key={v.id} v={v} showTheme />
                      ))}
                    </ul>
                  </section>
                )
              })}
            </div>
          )}
        </div>

        <aside className="space-y-4 xl:sticky xl:top-2 xl:self-start">
          <div className="rounded-2xl border border-line bg-surface p-4">
            <div className="flex items-baseline justify-between">
              <div className="text-[14px] font-semibold">Sélection de Tiziana</div>
              <span className="text-[12px] text-ink-3">{chosen.length} question{chosen.length > 1 ? 's' : ''}</span>
            </div>
            {chosen.length === 0 ? (
              <p className="mt-2 text-[12.5px] text-ink-3">Coche les questions auxquelles tu veux répondre en vidéo. La liste se garde dans ce navigateur.</p>
            ) : (
              <ol className="mt-2 max-h-[50vh] space-y-2 overflow-y-auto pr-1 text-[12.5px]">
                {chosen.map((v, i) => {
                  const plan = questionPlan[v.id]
                  return (
                    <li key={v.id} className="flex gap-2">
                      <span className="text-ink-3">{i + 1}.</span>
                      <span className="flex-1">
                        {v.q}
                        {plan && <span className="block text-[11px] text-ink-3">{FMT_SHORT[plan.format]}</span>}
                      </span>
                      <button type="button" onClick={() => toggle(v.id)} aria-label="Retirer" className="text-ink-3 hover:text-ink">×</button>
                    </li>
                  )
                })}
              </ol>
            )}
            <div className="mt-3 flex gap-2">
              <button type="button" disabled={!chosen.length} onClick={copy} className="flex flex-1 items-center justify-center gap-1.5 rounded-lg border border-line px-3 py-1.5 text-[12.5px] disabled:opacity-40">
                {copied ? <Check size={13} /> : <Copy size={13} />} {copied ? 'Copié' : 'Copier avec le plan'}
              </button>
              <button type="button" disabled={!chosen.length} onClick={() => setSel([])} className="flex items-center gap-1.5 rounded-lg border border-line px-3 py-1.5 text-[12.5px] disabled:opacity-40">
                <Trash2 size={13} /> Vider
              </button>
            </div>
          </div>

          <div className="rounded-2xl border border-line bg-surface">
            <button type="button" onClick={() => setPlanOpen((o) => !o)} className="flex w-full items-center justify-between p-4 text-left text-[13px] font-semibold">
              Plan type d’une vidéo académique
              <ChevronDown size={15} className={`text-ink-3 transition-transform ${planOpen ? 'rotate-180' : ''}`} />
            </button>
            {planOpen && (
              <ol className="space-y-2.5 px-4 pb-4">
                {academicPlan.map(([t, d], i) => (
                  <li key={t} className="flex gap-2.5">
                    <span className="display w-5 shrink-0 text-[15px] leading-tight text-ink-3">{i + 1}</span>
                    <div>
                      <div className="text-[12.5px] font-semibold">{t}</div>
                      <p className="text-[11.5px] leading-relaxed text-ink-3">{d}</p>
                    </div>
                  </li>
                ))}
                <li className="pt-1 text-[11px] text-ink-3">Proposition, à adapter à chaque question.</li>
              </ol>
            )}
          </div>
        </aside>
      </div>
    </Page>
  )
}
