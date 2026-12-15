import { Check, ChevronDown, ChevronRight, ChevronUp, Clapperboard, Plus, RefreshCw, Trash2, X } from 'lucide-react'
import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import { Page } from '../components/AppShell'
import { formatsTournage } from '../lib/seed/formatsTournage'
import { GuideButton, GuidePanel, hasGuide } from '../components/ShootGuide'
import { ALL_REACT, REACT_KINDS } from '../lib/seed/inspirationVideos'
import { PageHeader } from '../components/ui'

/* À tourner : to-do partagée des contenus à tourner, triée par priorité. Cocher un contenu le barre (tourné).
   Stockage : table public.shoot_todo (Supabase, projet marketing), lisible et modifiable avec la clé publique. */

const API = 'https://rscnqkmeczicigxvgtxf.supabase.co/rest/v1/shoot_todo'
const KEY = 'sb_publishable_ZRFyPyUJEUMWpaxnESChaA_j3EZGLV2'
const H = { apikey: KEY, 'Content-Type': 'application/json' }

const PRIO = [
  { id: 1, label: 'Urgent', dot: '#c2410c' },
  { id: 2, label: 'Normal', dot: '#a16207' },
  { id: 3, label: 'Plus tard', dot: '#9ca3af' },
] as const
const BRAND: Record<string, string> = { fn: 'Fynovates', tz: 'Tiziana' }

interface TodoItem { q: string; format: string | null; subs: string[]; done?: boolean }
interface Todo { id: string; created_at: string; title: string; brand: string; priority: number; note: string | null; done: boolean; done_at: string | null; source?: string | null; items?: TodoItem[] | null }
const FMT = new Map(formatsTournage.map((f) => [f.id, f]))
const VID = new Map(ALL_REACT.map((v) => [v.id, { ...v, poster: v.kind === 'commentaire' ? v.file : v.poster }]))
const vidPath = (id: string) => REACT_KINDS[VID.get(id)?.kind ?? 'video'].path
const BASE = import.meta.env.BASE_URL

const fmt = (d: string) => new Date(d).toLocaleDateString('fr-FR', { day: '2-digit', month: 'short' })

export default function ShootTodo() {
  const [guide, setGuide] = useState<string | null>(null)
  const [items, setItems] = useState<Todo[]>([])
  const [err, setErr] = useState('')
  const [title, setTitle] = useState('')
  const [brand, setBrand] = useState<'fn' | 'tz'>('fn')
  const [prio, setPrio] = useState(2)
  const [note, setNote] = useState('')
  const [filter, setFilter] = useState<'all' | 'fn' | 'tz'>('all')
  const [showDone, setShowDone] = useState(true)
  const [open, setOpen] = useState<Set<string>>(new Set())
  /* smartphone : onglets en bas et fiche qui monte du bas */
  const [tab, setTab] = useState<'todo' | 'add' | 'done'>('todo')
  const [sheet, setSheet] = useState<string | null>(null)
  const grab = useRef<number | null>(null)
  const [pull, setPull] = useState(0)
  const flip = (id: string) => setOpen((o) => { const n = new Set(o); if (n.has(id)) n.delete(id); else n.add(id); return n })

  const load = useCallback(async () => {
    try {
      const r = await fetch(`${API}?select=*&order=priority.asc,created_at.asc`, { headers: H })
      if (!r.ok) throw new Error()
      setItems(await r.json())
      setErr('')
    } catch {
      setErr('Chargement impossible pour le moment.')
    }
  }, [])
  useEffect(() => {
    load()
  }, [load])

  const patch = async (id: string, body: Partial<Todo>) => {
    setItems((xs) => xs.map((x) => (x.id === id ? { ...x, ...body } : x)))
    const r = await fetch(`${API}?id=eq.${id}`, { method: 'PATCH', headers: H, body: JSON.stringify(body) })
    if (!r.ok) setErr('Modification non enregistrée, réessaie.')
    load()
  }
  const add = async () => {
    if (!title.trim()) return
    const r = await fetch(API, { method: 'POST', headers: H, body: JSON.stringify({ title: title.trim(), brand, priority: prio, note: note.trim() || null }) })
    if (!r.ok) return setErr('Ajout impossible, réessaie.')
    setTitle('')
    setNote('')
    load()
  }
  const del = async (id: string) => {
    if (!confirm('Supprimer ce contenu de la liste ?')) return
    await fetch(`${API}?id=eq.${id}`, { method: 'DELETE', headers: H })
    load()
  }

  const visible = useMemo(() => items.filter((x) => filter === 'all' || x.brand === filter), [items, filter])
  const todo = visible.filter((x) => !x.done)
  const done = visible.filter((x) => x.done).sort((a, b) => (b.done_at ?? '').localeCompare(a.done_at ?? ''))

  const toggleDone = (t: Todo) => patch(t.id, { done: !t.done, done_at: t.done ? null : new Date().toISOString() })
  const row = (t: Todo) => {
    const p = PRIO.find((x) => x.id === t.priority) ?? PRIO[1]
    return (
      <li key={t.id} className="border-b border-line last:border-b-0" data-todo>
      <div className="group flex items-start gap-3 px-1 py-2.5">
        <button
          type="button"
          onClick={() => toggleDone(t)}
          aria-label={t.done ? 'Marquer comme à tourner' : 'Marquer comme tourné'}
          className={`mt-0.5 flex h-[18px] w-[18px] shrink-0 items-center justify-center rounded-[5px] border transition-colors ${t.done ? 'border-ink bg-ink text-surface' : 'border-line-strong bg-surface hover:border-ink'}`}
        >
          {t.done && <Check size={12} strokeWidth={3} />}
        </button>
        {t.source && VID.get(t.source)?.poster && (
          <Link to={vidPath(t.source)} title="Voir le contenu" className="shrink-0">
            <img src={BASE + VID.get(t.source)!.poster} alt="" className={`h-14 w-8 rounded object-cover ${t.done ? 'opacity-50' : ''}`} />
          </Link>
        )}
        <div className="min-w-0 flex-1">
          <div className="flex flex-wrap items-center gap-x-2.5 gap-y-1.5">
            <div className={`text-[14px] leading-snug ${t.done ? 'text-ink-3 line-through decoration-ink-3' : 'text-ink'}`}>{t.title}</div>
            {hasGuide(t.items) && <GuideButton open={guide === t.id} onClick={() => setGuide(guide === t.id ? null : t.id)} />}
          </div>
          <div className="mt-0.5 flex flex-wrap items-center gap-x-2 text-[11.5px] text-ink-3">
            <span>{BRAND[t.brand]}</span>
            {t.note && <span>· {t.note}</span>}
            {t.done && t.done_at && <span>· tourné le {fmt(t.done_at)}</span>}
            {!!t.items?.length && (
              <button type="button" onClick={() => flip(t.id)} className="inline-flex items-center gap-0.5 font-medium text-ink-2 hover:text-ink" data-expand>
                · {open.has(t.id) ? 'Masquer' : 'Voir'} les questions ({t.items.filter((x) => x.done).length}/{t.items.length})
                {open.has(t.id) ? <ChevronUp size={12} /> : <ChevronDown size={12} />}
              </button>
            )}
          </div>
          {guide === t.id && hasGuide(t.items) && <GuidePanel title={t.title} items={t.items!} />}
          {!!t.items?.length && open.has(t.id) && (
            <ol className="mt-2 space-y-2.5 border-l border-line pl-3">
              {t.items.map((it, i) => {
                const f = it.format ? FMT.get(it.format) : undefined
                return (
                  <li key={i} className="flex items-start gap-2.5" data-item>
                    <button
                      type="button"
                      onClick={() => patch(t.id, { items: t.items!.map((x, j) => (j === i ? { ...x, done: !x.done } : x)) })}
                      aria-label={it.done ? 'Marquer comme à tourner' : 'Marquer comme tourné'}
                      className={`mt-0.5 flex h-4 w-4 shrink-0 items-center justify-center rounded-[4px] border ${it.done ? 'border-ink bg-ink text-surface' : 'border-line-strong bg-surface hover:border-ink'}`}
                    >
                      {it.done && <Check size={10} strokeWidth={3} />}
                    </button>
                    <div className="min-w-0 flex-1">
                      <div className="flex flex-wrap items-start justify-between gap-x-2 gap-y-1">
                        <span className={`flex-1 text-[13px] leading-snug ${it.done ? 'text-ink-3 line-through' : 'text-ink'}`}>{it.q}</span>
                        {f && (
                          <Link to={`/formats-tournage#${f.id}`} className="shrink-0 rounded border border-line px-1.5 py-0.5 text-[10.5px] text-ink-2 hover:text-ink">
                            {f.n} {f.name}
                          </Link>
                        )}
                      </div>
                      {!it.done && it.subs.length > 0 && (
                        <ul className="mt-1 space-y-0.5 text-[12px] text-ink-3">
                          {it.subs.map((s, k) => (
                            <li key={k}>– {s}</li>
                          ))}
                        </ul>
                      )}
                    </div>
                  </li>
                )
              })}
            </ol>
          )}
        </div>
        {!t.done && (
          <div className="flex items-center gap-0.5 opacity-60 group-hover:opacity-100">
            <span className="mr-1 hidden items-center gap-1 text-[11px] text-ink-3 sm:flex">
              <span className="h-1.5 w-1.5 rounded-full" style={{ background: p.dot }} />
              {p.label}
            </span>
            <button type="button" disabled={t.priority === 1} onClick={() => patch(t.id, { priority: t.priority - 1 })} aria-label="Monter la priorité" className="flex h-7 w-7 items-center justify-center rounded text-ink-3 hover:bg-surface-3 hover:text-ink disabled:opacity-30">
              <ChevronUp size={14} />
            </button>
            <button type="button" disabled={t.priority === 3} onClick={() => patch(t.id, { priority: t.priority + 1 })} aria-label="Baisser la priorité" className="flex h-7 w-7 items-center justify-center rounded text-ink-3 hover:bg-surface-3 hover:text-ink disabled:opacity-30">
              <ChevronDown size={14} />
            </button>
          </div>
        )}
        <button type="button" onClick={() => del(t.id)} aria-label="Supprimer" className="flex h-7 w-7 items-center justify-center rounded text-ink-3 opacity-0 hover:text-red-600 group-hover:opacity-100">
          <Trash2 size={13} />
        </button>
      </div>
      </li>
    )
  }

  /* ---------- smartphone (proposition C) : liste compacte, fiche qui monte du bas, onglets ---------- */
  const qCount = (t: Todo) => (t.items?.length ? `${t.items.filter((x) => x.done).length}/${t.items.length} questions` : t.note ?? '')
  const PCHIP: Record<number, string> = { 1: 'bg-[#fde8e6] text-[#b42318]', 2: 'bg-[#fbf1dc] text-[#8a5a0b]', 3: 'bg-surface-3 text-ink-3' }
  const cur = sheet ? items.find((x) => x.id === sheet) : undefined
  const closeSheet = () => { setSheet(null); setPull(0) }

  const mRow = (t: Todo) => {
    const p = PRIO.find((x) => x.id === t.priority) ?? PRIO[1]
    const poster = t.source ? VID.get(t.source)?.poster : undefined
    return (
      <li key={t.id} className="flex items-center gap-3 border-b border-line px-3 last:border-b-0" data-mrow>
        <button
          type="button"
          onClick={() => toggleDone(t)}
          aria-label={t.done ? 'Remettre à tourner' : 'Marquer comme tourné'}
          className={`flex h-[26px] w-[26px] shrink-0 items-center justify-center rounded-lg border-2 ${t.done ? 'border-[#1f6b3a] bg-[#1f6b3a] text-white' : 'border-line-strong bg-surface'}`}
        >
          {t.done && <Check size={15} strokeWidth={3} />}
        </button>
        <button type="button" onClick={() => setSheet(t.id)} className="flex min-w-0 flex-1 items-center gap-3 py-3 text-left" data-open>
          {poster && <img src={BASE + poster} alt="" className={`h-11 w-8 shrink-0 rounded-md object-cover ${t.done ? 'opacity-50' : ''}`} />}
          <span className="min-w-0 flex-1">
            <span className={`line-clamp-2 text-[14.5px] font-semibold leading-snug ${t.done ? 'text-ink-3 line-through' : 'text-ink'}`}>{t.title}</span>
            <span className="mt-0.5 block truncate text-[12px] text-ink-3">
              {BRAND[t.brand]}
              {qCount(t) && ` · ${qCount(t)}`}
              {t.done && t.done_at && ` · tourné le ${fmt(t.done_at)}`}
            </span>
          </span>
          {!t.done && <span className={`shrink-0 rounded-full px-2 py-0.5 text-[11px] font-semibold ${PCHIP[p.id]}`}>{p.label}</span>}
          <ChevronRight size={16} className="shrink-0 text-ink-3" />
        </button>
      </li>
    )
  }

  const seg = (active: boolean) => `flex-1 rounded-lg py-2 text-[13.5px] ${active ? 'bg-surface font-semibold text-ink shadow-sm' : 'text-ink-3'}`

  const mobile = () => (
    <div className="lg:hidden" data-mobile>
      {err && <p className="mb-3 text-[13px] text-red-600">{err}</p>}

      {tab !== 'add' && (
        <>
          <div className="mb-3 flex items-center gap-1.5 text-[12.5px]">
            {(['all', 'fn', 'tz'] as const).map((f) => (
              <button key={f} type="button" onClick={() => setFilter(f)} className={`rounded-full border px-3 py-1 ${filter === f ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2'}`}>
                {f === 'all' ? 'Tout' : BRAND[f]}
              </button>
            ))}
            <button type="button" onClick={load} aria-label="Actualiser" className="ml-auto flex h-8 w-8 items-center justify-center rounded-full text-ink-3">
              <RefreshCw size={15} />
            </button>
          </div>
          {(tab === 'todo' ? todo : done).length === 0 ? (
            <p className="card p-5 text-center text-[13.5px] text-ink-3">
              {tab === 'todo' ? (items.length ? 'Tout est tourné 🎉' : 'Rien à tourner pour l’instant.') : 'Rien de tourné pour l’instant.'}
            </p>
          ) : (
            <ul className="card overflow-hidden">{(tab === 'todo' ? todo : done).map(mRow)}</ul>
          )}
          {tab === 'todo' && <p className="mt-2.5 text-center text-[11.5px] text-ink-3">Touche un contenu pour voir ses questions et le modifier.</p>}
        </>
      )}

      {tab === 'add' && (
        <div className="space-y-3" data-addform>
          <h2 className="text-[19px] font-semibold">Ajouter un contenu</h2>
          <textarea
            className="min-h-[88px] w-full rounded-xl border border-line bg-surface p-3 text-[15px]"
            placeholder="Ex. : vidéo réaction, vidéo académique sur…"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            maxLength={200}
          />
          <div className="text-[11px] font-semibold uppercase tracking-[0.1em] text-ink-3">Priorité</div>
          <div className="flex rounded-xl bg-surface-3 p-1">
            {PRIO.map((p) => (
              <button key={p.id} type="button" onClick={() => setPrio(p.id)} className={seg(prio === p.id)}>{p.label}</button>
            ))}
          </div>
          <div className="text-[11px] font-semibold uppercase tracking-[0.1em] text-ink-3">Compte</div>
          <div className="flex rounded-xl bg-surface-3 p-1">
            {(['fn', 'tz'] as const).map((b) => (
              <button key={b} type="button" onClick={() => setBrand(b)} className={seg(brand === b)}>{BRAND[b]}</button>
            ))}
          </div>
          <input className="h-11 w-full rounded-xl border border-line bg-surface px-3 text-[14px]" placeholder="Note (facultatif) : format, plateforme, lieu…" value={note} onChange={(e) => setNote(e.target.value)} maxLength={500} />
          <button
            type="button"
            disabled={!title.trim()}
            onClick={async () => { await add(); setTab('todo') }}
            className="flex h-[52px] w-full items-center justify-center gap-2 rounded-2xl bg-ink text-[16px] font-semibold text-surface disabled:opacity-40"
          >
            <Plus size={18} /> Ajouter à la liste
          </button>
        </div>
      )}

      <div className="h-28" />

      {/* onglets */}
      <nav className="fixed inset-x-0 bottom-0 z-30 flex border-t border-line bg-surface pb-[max(8px,env(safe-area-inset-bottom))] pt-1.5" data-tabs>
        {([
          ['todo', <Clapperboard key="i" size={21} />, `À tourner (${todo.length})`],
          ['add', <Plus key="i" size={22} />, 'Ajouter'],
          ['done', <Check key="i" size={21} />, `Tournés (${done.length})`],
        ] as const).map(([k, icon, label]) => (
          <button key={k} type="button" onClick={() => { setTab(k); closeSheet() }} className={`flex flex-1 flex-col items-center gap-0.5 py-1 text-[11.5px] ${tab === k ? 'font-semibold text-ink' : 'text-ink-3'}`} data-tab={k}>
            {icon}
            {label}
          </button>
        ))}
      </nav>

      {/* fiche qui monte du bas */}
      {cur && (
        <>
          <div className="fixed inset-0 z-40 bg-[rgb(17_17_20/0.45)]" onClick={closeSheet} />
          <div
            className="fixed inset-x-0 bottom-0 z-50 flex max-h-[88vh] flex-col rounded-t-[22px] bg-surface shadow-[0_-8px_30px_rgba(0,0,0,0.2)]"
            style={{ transform: pull ? `translateY(${pull}px)` : undefined, transition: pull ? 'none' : 'transform .2s' }}
            data-sheet
          >
            <div
              className="flex shrink-0 items-center px-4 pb-1 pt-2.5"
              onTouchStart={(e) => { grab.current = e.touches[0].clientY }}
              onTouchMove={(e) => { if (grab.current != null) setPull(Math.max(0, e.touches[0].clientY - grab.current)) }}
              onTouchEnd={() => { if (pull > 90) closeSheet(); else setPull(0); grab.current = null }}
            >
              <span className="w-8" />
              <span className="mx-auto h-[5px] w-10 rounded-full bg-line-strong" />
              <button type="button" onClick={closeSheet} aria-label="Fermer" className="flex h-8 w-8 items-center justify-center rounded-full bg-surface-3 text-ink-2">
                <X size={16} />
              </button>
            </div>
            <div className="min-h-0 flex-1 overflow-y-auto px-[18px] pb-3">
              <div className="mb-2 flex flex-wrap items-center gap-1.5 text-[11.5px] font-semibold">
                <span className="rounded-full bg-surface-3 px-2.5 py-0.5 text-ink-2">{BRAND[cur.brand]}</span>
                {cur.done ? <span className="rounded-full bg-[#e3f1e8] px-2.5 py-0.5 text-[#1f6b3a]">Tourné{cur.done_at ? ` le ${fmt(cur.done_at)}` : ''}</span> : <span className={`rounded-full px-2.5 py-0.5 ${PCHIP[cur.priority]}`}>{PRIO.find((x) => x.id === cur.priority)?.label}</span>}
              </div>
              <h2 className="text-[19px] font-bold leading-snug">{cur.title}</h2>
              {hasGuide(cur.items) && (
                <div className="mt-2.5">
                  <GuideButton big open={guide === cur.id} onClick={() => setGuide(guide === cur.id ? null : cur.id)} />
                  {guide === cur.id && <GuidePanel big title={cur.title} items={cur.items!} />}
                </div>
              )}
              {cur.note && <p className="mt-1 text-[12.5px] text-ink-3">{cur.note}</p>}
              {cur.source && VID.get(cur.source) && (
                <Link to={vidPath(cur.source)} className="mt-3 flex items-center gap-3 rounded-xl border border-line p-2">
                  {VID.get(cur.source)!.poster && <img src={BASE + VID.get(cur.source)!.poster} alt="" className="h-14 w-10 rounded-md object-cover" />}
                  <span className="flex-1 text-[13px] font-medium">Voir le contenu auquel réagir</span>
                  <ChevronRight size={16} className="text-ink-3" />
                </Link>
              )}
              {!!cur.items?.length && (
                <ol className="mt-3 space-y-3">
                  {cur.items.map((it, i) => {
                    const f = it.format ? FMT.get(it.format) : undefined
                    return (
                      <li key={i} className="flex items-start gap-3" data-sitem>
                        <button
                          type="button"
                          onClick={() => patch(cur.id, { items: cur.items!.map((x, j) => (j === i ? { ...x, done: !x.done } : x)) })}
                          aria-label={it.done ? 'Marquer comme à tourner' : 'Marquer comme tourné'}
                          className={`mt-0.5 flex h-[22px] w-[22px] shrink-0 items-center justify-center rounded-md border-2 ${it.done ? 'border-[#1f6b3a] bg-[#1f6b3a] text-white' : 'border-line-strong bg-surface'}`}
                        >
                          {it.done && <Check size={13} strokeWidth={3} />}
                        </button>
                        <div className="min-w-0 flex-1">
                          <div className={`text-[14.5px] leading-snug ${it.done ? 'text-ink-3 line-through' : 'text-ink'}`}>{it.q}</div>
                          {f && (
                            <Link to={`/formats-tournage#${f.id}`} className="mt-1 inline-flex items-center gap-0.5 text-[12px] text-ink-2 underline-offset-2">
                              Format : {f.name} <ChevronRight size={12} />
                            </Link>
                          )}
                          {!it.done && it.subs.length > 0 && (
                            <ul className="mt-1 space-y-0.5 text-[12.5px] text-ink-3">
                              {it.subs.map((x, k) => <li key={k}>– {x}</li>)}
                            </ul>
                          )}
                        </div>
                      </li>
                    )
                  })}
                </ol>
              )}
              {!cur.done && (
                <>
                  <div className="mt-4 text-[11px] font-semibold uppercase tracking-[0.1em] text-ink-3">Priorité</div>
                  <div className="mt-1.5 flex rounded-xl bg-surface-3 p-1">
                    {PRIO.map((p) => (
                      <button key={p.id} type="button" onClick={() => patch(cur.id, { priority: p.id })} className={seg(cur.priority === p.id)}>{p.label}</button>
                    ))}
                  </div>
                </>
              )}
            </div>
            <div className="flex shrink-0 gap-2 border-t border-line px-[18px] pb-[max(14px,env(safe-area-inset-bottom))] pt-3">
              <button
                type="button"
                onClick={() => { toggleDone(cur); closeSheet() }}
                className={`flex h-[52px] flex-1 items-center justify-center gap-2 rounded-2xl text-[16px] font-semibold ${cur.done ? 'border border-line bg-surface text-ink' : 'bg-[#1f6b3a] text-white'}`}
                data-markdone
              >
                {cur.done ? '↺ Remettre à tourner' : <><Check size={18} strokeWidth={3} /> Marquer tourné</>}
              </button>
              <button type="button" onClick={async () => { await del(cur.id); closeSheet() }} aria-label="Supprimer" className="flex h-[52px] w-[52px] items-center justify-center rounded-2xl border border-line text-red-600">
                <Trash2 size={18} />
              </button>
            </div>
          </div>
        </>
      )}
    </div>
  )

  return (
    <Page>
      {mobile()}
      <div className="hidden lg:block">
        <PageHeader eyebrow="Espace Tiziana" title="À tourner" description="Les contenus à tourner, du plus urgent au moins urgent. Coche un contenu quand il est tourné : il passe barré en bas de la liste. Liste partagée avec toute l’équipe." />
      {err && <p className="mb-3 text-[13px] text-red-600">{err}</p>}

      <div className="card mb-6 p-3">
        <div className="flex gap-2">
          <input
            className="h-9 min-w-0 flex-1 rounded-md border border-line bg-surface px-3 text-[13.5px]"
            placeholder="Ajouter un contenu à tourner…"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && add()}
            maxLength={200}
          />
          <button type="button" onClick={add} className="inline-flex h-9 items-center gap-1.5 rounded-md bg-ink px-3.5 text-[13px] font-medium text-surface">
            <Plus size={14} /> Ajouter
          </button>
        </div>
        <div className="mt-2 flex flex-wrap items-center gap-2 text-[12px]">
          <div className="flex rounded-md border border-line p-0.5">
            {PRIO.map((p) => (
              <button key={p.id} type="button" onClick={() => setPrio(p.id)} className={`flex items-center gap-1.5 rounded px-2 py-1 ${prio === p.id ? 'bg-surface-3 font-medium text-ink' : 'text-ink-3'}`}>
                <span className="h-1.5 w-1.5 rounded-full" style={{ background: p.dot }} />
                {p.label}
              </button>
            ))}
          </div>
          <div className="flex rounded-md border border-line p-0.5">
            {(['fn', 'tz'] as const).map((b) => (
              <button key={b} type="button" onClick={() => setBrand(b)} className={`rounded px-2 py-1 ${brand === b ? 'bg-surface-3 font-medium text-ink' : 'text-ink-3'}`}>
                {BRAND[b]}
              </button>
            ))}
          </div>
          <input className="h-7 min-w-[160px] flex-1 rounded-md border border-line bg-surface px-2.5 text-[12px]" placeholder="Note (facultatif) : format, plateforme, lieu…" value={note} onChange={(e) => setNote(e.target.value)} maxLength={500} />
        </div>
      </div>

      <div className="mb-2 flex items-center gap-1.5 text-[12px]">
        {(['all', 'fn', 'tz'] as const).map((f) => (
          <button key={f} type="button" onClick={() => setFilter(f)} className={`rounded-full border px-2.5 py-1 ${filter === f ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2'}`}>
            {f === 'all' ? 'Tout' : BRAND[f]}
          </button>
        ))}
        <span className="ml-2 text-ink-3">
          {todo.length} à tourner · {done.length} tourné{done.length > 1 ? 's' : ''}
        </span>
        <button type="button" onClick={load} className="ml-auto inline-flex items-center gap-1 text-ink-3 hover:text-ink">
          <RefreshCw size={12} /> Actualiser
        </button>
      </div>

      <div className="card px-3 py-1">
        {todo.length === 0 ? (
          <p className="py-4 text-center text-[13px] text-ink-3">{items.length ? 'Tout est tourné.' : 'Rien à tourner pour l’instant. Ajoute le premier contenu.'}</p>
        ) : (
          PRIO.map((p) => {
            const group = todo.filter((t) => t.priority === p.id)
            if (!group.length) return null
            return (
              <section key={p.id} className="pt-2">
                <div className="flex items-center gap-1.5 px-1 pb-0.5 text-[11px] font-semibold uppercase tracking-[0.08em] text-ink-3">
                  <span className="h-1.5 w-1.5 rounded-full" style={{ background: p.dot }} />
                  {p.label} <span className="font-normal">({group.length})</span>
                </div>
                <ul>{group.map(row)}</ul>
              </section>
            )
          })
        )}
      </div>

      {done.length > 0 && (
        <div className="mt-6">
          <button type="button" onClick={() => setShowDone((v) => !v)} className="mb-2 inline-flex items-center gap-1 text-[12px] font-medium text-ink-3 hover:text-ink">
            {showDone ? <ChevronDown size={13} /> : <ChevronUp size={13} />} Tournés ({done.length})
          </button>
          {showDone && (
            <div className="card px-3 py-1">
              <ul>{done.map(row)}</ul>
            </div>
          )}
        </div>
      )}

      </div>
    </Page>
  )
}
