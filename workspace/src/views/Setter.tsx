import { Check, Copy, ExternalLink, MessageSquarePlus, Plus, RefreshCw, Trash2, Video } from 'lucide-react'
import { useCallback, useEffect, useMemo, useState } from 'react'
import { Page } from '../components/AppShell'
import { PILLARS } from '../lib/constants'
import { problems } from '../lib/seed/problems'
import { SETTER_VIDEOS } from '../lib/seed/setterVideos'

/* Espace setter : par catégorie de problématique, la vidéo YouTube à envoyer au prospect,
   et un journal partagé des retours (problèmes, besoins, objections) remontés en messagerie.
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
interface Fb { id: string; created_at: string; author: string; category: string; kind: string; body: string }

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

function CopyBtn({ text, label }: { text: string; label: string }) {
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
      className="inline-flex h-8 items-center gap-1.5 rounded-md border border-line bg-surface px-2.5 text-[12.5px] font-medium hover:border-line-strong disabled:opacity-40"
    >
      {done ? <Check size={13} /> : <Copy size={13} />}
      {done ? 'Copié' : label}
    </button>
  )
}

function VideoRow({ title, url, meta, onDelete }: { title: string; url: string; meta?: string; onDelete?: () => void }) {
  const id = ytId(url)
  return (
    <li className="flex items-center gap-3 rounded-md border border-line bg-surface p-2" data-video>
      <a href={url} target="_blank" rel="noreferrer" className="block w-[120px] shrink-0 overflow-hidden rounded bg-surface-3">
        {id ? <img src={`https://i.ytimg.com/vi/${id}/mqdefault.jpg`} alt="" className="aspect-video w-full object-cover" loading="lazy" /> : <div className="aspect-video" />}
      </a>
      <div className="min-w-0 flex-1">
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

function CategoryCard({ cat, extra, onChange, name }: { cat: (typeof CATS)[number]; extra: Vid[]; onChange: () => void; name: string }) {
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
    <article className="card overflow-hidden" data-cat={cat.id}>
      <div className="h-1" style={{ background: cat.color }} />
      <div className="space-y-3 p-4">
        <div className="flex items-start justify-between gap-3">
          <h3 className="text-[15px] font-semibold leading-snug" style={{ color: cat.color }}>
            {cat.label}
          </h3>
          <span className="shrink-0 rounded-full bg-surface-3 px-2 py-0.5 text-[11px] text-ink-2">
            {total} vidéo{total > 1 ? 's' : ''}
          </span>
        </div>
        {said.length > 0 && (
          <p className="text-[12.5px] text-ink-2">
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

export default function Setter() {
  const [vids, setVids] = useState<Vid[]>([])
  const [fbs, setFbs] = useState<Fb[]>([])
  const [loadErr, setLoadErr] = useState('')
  const [name, setName] = useName()
  const [cat, setCat] = useState('A')
  const [kind, setKind] = useState('probleme')
  const [body, setBody] = useState('')
  const [msg, setMsg] = useState('')
  const [filter, setFilter] = useState('all')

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

  const send = async () => {
    setMsg('')
    if (!name.trim()) return setMsg('Indique ton prénom.')
    if (body.trim().length < 3) return setMsg('Écris le retour du prospect.')
    const r = await fetch(`${BASE}/setter_feedback`, { method: 'POST', headers: H, body: JSON.stringify({ author: name.trim(), category: cat, kind, body: body.trim() }) })
    if (!r.ok) return setMsg('Envoi impossible, réessaie.')
    setBody('')
    setMsg('Retour ajouté.')
    load()
  }
  const del = async (id: string) => {
    if (!confirm('Supprimer ce retour ?')) return
    await fetch(`${BASE}/setter_feedback?id=eq.${id}`, { method: 'DELETE', headers: H })
    load()
  }

  const counts = useMemo(() => {
    const m: Record<string, number> = {}
    for (const f of fbs) m[f.category] = (m[f.category] ?? 0) + 1
    return m
  }, [fbs])
  const shown = filter === 'all' ? fbs : fbs.filter((f) => f.category === filter)

  return (
    <Page wide>
      <div className="mb-8 rounded-xl p-6 text-white md:p-8" style={{ background: 'linear-gradient(135deg, #0d082e 0%, #26325c 100%)' }}>
        <div className="text-[11px] font-semibold uppercase tracking-[0.14em] text-white/60">Prioritaire · Espace setter</div>
        <h1 className="mt-2 font-serif text-[34px] leading-tight md:text-[40px]">Espace setter</h1>
        <p className="mt-2 max-w-2xl text-[14px] text-white/75">La bonne vidéo à envoyer selon la problématique du prospect, et le journal partagé de ce que les prospects disent en messagerie.</p>
        <div className="mt-5 flex flex-wrap gap-2 text-[12.5px]">
          <a href="#videos" className="rounded-full bg-white px-3 py-1.5 font-medium text-[#0d082e]">1 · Vidéos à envoyer</a>
          <a href="#retours" className="rounded-full border border-white/30 px-3 py-1.5 font-medium">2 · Retours prospects ({fbs.length})</a>
        </div>
      </div>

      {loadErr && <p className="mb-4 text-[13px] text-red-600">{loadErr}</p>}

      <section id="videos" className="space-y-4">
        <div className="flex items-end justify-between gap-3">
          <div>
            <h2 className="text-[20px] font-semibold">Vidéos à envoyer par problématique</h2>
            <p className="mt-1 text-[13px] text-ink-2">Vidéos de la chaîne YouTube Fynovates. Repère la catégorie du prospect, copie le lien, envoie-le.</p>
          </div>
          <button type="button" onClick={load} className="inline-flex items-center gap-1 text-[12px] text-ink-3 hover:text-ink">
            <RefreshCw size={12} /> Actualiser
          </button>
        </div>
        <div className="grid gap-4 xl:grid-cols-2">
          {CATS.map((c) => (
            <CategoryCard key={c.id} cat={c} extra={vids.filter((v) => v.category === c.id)} onChange={load} name={name} />
          ))}
        </div>
      </section>

      <section id="retours" className="mt-12 space-y-4">
        <div>
          <h2 className="text-[20px] font-semibold">Retours prospects</h2>
          <p className="mt-1 text-[13px] text-ink-2">Note ici ce que les prospects te disent par message : leurs problèmes, leurs besoins, leurs freins. Tout le monde voit les retours.</p>
        </div>
        <div className="grid gap-6 lg:grid-cols-[380px_1fr]">
          <div className="card h-fit space-y-3 p-4">
            <div className="flex items-center gap-2 text-[14px] font-semibold">
              <MessageSquarePlus size={15} /> Ajouter un retour
            </div>
            <input className="h-9 w-full rounded-md border border-line bg-surface px-3 text-[13px]" placeholder="Ton prénom" value={name} onChange={(e) => setName(e.target.value)} maxLength={60} />
            <select className="h-9 w-full rounded-md border border-line bg-surface px-2 text-[13px]" value={cat} onChange={(e) => setCat(e.target.value)} aria-label="Catégorie">
              {[...CATS.map((c) => c.id), 'X'].map((c) => (
                <option key={c} value={c}>
                  {CAT_LABEL[c]}
                </option>
              ))}
            </select>
            <div className="flex gap-1.5">
              {KINDS.map((k) => (
                <button key={k.id} type="button" onClick={() => setKind(k.id)} className={`h-8 flex-1 rounded-md border text-[12px] ${kind === k.id ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2'}`}>
                  {k.label}
                </button>
              ))}
            </div>
            <textarea className="min-h-[110px] w-full rounded-md border border-line bg-surface p-3 text-[13px]" placeholder="Ex. : « J'ai une LLC aux US mais mes clients sont en France, je ne sais pas si je dois de la TVA. »" value={body} onChange={(e) => setBody(e.target.value)} maxLength={2000} />
            <p className="text-[11px] text-ink-3">Pas de nom, de numéro ni de coordonnées du prospect : seulement ce qu’il dit.</p>
            <button type="button" onClick={send} className="h-9 w-full rounded-md bg-ink text-[13px] font-medium text-surface">
              Ajouter
            </button>
            {msg && <p className="text-[12px] text-ink-2">{msg}</p>}
          </div>
          <div className="space-y-3">
            <div className="flex flex-wrap gap-1.5">
              {['all', ...CATS.map((c) => c.id), 'X'].map((c) => (
                <button key={c} type="button" onClick={() => setFilter(c)} className={`rounded-full border px-2.5 py-1 text-[12px] ${filter === c ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2'}`}>
                  {c === 'all' ? `Tous (${fbs.length})` : `${c === 'X' ? 'Autre' : CAT_LABEL[c].split(',')[0]} (${counts[c] ?? 0})`}
                </button>
              ))}
            </div>
            {shown.length === 0 ? (
              <p className="card p-4 text-[13px] text-ink-3">Aucun retour pour l’instant.</p>
            ) : (
              <ul className="space-y-2">
                {shown.map((f) => (
                  <li key={f.id} className="card p-3" data-feedback>
                    <div className="flex flex-wrap items-center gap-2 text-[11.5px] text-ink-3">
                      <span className="rounded bg-surface-3 px-1.5 py-0.5 font-medium text-ink-2">{KIND_LABEL[f.kind]}</span>
                      <span>{CAT_LABEL[f.category]}</span>
                      <span>· {f.author} · {fmt(f.created_at)}</span>
                      <button type="button" onClick={() => del(f.id)} className="ml-auto text-ink-3 hover:text-red-600" aria-label="Supprimer">
                        <Trash2 size={13} />
                      </button>
                    </div>
                    <p className="mt-1.5 whitespace-pre-wrap text-[13.5px]">{f.body}</p>
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>
      </section>
    </Page>
  )
}
