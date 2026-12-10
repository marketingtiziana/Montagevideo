import { Check, ChevronDown, ChevronUp, Plus, RefreshCw, Trash2 } from 'lucide-react'
import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import { Page } from '../components/AppShell'
import { formatsTournage } from '../lib/seed/formatsTournage'
import { inspirationVideos } from '../lib/seed/inspirationVideos'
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
const VID = new Map(inspirationVideos.map((v) => [v.id, v]))
const BASE = import.meta.env.BASE_URL

const fmt = (d: string) => new Date(d).toLocaleDateString('fr-FR', { day: '2-digit', month: 'short' })

export default function ShootTodo() {
  const [items, setItems] = useState<Todo[]>([])
  const [err, setErr] = useState('')
  const [title, setTitle] = useState('')
  const [brand, setBrand] = useState<'fn' | 'tz'>('fn')
  const [prio, setPrio] = useState(2)
  const [note, setNote] = useState('')
  const [filter, setFilter] = useState<'all' | 'fn' | 'tz'>('all')
  const [showDone, setShowDone] = useState(true)
  const [open, setOpen] = useState<Set<string>>(new Set())
  /* smartphone : glisser une ligne vers la droite pour la cocher */
  const [drag, setDrag] = useState<{ id: string; x: number } | null>(null)
  const touch = useRef<{ id: string; x0: number; y0: number; lock?: 'h' | 'v' } | null>(null)
  const [addOpen, setAddOpen] = useState(false)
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
  const onStart = (t: Todo, e: React.TouchEvent) => {
    touch.current = { id: t.id, x0: e.touches[0].clientX, y0: e.touches[0].clientY }
  }
  const onMove = (e: React.TouchEvent) => {
    const c = touch.current
    if (!c) return
    const dx = e.touches[0].clientX - c.x0
    const dy = e.touches[0].clientY - c.y0
    if (!c.lock && (Math.abs(dx) > 8 || Math.abs(dy) > 8)) c.lock = Math.abs(dx) > Math.abs(dy) ? 'h' : 'v'
    if (c.lock === 'h') setDrag({ id: c.id, x: Math.max(0, Math.min(dx, 140)) })
  }
  const onEnd = (t: Todo) => {
    if (drag && drag.id === t.id && drag.x > 90) toggleDone(t)
    setDrag(null)
    touch.current = null
  }

  const row = (t: Todo) => {
    const p = PRIO.find((x) => x.id === t.priority) ?? PRIO[1]
    const dx = drag?.id === t.id ? drag.x : 0
    return (
      <li key={t.id} className="relative overflow-hidden border-b border-line last:border-b-0" data-todo>
        <div className={`absolute inset-y-0 left-0 flex items-center gap-1.5 px-4 text-[13px] font-semibold text-white lg:hidden ${t.done ? 'bg-[#6b5a14]' : 'bg-[#1f6b3a]'}`} style={{ width: Math.max(dx, 0), opacity: dx ? 1 : 0 }} aria-hidden>
          {dx > 60 && (t.done ? '↺ À tourner' : '✓ Tourné')}
        </div>
      <div
        className="group relative flex items-start gap-3 bg-surface px-1 py-2.5 max-lg:py-3"
        style={{ transform: dx ? `translateX(${dx}px)` : undefined, transition: dx ? 'none' : 'transform .2s' }}
        onTouchStart={(e) => onStart(t, e)}
        onTouchMove={onMove}
        onTouchEnd={() => onEnd(t)}
      >
        <button
          type="button"
          onClick={() => toggleDone(t)}
          aria-label={t.done ? 'Marquer comme à tourner' : 'Marquer comme tourné'}
          className={`mt-0.5 flex h-[18px] w-[18px] max-lg:h-[22px] max-lg:w-[22px] shrink-0 items-center justify-center rounded-[5px] border transition-colors ${t.done ? 'border-ink bg-ink text-surface' : 'border-line-strong bg-surface hover:border-ink'}`}
        >
          {t.done && <Check size={12} strokeWidth={3} />}
        </button>
        {t.source && VID.get(t.source)?.poster && (
          <Link to="/videos-inspiration" title="Voir la vidéo" className="shrink-0">
            <img src={BASE + VID.get(t.source)!.poster} alt="" className={`h-14 w-8 rounded object-cover ${t.done ? 'opacity-50' : ''}`} />
          </Link>
        )}
        <div className="min-w-0 flex-1">
          <div className={`text-[14px] leading-snug ${t.done ? 'text-ink-3 line-through decoration-ink-3' : 'text-ink'}`}>{t.title}</div>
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
        <button type="button" onClick={() => del(t.id)} aria-label="Supprimer" className="flex h-7 w-7 items-center justify-center rounded text-ink-3 opacity-0 hover:text-red-600 group-hover:opacity-100 max-lg:opacity-50">
          <Trash2 size={13} />
        </button>
      </div>
      </li>
    )
  }

  return (
    <Page>
      <div className="hidden lg:block">
        <PageHeader eyebrow="Prioritaire" title="À tourner" description="Les contenus à tourner, du plus urgent au moins urgent. Coche un contenu quand il est tourné : il passe barré en bas de la liste. Liste partagée avec toute l’équipe." />
      </div>
      <p className="mb-3 text-[12px] text-ink-3 lg:hidden">Glisse un contenu vers la droite (ou touche la case) quand il est tourné.</p>
      {err && <p className="mb-3 text-[13px] text-red-600">{err}</p>}

      <div className="card mb-6 hidden p-3 lg:block">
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

      {/* smartphone : ajout en bas de l’écran */}
      <div className="h-24 lg:hidden" />
      <div className="fixed inset-x-0 bottom-0 z-20 border-t border-line bg-surface px-3 pb-[max(12px,env(safe-area-inset-bottom))] pt-2.5 lg:hidden" data-addbar>
        {addOpen && (
          <div className="mb-2.5 space-y-2 text-[12.5px]">
            <div className="flex rounded-lg bg-surface-3 p-0.5">
              {PRIO.map((p) => (
                <button key={p.id} type="button" onClick={() => setPrio(p.id)} className={`flex flex-1 items-center justify-center gap-1.5 rounded-md py-1.5 ${prio === p.id ? 'bg-surface font-semibold text-ink shadow-sm' : 'text-ink-3'}`}>
                  <span className="h-1.5 w-1.5 rounded-full" style={{ background: p.dot }} />
                  {p.label}
                </button>
              ))}
            </div>
            <div className="flex rounded-lg bg-surface-3 p-0.5">
              {(['fn', 'tz'] as const).map((b) => (
                <button key={b} type="button" onClick={() => setBrand(b)} className={`flex-1 rounded-md py-1.5 ${brand === b ? 'bg-surface font-semibold text-ink shadow-sm' : 'text-ink-3'}`}>
                  {BRAND[b]}
                </button>
              ))}
            </div>
          </div>
        )}
        <div className="flex gap-2">
          <input
            className="h-11 min-w-0 flex-1 rounded-xl border border-line bg-surface px-3 text-[15px]"
            placeholder="Ajouter un contenu…"
            value={title}
            onFocus={() => setAddOpen(true)}
            onChange={(e) => setTitle(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && add()}
            maxLength={200}
          />
          <button type="button" onClick={() => (title.trim() ? add() : setAddOpen((o) => !o))} aria-label="Ajouter" className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl bg-ink text-surface">
            <Plus size={20} />
          </button>
        </div>
      </div>
    </Page>
  )
}
