import { Check, Copy, ExternalLink, Link2, Pencil, Plus, RefreshCw, Trash2 } from 'lucide-react'
import { useCallback, useEffect, useMemo, useState } from 'react'
import { Page } from '../components/AppShell'
import { PageHeader } from '../components/ui'

/* Liens des funnels : liste partagée des liens de funnels créés (Fynovates ou Tiziana), avec une note facultative.
   Stockage : table public.funnel_links (Supabase, projet marketing), lisible et modifiable avec la clé publique. */

const URL_API = 'https://rscnqkmeczicigxvgtxf.supabase.co/rest/v1/funnel_links'
const KEY = 'sb_publishable_ZRFyPyUJEUMWpaxnESChaA_j3EZGLV2'
const H = { apikey: KEY, 'Content-Type': 'application/json' }

const BRANDS = [
  { id: 'fn', label: 'Fynovates' },
  { id: 'tz', label: 'Tiziana Caci' },
] as const
const BRAND_LABEL: Record<string, string> = { fn: 'Fynovates', tz: 'Tiziana Caci' }

interface Funnel { id: string; created_at: string; brand: string; name: string; url: string; note: string | null }

const isUrl = (u: string) => /^https?:\/\/\S+\.\S+/i.test(u.trim())
const fmt = (d: string) => new Date(d).toLocaleDateString('fr-FR', { day: '2-digit', month: 'short', year: 'numeric' })
const host = (u: string) => {
  try {
    return new URL(u).host.replace(/^www\./, '')
  } catch {
    return u
  }
}

function CopyBtn({ text }: { text: string }) {
  const [done, setDone] = useState(false)
  return (
    <button
      type="button"
      onClick={async () => {
        try {
          await navigator.clipboard.writeText(text)
          setDone(true)
          setTimeout(() => setDone(false), 1500)
        } catch {
          /* presse-papiers refusé par le navigateur */
        }
      }}
      className="inline-flex h-8 items-center gap-1.5 rounded-md border border-line bg-surface px-2.5 text-[12.5px] font-medium hover:border-ink"
    >
      {done ? <Check size={13} /> : <Copy size={13} />}
      {done ? 'Copié' : 'Copier'}
    </button>
  )
}

function Form({ initial, onSave, onCancel, submitLabel }: { initial?: Partial<Funnel>; onSave: (f: { brand: string; name: string; url: string; note: string | null }) => Promise<boolean>; onCancel?: () => void; submitLabel: string }) {
  const [brand, setBrand] = useState(initial?.brand ?? 'fn')
  const [name, setName] = useState(initial?.name ?? '')
  const [url, setUrl] = useState(initial?.url ?? '')
  const [note, setNote] = useState(initial?.note ?? '')
  const [msg, setMsg] = useState('')
  const save = async () => {
    setMsg('')
    if (!name.trim()) return setMsg('Donne un nom au funnel.')
    if (!isUrl(url)) return setMsg('Colle un lien complet (https://…).')
    const ok = await onSave({ brand, name: name.trim(), url: url.trim(), note: note.trim() || null })
    if (!ok) return setMsg('Enregistrement impossible, réessaie.')
    if (!initial) {
      setName('')
      setUrl('')
      setNote('')
      setMsg('Lien ajouté.')
    }
  }
  return (
    <div className="space-y-2">
      <div className="flex gap-1.5">
        {BRANDS.map((b) => (
          <button key={b.id} type="button" onClick={() => setBrand(b.id)} className={`h-8 flex-1 rounded-md border text-[12.5px] ${brand === b.id ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2'}`}>
            {b.label}
          </button>
        ))}
      </div>
      <input className="h-9 w-full rounded-md border border-line bg-surface px-3 text-[13px]" placeholder="Nom du funnel (ex. : Webinaire LLC, Appel découverte…)" value={name} onChange={(e) => setName(e.target.value)} maxLength={120} />
      <input className="h-9 w-full rounded-md border border-line bg-surface px-3 text-[13px]" placeholder="Lien (https://…)" value={url} onChange={(e) => setUrl(e.target.value)} maxLength={1000} />
      <input className="h-9 w-full rounded-md border border-line bg-surface px-3 text-[13px]" placeholder="Note (facultatif) : étape, offre, où il est utilisé…" value={note} onChange={(e) => setNote(e.target.value)} maxLength={500} />
      <div className="flex gap-2">
        <button type="button" onClick={save} className="h-9 flex-1 rounded-md bg-ink text-[13px] font-medium text-surface">
          {submitLabel}
        </button>
        {onCancel && (
          <button type="button" onClick={onCancel} className="h-9 rounded-md border border-line px-3 text-[13px]">
            Annuler
          </button>
        )}
      </div>
      {msg && <p className="text-[12px] text-ink-2">{msg}</p>}
    </div>
  )
}

export default function Funnels() {
  const [items, setItems] = useState<Funnel[]>([])
  const [err, setErr] = useState('')
  const [filter, setFilter] = useState('all')
  const [q, setQ] = useState('')
  const [editing, setEditing] = useState<string | null>(null)

  const load = useCallback(async () => {
    try {
      const r = await fetch(`${URL_API}?select=*&order=created_at.desc`, { headers: H })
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

  const add = async (f: { brand: string; name: string; url: string; note: string | null }) => {
    const r = await fetch(URL_API, { method: 'POST', headers: H, body: JSON.stringify(f) })
    if (!r.ok) return false
    load()
    return true
  }
  const update = (id: string) => async (f: { brand: string; name: string; url: string; note: string | null }) => {
    const r = await fetch(`${URL_API}?id=eq.${id}`, { method: 'PATCH', headers: H, body: JSON.stringify(f) })
    if (!r.ok) return false
    setEditing(null)
    load()
    return true
  }
  const del = async (id: string) => {
    if (!confirm('Supprimer ce lien ?')) return
    await fetch(`${URL_API}?id=eq.${id}`, { method: 'DELETE', headers: H })
    load()
  }

  const shown = useMemo(() => {
    const s = q.trim().toLowerCase()
    return items.filter((f) => (filter === 'all' || f.brand === filter) && (!s || `${f.name} ${f.url} ${f.note ?? ''}`.toLowerCase().includes(s)))
  }, [items, filter, q])

  return (
    <Page wide>
      <PageHeader eyebrow="Organisation" title="Liens des funnels" description="Tous les liens des funnels créés, au même endroit. Chacun peut ajouter, modifier, copier ou supprimer un lien. Tout le monde voit la même liste." />
      {err && <p className="mb-4 text-[13px] text-red-600">{err}</p>}
      <div className="grid gap-6 lg:grid-cols-[360px_1fr]">
        <div className="card h-fit space-y-3 p-4">
          <div className="flex items-center gap-2 text-[14px] font-semibold">
            <Plus size={15} /> Ajouter un funnel
          </div>
          <Form onSave={add} submitLabel="Ajouter" />
        </div>
        <div className="space-y-3">
          <div className="flex flex-wrap items-center gap-1.5">
            {[{ id: 'all', label: 'Tous' }, ...BRANDS].map((b) => (
              <button key={b.id} type="button" onClick={() => setFilter(b.id)} className={`rounded-full border px-2.5 py-1 text-[12px] ${filter === b.id ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2'}`}>
                {b.label} ({b.id === 'all' ? items.length : items.filter((f) => f.brand === b.id).length})
              </button>
            ))}
            <input className="ml-auto h-8 w-[200px] rounded-md border border-line bg-surface px-2.5 text-[12.5px]" placeholder="Rechercher…" value={q} onChange={(e) => setQ(e.target.value)} />
            <button type="button" onClick={load} className="inline-flex items-center gap-1 text-[12px] text-ink-3 hover:text-ink">
              <RefreshCw size={12} /> Actualiser
            </button>
          </div>
          {shown.length === 0 ? (
            <p className="card p-4 text-[13px] text-ink-3">{items.length ? 'Aucun lien ne correspond.' : 'Aucun funnel pour l’instant. Ajoute le premier lien avec le formulaire.'}</p>
          ) : (
            <ul className="space-y-2">
              {shown.map((f) => (
                <li key={f.id} className="card p-3" data-funnel>
                  {editing === f.id ? (
                    <Form initial={f} onSave={update(f.id)} onCancel={() => setEditing(null)} submitLabel="Enregistrer" />
                  ) : (
                    <div className="flex flex-wrap items-center gap-3">
                      <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-md bg-surface-3 text-ink-2">
                        <Link2 size={16} />
                      </span>
                      <div className="min-w-0 flex-1">
                        <div className="flex flex-wrap items-center gap-2">
                          <span className="text-[14px] font-semibold">{f.name}</span>
                          <span className="rounded bg-surface-3 px-1.5 py-0.5 text-[11px] font-medium text-ink-2">{BRAND_LABEL[f.brand]}</span>
                        </div>
                        <a href={f.url} target="_blank" rel="noreferrer" className="block truncate text-[12.5px] text-ink-3 underline-offset-2 hover:underline">
                          {host(f.url)}
                          {f.url.replace(/^https?:\/\/(www\.)?[^/]+/, '')}
                        </a>
                        {f.note && <p className="mt-0.5 text-[12.5px] text-ink-2">{f.note}</p>}
                        <p className="mt-0.5 text-[11px] text-ink-3">Ajouté le {fmt(f.created_at)}</p>
                      </div>
                      <div className="flex items-center gap-1.5">
                        <CopyBtn text={f.url} />
                        <a href={f.url} target="_blank" rel="noreferrer" className="inline-flex h-8 items-center gap-1.5 rounded-md border border-line bg-surface px-2.5 text-[12.5px] font-medium hover:border-ink">
                          <ExternalLink size={13} /> Ouvrir
                        </a>
                        <button type="button" onClick={() => setEditing(f.id)} className="inline-flex h-8 w-8 items-center justify-center rounded-md text-ink-3 hover:text-ink" aria-label="Modifier">
                          <Pencil size={13} />
                        </button>
                        <button type="button" onClick={() => del(f.id)} className="inline-flex h-8 w-8 items-center justify-center rounded-md text-ink-3 hover:text-red-600" aria-label="Supprimer">
                          <Trash2 size={13} />
                        </button>
                      </div>
                    </div>
                  )}
                </li>
              ))}
            </ul>
          )}
        </div>
      </div>
    </Page>
  )
}
