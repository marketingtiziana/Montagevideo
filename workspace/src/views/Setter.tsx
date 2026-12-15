import { Activity, CalendarCheck, Check, ChevronDown, ChevronRight, Copy, ExternalLink, MessageSquarePlus, Plus, RefreshCw, Share2, Trash2, Users, Video } from 'lucide-react'
import { useCallback, useEffect, useMemo, useState } from 'react'
import { Page } from '../components/AppShell'
import { PILLARS } from '../lib/constants'
import { problems } from '../lib/seed/problems'
import { SETTER_VIDEOS } from '../lib/seed/setterVideos'
import { PrescripteursContent } from './Prescripteurs'
import SetterRoutine from './SetterRoutine'
import { ROUTINE } from '../lib/seed/setterRoutine'
import { PRESCRIPTEURS } from '../lib/seed/prescripteurs'

/* Espace setter : par catégorie de problématique, la vidéo YouTube à envoyer au prospect,
   et un journal partagé des retours de messagerie : problématiques des prospects et dynamiques de l’audience.
   Stockage : tables public.setter_videos et public.setter_feedback (Supabase, projet marketing). */

const BASE = 'https://rscnqkmeczicigxvgtxf.supabase.co/rest/v1'
const KEY = 'sb_publishable_ZRFyPyUJEUMWpaxnESChaA_j3EZGLV2'
const H = { apikey: KEY, 'Content-Type': 'application/json' }
const NAME_KEY = 'fyn-texture-voter'

type Cat = 'A' | 'B' | 'C' | 'D' | 'S'
const CATS: { id: Cat; label: string; color: string }[] = [
  { id: 'A', label: PILLARS.A.label, color: PILLARS.A.color },
  { id: 'S', label: 'Structuration et création de société', color: 'var(--c-fn)' },
  { id: 'B', label: PILLARS.B.label, color: PILLARS.B.color },
  { id: 'D', label: PILLARS.D.label, color: PILLARS.D.color },
  { id: 'C', label: PILLARS.C.label, color: PILLARS.C.color },
]
const CAT_LABEL: Record<string, string> = { ...Object.fromEntries(CATS.map((c) => [c.id, c.label])), X: 'Autre / hors catégorie' }
const KINDS = [
  { id: 'probleme', label: 'Problème' },
  { id: 'besoin', label: 'Besoin' },
  { id: 'objection', label: 'Objection / frein' },
] as const
const KIND_LABEL: Record<string, string> = Object.fromEntries(KINDS.map((k) => [k.id, k.label]))

interface Vid { id: string; category: string; title: string; url: string; added_by: string; created_at: string }
interface Fb { id: string; created_at: string; author: string | null; category: string; kind: string; body: string }

const isYt = (u: string) => /^https:\/\/(www\.|m\.)?(youtube\.com|youtu\.be)\//i.test(u.trim())
const ytId = (u: string) => u.match(/(?:youtu\.be\/|v=|shorts\/|embed\/|live\/)([\w-]{11})/)?.[1] ?? ''
const fmt = (d: string) => new Date(d).toLocaleDateString('fr-FR', { day: '2-digit', month: 'short', hour: '2-digit', minute: '2-digit' })

function useName() {
  const [name, setName] = useState(() => {
    try {
      return localStorage.getItem(NAME_KEY) || ''
    } catch {
      return ''
    }
  })
  const save = (v: string) => {
    setName(v)
    try {
      localStorage.setItem(NAME_KEY, v)
    } catch {
      /* stockage local indisponible : le prénom n'est simplement pas retenu */
    }
  }
  return [name, save] as const
}

function CopyBtn({ text, label, className = '' }: { text: string; label: string; className?: string }) {
  const [done, setDone] = useState(false)
  return (
    <button
      type="button"
      disabled={!text}
      onClick={async () => {
        try {
          await navigator.clipboard.writeText(text)
          setDone(true)
          setTimeout(() => setDone(false), 1500)
        } catch {
          /* presse-papiers refusé par le navigateur */
        }
      }}
      className={`inline-flex h-8 items-center gap-1.5 rounded-md border px-2.5 text-[12.5px] font-medium disabled:opacity-40 ${done ? 'border-[#1f6b3a] bg-[#1f6b3a] text-white' : 'border-line bg-surface hover:border-line-strong'} ${className}`}
    >
      {done ? <Check size={13} /> : <Copy size={13} />}
      {done ? 'Copié' : label}
    </button>
  )
}

function VideoRow({ title, url, meta, onDelete }: { title: string; url: string; meta?: string; onDelete?: () => void }) {
  const id = ytId(url)
  const canShare = typeof navigator !== 'undefined' && 'share' in navigator
  return (
    <li className="flex items-center gap-3 rounded-md border border-line bg-surface p-2 max-lg:flex-col max-lg:items-stretch max-lg:gap-2.5 max-lg:rounded-xl max-lg:p-2.5" data-video>
      <div className="flex min-w-0 flex-1 items-center gap-3 lg:contents">
        <a href={url} target="_blank" rel="noreferrer" className="block w-[120px] shrink-0 overflow-hidden rounded bg-surface-3 max-lg:w-[112px] max-lg:rounded-lg">
          {id ? <img src={`https://i.ytimg.com/vi/${id}/mqdefault.jpg`} alt="" className="aspect-video w-full object-cover" loading="lazy" /> : <div className="aspect-video" />}
        </a>
        <div className="min-w-0 flex-1 lg:hidden">
          <p className="line-clamp-3 text-[13.5px] font-medium leading-snug">{title}</p>
          {meta && <p className="mt-0.5 text-[11px] text-ink-3">{meta}</p>}
        </div>
      </div>
      {/* smartphone : gros boutons sur toute la largeur */}
      <div className="flex gap-2 lg:hidden">
        <CopyBtn text={url} label="Copier le lien" className="h-11 flex-1 justify-center rounded-lg text-[14px]" />
        {canShare && (
          <button type="button" onClick={() => navigator.share({ title, url }).catch(() => {})} aria-label="Partager" className="flex h-11 w-11 items-center justify-center rounded-lg border border-line bg-surface" data-share>
            <Share2 size={16} />
          </button>
        )}
        <a href={url} target="_blank" rel="noreferrer" aria-label="Ouvrir sur YouTube" className="flex h-11 w-11 items-center justify-center rounded-lg border border-line bg-surface">
          <ExternalLink size={16} />
        </a>
        {onDelete && (
          <button type="button" onClick={onDelete} className="flex h-11 w-9 items-center justify-center text-ink-3" aria-label="Retirer la vidéo">
            <Trash2 size={15} />
          </button>
        )}
      </div>
      <div className="min-w-0 flex-1 max-lg:hidden">
        <p className="line-clamp-2 text-[13px] font-medium leading-snug">{title}</p>
        {meta && <p className="mt-0.5 text-[11px] text-ink-3">{meta}</p>}
        <div className="mt-1.5 flex flex-wrap items-center gap-1.5">
          <CopyBtn text={url} label="Copier le lien" />
          <a href={url} target="_blank" rel="noreferrer" className="inline-flex h-8 items-center gap-1.5 rounded-md px-2 text-[12.5px] text-ink-2 hover:bg-surface-3">
            <ExternalLink size={13} /> Ouvrir
          </a>
          {onDelete && (
            <button type="button" onClick={onDelete} className="ml-auto text-ink-3 hover:text-red-600" aria-label="Retirer la vidéo">
              <Trash2 size={13} />
            </button>
          )}
        </div>
      </div>
    </li>
  )
}

function CategoryCard({ cat, extra, onChange, name, expanded, onToggle }: { cat: (typeof CATS)[number]; extra: Vid[]; onChange: () => void; name: string; expanded: boolean; onToggle: () => void }) {
  const [open, setOpen] = useState(false)
  const [title, setTitle] = useState('')
  const [url, setUrl] = useState('')
  const [err, setErr] = useState('')
  const said = useMemo(() => (cat.id === 'S' ? [] : problems.filter((p) => p.pillar === cat.id).slice(0, 4)), [cat.id])
  const seed = SETTER_VIDEOS.filter((v) => v.category === cat.id)
  const total = seed.length + extra.length

  const add = async () => {
    setErr('')
    if (!title.trim()) return setErr('Indique le titre de la vidéo.')
    if (!isYt(url)) return setErr('Colle un lien YouTube (https://youtube.com/… ou https://youtu.be/…).')
    const r = await fetch(`${BASE}/setter_videos`, { method: 'POST', headers: H, body: JSON.stringify({ category: cat.id, title: title.trim(), url: url.trim(), added_by: name.trim() }) })
    if (!r.ok) return setErr('Enregistrement impossible, réessaie.')
    setTitle('')
    setUrl('')
    setOpen(false)
    onChange()
  }
  const del = async (id: string) => {
    if (!confirm('Retirer cette vidéo ?')) return
    await fetch(`${BASE}/setter_videos?id=eq.${id}`, { method: 'DELETE', headers: H })
    onChange()
  }

  return (
    <article className="card scroll-mt-4 overflow-hidden" data-cat={cat.id} id={`cat-${cat.id}`}>
      <div className="h-1" style={{ background: cat.color }} />
      {/* smartphone : la thématique est un bouton, on la touche pour dérouler ses vidéos */}
      <button type="button" onClick={onToggle} aria-expanded={expanded} className="flex w-full items-center gap-3 px-4 py-3.5 text-left lg:hidden" data-cat-toggle>
        <span className="min-w-0 flex-1">
          <span className="block text-[15px] font-semibold leading-snug" style={{ color: cat.color }}>{cat.label}</span>
          <span className="mt-0.5 block text-[12px] text-ink-3">{total ? `${total} vidéo${total > 1 ? 's' : ''} à envoyer` : 'Pas encore de vidéo'}</span>
        </span>
        <ChevronDown size={20} className={`shrink-0 text-ink-3 transition-transform ${expanded ? 'rotate-180' : ''}`} />
      </button>
      <div className={`space-y-3 p-4 max-lg:border-t max-lg:border-line max-lg:pt-3 ${expanded ? '' : 'max-lg:hidden'}`}>
        <div className="flex items-start justify-between gap-3 max-lg:hidden">
          <h3 className="text-[15px] font-semibold leading-snug" style={{ color: cat.color }}>
            {cat.label}
          </h3>
          <span className="shrink-0 rounded-full bg-surface-3 px-2 py-0.5 text-[11px] text-ink-2">
            {total} vidéo{total > 1 ? 's' : ''}
          </span>
        </div>
        {said.length > 0 && (
          <p className="text-[12.5px] text-ink-2 max-lg:rounded-lg max-lg:bg-surface-2 max-lg:p-2.5">
            <span className="text-ink-3">Quand le prospect parle de : </span>
            {said.map((p) => p.title).join(' · ')}
          </p>
        )}
        {total === 0 ? (
          <div className="flex items-center gap-2 rounded-md border border-dashed border-line p-3 text-[12.5px] text-ink-3">
            <Video size={15} /> Pas encore de vidéo sur la chaîne pour ce sujet.
          </div>
        ) : (
          <ul className="space-y-2">
            {seed.map((v) => (
              <VideoRow key={v.id} title={v.title} url={`https://youtu.be/${v.id}`} />
            ))}
            {extra.map((v) => (
              <VideoRow key={v.id} title={v.title} url={v.url} meta={v.added_by ? `Ajoutée par ${v.added_by}` : undefined} onDelete={() => del(v.id)} />
            ))}
          </ul>
        )}
        {!open ? (
          <button type="button" onClick={() => setOpen(true)} className="inline-flex h-8 items-center gap-1.5 rounded-md px-2 text-[12.5px] text-ink-2 hover:bg-surface-3">
            <Plus size={13} /> Ajouter une vidéo
          </button>
        ) : (
          <div className="space-y-2 rounded-md bg-surface-3 p-3">
            <input className="h-9 w-full rounded-md border border-line bg-surface px-3 text-[13px]" placeholder="Titre de la vidéo" value={title} onChange={(e) => setTitle(e.target.value)} maxLength={200} />
            <input className="h-9 w-full rounded-md border border-line bg-surface px-3 text-[13px]" placeholder="https://youtu.be/…" value={url} onChange={(e) => setUrl(e.target.value)} maxLength={300} />
            {err && <p className="text-[12px] text-red-600">{err}</p>}
            <div className="flex gap-2">
              <button type="button" onClick={add} className="h-8 rounded-md bg-ink px-3 text-[12.5px] font-medium text-surface">
                Ajouter
              </button>
              <button type="button" onClick={() => setOpen(false)} className="h-8 rounded-md px-3 text-[12.5px] text-ink-2 hover:bg-surface-3">
                Annuler
              </button>
            </div>
          </div>
        )}
      </div>
    </article>
  )
}

function NoteBox({ id, title, hint, placeholder, withCategory, items, onAdd, onDelete }: { id: string; title: string; hint: string; placeholder: string; withCategory?: boolean; items: Fb[]; onAdd: (body: string, category: string) => Promise<boolean>; onDelete: (id: string) => void }) {
  const [body, setBody] = useState('')
  const [cat, setCat] = useState('X')
  const [msg, setMsg] = useState('')
  const [filter, setFilter] = useState('all')
  const send = async () => {
    setMsg('')
    if (body.trim().length < 3) return setMsg('Écris ta note.')
    if (!(await onAdd(body.trim(), cat))) return setMsg('Envoi impossible, réessaie.')
    setBody('')
    setMsg('Ajouté.')
  }
  const counts = useMemo(() => {
    const m: Record<string, number> = {}
    for (const f of items) m[f.category] = (m[f.category] ?? 0) + 1
    return m
  }, [items])
  const shown = filter === 'all' ? items : items.filter((f) => f.category === filter)
  return (
    <div id={id} className="scroll-mt-4 space-y-3">
      <div className="card space-y-3 p-4">
        <div>
          <div className="flex items-center gap-2 text-[15px] font-semibold">
            <MessageSquarePlus size={15} /> {title} <span className="font-normal text-ink-3">({items.length})</span>
          </div>
          <p className="mt-0.5 text-[12px] text-ink-3">{hint}</p>
        </div>
        <textarea className="min-h-[96px] w-full rounded-md border border-line bg-surface p-3 text-[13px]" placeholder={placeholder} value={body} onChange={(e) => setBody(e.target.value)} maxLength={2000} />
        <div className="flex gap-2">
          {withCategory && (
            <select className="h-9 min-w-0 flex-1 rounded-md border border-line bg-surface px-2 text-[12.5px] text-ink-2" value={cat} onChange={(e) => setCat(e.target.value)} aria-label="Catégorie (facultatif)">
              <option value="X">Catégorie (facultatif)</option>
              {CATS.map((c) => (
                <option key={c.id} value={c.id}>
                  {c.label}
                </option>
              ))}
            </select>
          )}
          <button type="button" onClick={send} className={`h-9 rounded-md bg-ink px-4 text-[13px] font-medium text-surface ${withCategory ? '' : 'w-full'}`}>
            Ajouter
          </button>
        </div>
        {msg && <p className="text-[12px] text-ink-2">{msg}</p>}
      </div>
      {withCategory && items.length > 0 && (
        <div className="flex flex-wrap gap-1.5">
          {['all', ...CATS.map((c) => c.id), 'X'].map((c) => (
            <button key={c} type="button" onClick={() => setFilter(c)} className={`rounded-full border px-2.5 py-1 text-[12px] ${filter === c ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2'}`}>
              {c === 'all' ? `Tous (${items.length})` : `${c === 'X' ? 'Sans catégorie' : CAT_LABEL[c].split(',')[0]} (${counts[c] ?? 0})`}
            </button>
          ))}
        </div>
      )}
      {shown.length === 0 ? (
        <p className="card p-4 text-[13px] text-ink-3">Rien pour l’instant.</p>
      ) : (
        <ul className="space-y-2">
          {shown.map((f) => (
            <li key={f.id} className="card p-3" data-feedback>
              <div className="flex flex-wrap items-center gap-2 text-[11.5px] text-ink-3">
                {withCategory && f.category !== 'X' && <span className="rounded bg-surface-3 px-1.5 py-0.5 font-medium text-ink-2">{CAT_LABEL[f.category]}</span>}
                {KIND_LABEL[f.kind] && <span className="rounded bg-surface-3 px-1.5 py-0.5 font-medium text-ink-2">{KIND_LABEL[f.kind]}</span>}
                <span>{f.author ? `${f.author} · ` : ''}{fmt(f.created_at)}</span>
                <button type="button" onClick={() => onDelete(f.id)} className="ml-auto text-ink-3 hover:text-red-600" aria-label="Supprimer">
                  <Trash2 size={13} />
                </button>
              </div>
              <p className="mt-1.5 whitespace-pre-wrap text-[13.5px]">{f.body}</p>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}

export default function Setter() {
  const [vids, setVids] = useState<Vid[]>([])
  const [fbs, setFbs] = useState<Fb[]>([])
  /* smartphone : thématique déroulée */
  const [openCat, setOpenCat] = useState<string | null>(null)
  const [loadErr, setLoadErr] = useState('')
  const [name] = useName()

  const load = useCallback(async () => {
    try {
      const [v, f] = await Promise.all([
        fetch(`${BASE}/setter_videos?select=*&order=created_at.asc`, { headers: H }),
        fetch(`${BASE}/setter_feedback?select=*&order=created_at.desc&limit=500`, { headers: H }),
      ])
      if (!v.ok || !f.ok) throw new Error()
      setVids(await v.json())
      setFbs(await f.json())
      setLoadErr('')
    } catch {
      setLoadErr('Chargement impossible pour le moment.')
    }
  }, [])
  useEffect(() => {
    load()
  }, [load])

  const add = async (row: { kind: string; category: string; body: string }) => {
    const r = await fetch(`${BASE}/setter_feedback`, { method: 'POST', headers: H, body: JSON.stringify(row) })
    if (!r.ok) return false
    load()
    return true
  }
  const del = async (id: string) => {
    if (!confirm('Supprimer ce retour ?')) return
    await fetch(`${BASE}/setter_feedback?id=eq.${id}`, { method: 'DELETE', headers: H })
    load()
  }

  return (
    <Page wide>
      <div className="mb-8 rounded-xl p-6 text-white md:p-8" style={{ background: 'linear-gradient(135deg, #0d082e 0%, #26325c 100%)' }}>
        <div className="text-[11px] font-semibold uppercase tracking-[0.14em] text-white/60">Prioritaire · Espace setter</div>
        <h1 className="mt-2 font-serif text-[34px] leading-tight md:text-[40px]">Espace setter</h1>
        <p className="mt-2 max-w-2xl text-[14px] text-white/75">La routine du jour sur les 6 comptes, la bonne vidéo à envoyer selon la problématique du prospect, le journal partagé des messageries et les prescripteurs à contacter sur LinkedIn.</p>
        <div className="mt-5 grid gap-2 sm:grid-cols-2 lg:grid-cols-3" data-jump>
          {[
            { id: 'routine', n: '1', icon: <CalendarCheck size={16} />, label: 'Routine du jour', sub: `6 comptes · ${ROUTINE.length} temps` },
            { id: 'videos', n: '2', icon: <Video size={16} />, label: 'Vidéos à envoyer par problématique', sub: `${CATS.length} catégories` },
            { id: 'retours-prospects', n: '3', icon: <MessageSquarePlus size={16} />, label: 'Problématiques prospects', sub: `${fbs.filter((f) => f.kind !== 'dynamique').length} retour(s)` },
            { id: 'dynamiques', n: '4', icon: <Activity size={16} />, label: 'Dynamiques de l’audience', sub: `${fbs.filter((f) => f.kind === 'dynamique').length} note(s)` },
            { id: 'prescripteurs', n: '5', icon: <Users size={16} />, label: 'Prescripteurs LinkedIn', sub: `${PRESCRIPTEURS.length} profils` },
          ].map((j) => (
            <button
              key={j.id}
              type="button"
              onClick={() => document.getElementById(j.id)?.scrollIntoView({ behavior: 'smooth', block: 'start' })}
              className="flex items-center gap-3 rounded-xl bg-white px-3.5 py-3 text-left text-[#0d082e] transition hover:bg-white/90"
            >
              <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-[#0d082e] text-white">{j.icon}</span>
              <span className="min-w-0 flex-1">
                <span className="block text-[13.5px] font-semibold leading-snug">{j.n} · {j.label}</span>
                <span className="block text-[11.5px] text-[#0d082e]/60">{j.sub}</span>
              </span>
              <ChevronRight size={16} className="shrink-0 opacity-50" />
            </button>
          ))}
        </div>
      </div>

      {loadErr && <p className="mb-4 text-[13px] text-red-600">{loadErr}</p>}

      <section id="routine" className="mb-12 scroll-mt-4">
        <h2 className="text-[20px] font-semibold">Routine du jour</h2>
        <p className="mb-4 mt-1 text-[13px] text-ink-2">Chaque jour : Instagram Tiziana, Instagram Fynovates, LinkedIn Tiziana, LinkedIn Fynovates, TikTok Fynovates et YouTube Fynovates. Coche au fur et à mesure.</p>
        <SetterRoutine />
      </section>

      <section id="videos" className="scroll-mt-4 space-y-4">
        <div className="flex items-end justify-between gap-3">
          <div>
            <h2 className="text-[20px] font-semibold">Vidéos à envoyer par problématique</h2>
            <p className="mt-1 text-[13px] text-ink-2">
              <span className="max-lg:hidden">Vidéos de la chaîne YouTube Fynovates. Repère la catégorie du prospect, copie le lien, envoie-le.</span>
              <span className="lg:hidden">Touche la thématique du prospect : ses vidéos s’affichent, copie le lien et envoie-le.</span>
            </p>
          </div>
          <button type="button" onClick={load} className="inline-flex items-center gap-1 text-[12px] text-ink-3 hover:text-ink">
            <RefreshCw size={12} /> Actualiser
          </button>
        </div>
        <div className="grid gap-4 max-lg:gap-2.5 xl:grid-cols-2 [&>*]:min-w-0">
          {CATS.map((c) => (
            <CategoryCard
              key={c.id}
              cat={c}
              extra={vids.filter((v) => v.category === c.id)}
              onChange={load}
              name={name}
              expanded={openCat === c.id}
              onToggle={() => {
                const next = openCat === c.id ? null : c.id
                setOpenCat(next)
                if (next) setTimeout(() => document.getElementById(`cat-${next}`)?.scrollIntoView({ behavior: 'smooth', block: 'start' }), 50)
              }}
            />
          ))}
        </div>
      </section>

      <section id="retours" className="mt-12 space-y-4">
        <div className="flex items-end justify-between gap-3">
          <div>
            <h2 className="text-[20px] font-semibold">Retours de messagerie</h2>
            <p className="mt-1 text-[13px] text-ink-2">À gauche, ce que les prospects disent. À droite, ce que tu observes sur leur comportement en message. Tout le monde voit les notes.</p>
          </div>
          <button type="button" onClick={load} className="inline-flex items-center gap-1 text-[12px] text-ink-3 hover:text-ink">
            <RefreshCw size={12} /> Actualiser
          </button>
        </div>
        <p className="text-[11.5px] text-ink-3">Pas de nom, de numéro ni de coordonnées du prospect.</p>
        <div className="grid gap-6 lg:grid-cols-2 [&>*]:min-w-0">
          <NoteBox
            id="retours-prospects"
            title="Problématiques prospects"
            hint="Ce que le prospect te dit : son problème, son besoin, son frein."
            placeholder="Ex. : « J'ai une LLC aux US mais mes clients sont en France, je ne sais pas si je dois de la TVA. »"
            withCategory
            items={fbs.filter((f) => f.kind !== 'dynamique')}
            onAdd={(body, category) => add({ kind: 'retour', category, body })}
            onDelete={del}
          />
          <NoteBox
            id="dynamiques"
            title="Dynamiques de l’audience"
            hint="Ce que tu observes dans les échanges : relances, silences, moments où ça décroche."
            placeholder="Ex. : « Ils ne répondent plus au bout de 2 messages. » « Ils lâchent des vues sans répondre. »"
            items={fbs.filter((f) => f.kind === 'dynamique')}
            onAdd={(body) => add({ kind: 'dynamique', category: 'X', body })}
            onDelete={del}
          />
        </div>
      </section>

      <section id="prescripteurs" className="mt-12 scroll-mt-4">
        <h2 className="text-[20px] font-semibold">Prescripteurs LinkedIn</h2>
        <p className="mb-4 mt-1 text-[13px] text-ink-2">Les profils à contacter pour collaborer, avec ce qu’ils y gagnent et ce que Fynovates y gagne. Liste de travail proposée à partir de l’ADN Fynovates : priorités et formats à valider par Tiziana.</p>
        <PrescripteursContent />
      </section>
    </Page>
  )
}
