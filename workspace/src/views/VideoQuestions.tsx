import { Check, Copy, Search, Trash2 } from 'lucide-react'
import { useEffect, useMemo, useState } from 'react'
import { Link } from 'react-router-dom'
import { Page } from '../components/AppShell'
import { PageHeader, Section } from '../components/ui'
import { PILLAR_IDS, PILLARS } from '../lib/constants'
import { problems } from '../lib/seed/problems'
import { academicPlan, videoQuestions, type QAngle } from '../lib/seed/videoQuestions'

/* Les problématiques prospects transformées en sujets de grandes vidéos académiques, formulés en questions.
   Tiziana coche les questions qu’elle veut traiter ; la sélection reste dans ce navigateur (confort de lecture). */

const KEY = 'fyn-video-questions-selection'
const ANGLES: QAngle[] = ['Fondamentaux', 'Méthode', 'Cas pratique', 'Erreurs fréquentes', 'Comparatif']
const byProblem = new Map(problems.map((p) => [p.id, p]))

function load(): string[] {
  try {
    return JSON.parse(localStorage.getItem(KEY) || '[]')
  } catch {
    return []
  }
}

export default function VideoQuestions() {
  const [sel, setSel] = useState<string[]>(load)
  const [pillar, setPillar] = useState<string>('tous')
  const [angle, setAngle] = useState<string>('tous')
  const [q, setQ] = useState('')
  const [copied, setCopied] = useState(false)
  useEffect(() => {
    try {
      localStorage.setItem(KEY, JSON.stringify(sel))
    } catch {
      /* storage unavailable */
    }
  }, [sel])
  const toggle = (id: string) => setSel((s) => (s.includes(id) ? s.filter((x) => x !== id) : [...s, id]))
  const norm = (s: string) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
  const list = useMemo(
    () =>
      videoQuestions.filter((v) => {
        const p = byProblem.get(v.problem)
        if (!p) return false
        if (pillar !== 'tous' && p.pillar !== pillar) return false
        if (angle !== 'tous' && v.angle !== angle) return false
        if (q && !norm(v.q + ' ' + p.title).includes(norm(q))) return false
        return true
      }),
    [pillar, angle, q],
  )
  const groups = useMemo(() => {
    const m = new Map<string, typeof list>()
    for (const v of list) m.set(v.problem, [...(m.get(v.problem) || []), v])
    return [...m.entries()]
  }, [list])
  const chosen = videoQuestions.filter((v) => sel.includes(v.id))
  const copy = async () => {
    const txt = chosen.map((v, i) => `${i + 1}. ${v.q} (${byProblem.get(v.problem)?.title})`).join('\n')
    try {
      await navigator.clipboard.writeText(txt)
      setCopied(true)
      setTimeout(() => setCopied(false), 1400)
    } catch {
      /* clipboard unavailable */
    }
  }
  const chip = (on: boolean) => `rounded-full border px-3 py-1 text-[12px] ${on ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2 hover:text-ink'}`

  return (
    <Page wide>
      <PageHeader
        eyebrow="Idées de contenus · YouTube long format"
        title="Questions pour les grandes vidéos académiques"
        description={
          <>
            Chaque <Link to="/insights" className="underline">problématique prospect</Link> devient plusieurs questions, formulées comme les entrepreneurs se les posent. Tiziana choisit les questions auxquelles elle veut répondre dans une grande vidéo explicative. {videoQuestions.length} questions issues de {new Set(videoQuestions.map((v) => v.problem)).size} problématiques. Ce sont des sujets proposés : les réponses fiscales et juridiques restent à valider par un expert, et les sujets sur le cabinet ne s’alimentent qu’avec des informations réelles.
          </>
        }
      />

      <Section title="Plan type d’une grande vidéo académique (proposition)">
        <ol className="grid gap-3 md:grid-cols-3 xl:grid-cols-6">
          {academicPlan.map(([t, d], i) => (
            <li key={t} className="rounded-xl border border-line bg-surface p-3">
              <div className="display text-[22px] leading-none text-ink-3">{String(i + 1).padStart(2, '0')}</div>
              <div className="mt-1.5 text-[13px] font-semibold">{t}</div>
              <p className="mt-1 text-[12px] leading-relaxed text-ink-3">{d}</p>
            </li>
          ))}
        </ol>
      </Section>

      <div className="grid gap-6 xl:grid-cols-[1fr_340px]">
        <div>
          <div className="sticky top-0 z-10 -mx-1 mb-4 space-y-2 bg-[var(--bg)] px-1 py-2">
            <div className="flex items-center gap-2 rounded-lg border border-line bg-surface px-3 py-1.5">
              <Search size={14} className="text-ink-3" />
              <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Rechercher une question ou un thème (TVA, banque, résidence…)" className="w-full bg-transparent text-[13px] outline-none" />
            </div>
            <div className="flex flex-wrap gap-1.5">
              <button type="button" onClick={() => setPillar('tous')} className={chip(pillar === 'tous')}>Tous les thèmes</button>
              {PILLAR_IDS.map((id) => (
                <button key={id} type="button" onClick={() => setPillar(id)} className={chip(pillar === id)}>{PILLARS[id].short}</button>
              ))}
            </div>
            <div className="flex flex-wrap gap-1.5">
              <button type="button" onClick={() => setAngle('tous')} className={chip(angle === 'tous')}>Tous les angles</button>
              {ANGLES.map((a) => (
                <button key={a} type="button" onClick={() => setAngle(a)} className={chip(angle === a)}>{a}</button>
              ))}
            </div>
          </div>

          <Section title={`${list.length} question${list.length > 1 ? 's' : ''}`}>
            <div className="space-y-4">
              {groups.map(([pid, qs]) => {
                const p = byProblem.get(pid)!
                return (
                  <article key={pid} className="rounded-2xl border border-line bg-surface p-4">
                    <div className="flex flex-wrap items-baseline justify-between gap-2">
                      <div className="text-[14px] font-semibold">{p.title}</div>
                      <span className="rounded-md px-2 py-0.5 text-[10.5px] text-white" style={{ background: PILLARS[p.pillar].color }}>{PILLARS[p.pillar].short} · {p.id}</span>
                    </div>
                    <p className="mt-1 text-[12px] leading-relaxed text-ink-3">{p.situation}</p>
                    <ul className="mt-3 divide-y divide-line">
                      {qs.map((v) => {
                        const on = sel.includes(v.id)
                        return (
                          <li key={v.id}>
                            <button type="button" onClick={() => toggle(v.id)} className="flex w-full items-start gap-3 py-2 text-left">
                              <span className={`mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-md border ${on ? 'border-ink bg-ink text-surface' : 'border-line-strong'}`}>{on && <Check size={13} />}</span>
                              <span className="flex-1 text-[14px] leading-snug">{v.q}</span>
                              <span className="shrink-0 rounded-md bg-surface-2 px-2 py-0.5 text-[10.5px] text-ink-3">{v.angle}</span>
                            </button>
                          </li>
                        )
                      })}
                    </ul>
                    {(p.pillar === 'E' || p.pillar === 'F') && <p className="mt-2 text-[11.5px] text-ink-3">Sujet sur le cabinet : à traiter uniquement avec des informations réelles (équipe, process, exemples anonymisés validés).</p>}
                  </article>
                )
              })}
            </div>
          </Section>
        </div>

        <aside className="xl:sticky xl:top-2 xl:self-start">
          <div className="rounded-2xl border border-line bg-surface p-4">
            <div className="flex items-baseline justify-between">
              <div className="text-[14px] font-semibold">Sélection de Tiziana</div>
              <span className="text-[12px] text-ink-3">{chosen.length} question{chosen.length > 1 ? 's' : ''}</span>
            </div>
            {chosen.length === 0 ? (
              <p className="mt-2 text-[12.5px] text-ink-3">Coche les questions auxquelles tu veux répondre en vidéo. La liste se garde dans ce navigateur.</p>
            ) : (
              <ol className="mt-2 max-h-[60vh] space-y-1.5 overflow-y-auto pr-1 text-[12.5px]">
                {chosen.map((v, i) => (
                  <li key={v.id} className="flex gap-2">
                    <span className="text-ink-3">{i + 1}.</span>
                    <span className="flex-1">{v.q}</span>
                    <button type="button" onClick={() => toggle(v.id)} aria-label="Retirer" className="text-ink-3 hover:text-ink">×</button>
                  </li>
                ))}
              </ol>
            )}
            <div className="mt-3 flex gap-2">
              <button type="button" disabled={!chosen.length} onClick={copy} className="flex flex-1 items-center justify-center gap-1.5 rounded-lg border border-line px-3 py-1.5 text-[12.5px] disabled:opacity-40">
                {copied ? <Check size={13} /> : <Copy size={13} />} {copied ? 'Copié' : 'Copier la liste'}
              </button>
              <button type="button" disabled={!chosen.length} onClick={() => setSel([])} className="flex items-center gap-1.5 rounded-lg border border-line px-3 py-1.5 text-[12.5px] disabled:opacity-40">
                <Trash2 size={13} /> Vider
              </button>
            </div>
          </div>
        </aside>
      </div>
    </Page>
  )
}
