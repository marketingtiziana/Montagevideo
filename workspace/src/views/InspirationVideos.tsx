import { Check, ChevronLeft, ChevronRight, Clapperboard, RefreshCw, X } from 'lucide-react'
import { Link } from 'react-router-dom'
import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { Page } from '../components/AppShell'
import { PageHeader } from '../components/ui'
import { inspirationVideos } from '../lib/seed/inspirationVideos'

/* Statuts partagés (table public.inspiration_video_status, Supabase) : tout le monde voit les mêmes coches. */

const URL = 'https://rscnqkmeczicigxvgtxf.supabase.co/rest/v1/inspiration_video_status'
const KEY = 'sb_publishable_ZRFyPyUJEUMWpaxnESChaA_j3EZGLV2'
const H = { apikey: KEY, 'Content-Type': 'application/json' }
const TODO = 'https://rscnqkmeczicigxvgtxf.supabase.co/rest/v1/shoot_todo'

type Status = 'pas_pertinent' | 'a_tourner'
type Filter = 'all' | 'todo' | Status

const BASE = import.meta.env.BASE_URL

export default function InspirationVideos() {
  const [st, setSt] = useState<Record<string, Status>>({})
  const [err, setErr] = useState('')
  const [busy, setBusy] = useState('')
  const [filter, setFilter] = useState<Filter>('all')
  /* vidéos présentes dans « À tourner » : id → tournée ou non */
  const [shoot, setShoot] = useState<Map<string, boolean>>(new Map())
  /* smartphone : une vidéo à la fois */
  const [idx, setIdx] = useState(0)
  const sx = useRef<number | null>(null)

  const load = useCallback(async () => {
    try {
      const r = await fetch(`${URL}?select=video_id,status`, { headers: H })
      if (!r.ok) throw new Error(String(r.status))
      const rows: { video_id: string; status: Status }[] = await r.json()
      setSt(Object.fromEntries(rows.map((x) => [x.video_id, x.status])))
      const t = await fetch(`${TODO}?select=source,done&source=like.video-*`, { headers: H })
      if (t.ok) setShoot(new Map((await t.json()).map((x: { source: string; done: boolean }) => [x.source, x.done])))
      setErr('')
    } catch {
      setErr('Impossible de charger les statuts.')
    }
  }, [])
  useEffect(() => { load() }, [load])

  const set = async (id: string, s: Status) => {
    setBusy(id)
    const prev = st[id]
    const next = prev === s ? undefined : s
    try {
      const r = next
        ? await fetch(URL, { method: 'POST', headers: { ...H, Prefer: 'resolution=merge-duplicates,return=minimal' }, body: JSON.stringify({ video_id: id, status: next, updated_at: new Date().toISOString() }) })
        : await fetch(`${URL}?video_id=eq.${encodeURIComponent(id)}`, { method: 'DELETE', headers: H })
      if (!r.ok) throw new Error(String(r.status))
      /* « À tourner » : la vidéo est ajoutée à la to-do partagée ; on la retire (si pas encore tournée) quand on décoche */
      const v = inspirationVideos.find((x) => x.id === id)
      if (next === 'a_tourner' && v && !shoot.has(id)) {
        const t = await fetch(TODO, {
          method: 'POST',
          headers: H,
          body: JSON.stringify({ title: `Réaction à la vidéo ${v.source} du ${new Date(v.added).toLocaleDateString('fr-FR')}`, brand: 'fn', priority: 2, note: `Format Réaction · ${v.format}`, source: id }),
        })
        if (!t.ok) throw new Error(String(t.status))
        setShoot((m) => new Map(m).set(id, false))
      } else if (next !== 'a_tourner' && shoot.get(id) === false) {
        await fetch(`${TODO}?source=eq.${encodeURIComponent(id)}&done=is.false`, { method: 'DELETE', headers: H })
        setShoot((m) => { const n = new Map(m); n.delete(id); return n })
      }
      setSt((o) => { const c = { ...o }; if (next) c[id] = next; else delete c[id]; return c })
      setErr('')
    } catch {
      setErr('Le statut n’a pas pu être enregistré.')
    } finally {
      setBusy('')
    }
  }

  const counts = useMemo(() => {
    const c = { all: inspirationVideos.length, todo: 0, a_tourner: 0, pas_pertinent: 0 }
    for (const v of inspirationVideos) c[st[v.id] ?? 'todo']++
    return c
  }, [st])
  const list = inspirationVideos.filter((v) => filter === 'all' || (st[v.id] ?? 'todo') === filter)
  const FILTERS: [Filter, string][] = [['all', 'Toutes'], ['todo', 'À trier'], ['a_tourner', 'À tourner'], ['pas_pertinent', 'Pas pertinent']]
  const cur = Math.min(idx, Math.max(list.length - 1, 0))
  const go = (d: number) => setIdx(Math.max(0, Math.min(list.length - 1, cur + d)))

  const buttons = (id: string, big = false) => {
    const s = st[id]
    const sz = big ? 'rounded-xl py-3 text-[14px] font-semibold gap-1.5' : 'rounded-md py-1.5 text-[12px] gap-1'
    return (
      <div className={`grid grid-cols-2 ${big ? 'gap-2' : 'mt-2.5 gap-1.5'}`}>
        <button type="button" disabled={busy === id} onClick={() => set(id, 'pas_pertinent')} aria-pressed={s === 'pas_pertinent'} className={`flex items-center justify-center whitespace-nowrap border px-1.5 ${sz} ${s === 'pas_pertinent' ? 'border-[var(--v-expert)] bg-[var(--v-expert)] text-white' : 'border-line bg-surface hover:border-line-strong'}`}>
          <X size={big ? 16 : 13} /> Pas pertinent
        </button>
        <button type="button" disabled={busy === id} onClick={() => set(id, 'a_tourner')} aria-pressed={s === 'a_tourner'} className={`flex items-center justify-center whitespace-nowrap border px-1.5 ${sz} ${s === 'a_tourner' ? 'border-ink bg-ink text-surface' : big ? 'border-[#8f1d1d] bg-[#8f1d1d] text-white' : 'border-line hover:border-line-strong'}`}>
          {s === 'a_tourner' ? <Check size={big ? 16 : 13} /> : <Clapperboard size={big ? 16 : 13} />} {s === 'a_tourner' ? 'Dans À tourner' : 'Ajouter à À tourner'}
        </button>
      </div>
    )
  }
  const inShoot = (id: string) =>
    shoot.has(id) && (
      <Link to="/a-tourner" className="mt-2 flex items-center gap-1 text-[11.5px] text-ink-2 underline-offset-2 hover:underline" data-inshoot={id}>
        <Check size={12} /> {shoot.get(id) ? 'Tournée' : 'Voir dans « À tourner »'}
      </Link>
    )
  const mv = list[cur]

  return (
    <Page wide>
      <div className="hidden lg:block">
        <PageHeader eyebrow="À réagir" title="Les vidéos" description="Vidéos repérées sur les réseaux sociaux et ailleurs. Pour chacune : « Pas pertinent » ou « Ajouter à À tourner » (elle s’ajoute alors à la liste « À tourner »). Les coches sont partagées avec toute l’équipe." />
      </div>

      <div className="-mx-4 mb-4 flex items-center gap-1.5 overflow-x-auto px-4 lg:mx-0 lg:mb-6 lg:flex-wrap lg:px-0">
        {FILTERS.map(([k, l]) => (
          <button key={k} type="button" onClick={() => { setFilter(k); setIdx(0) }} className={`shrink-0 rounded-full border px-3 py-1 text-[12.5px] ${filter === k ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2 hover:border-line-strong'}`}>
            {l} <span className="opacity-60">{counts[k]}</span>
          </button>
        ))}
        <button type="button" onClick={load} className="ml-auto flex shrink-0 items-center gap-1 text-[12px] text-ink-3 hover:text-ink"><RefreshCw size={12} /> <span className="max-lg:hidden">Actualiser</span></button>
      </div>
      {err && <p className="mb-4 text-[12.5px] text-[var(--v-expert)]">{err}</p>}

      {/* smartphone : une vidéo à la fois, glisser ou flèches pour passer à la suivante */}
      {mv && (
        <div className="lg:hidden" data-viewer>
          <div className="mb-2 flex items-center justify-between text-[12.5px]">
            <span className="font-semibold">Vidéo {cur + 1} / {list.length}</span>
            <span className="text-ink-3">{mv.source} · {mv.format}</span>
          </div>
          <div
            className="relative overflow-hidden rounded-2xl bg-black"
            onTouchStart={(e) => { sx.current = e.touches[0].clientX }}
            onTouchEnd={(e) => {
              if (sx.current == null) return
              const dx = e.changedTouches[0].clientX - sx.current
              sx.current = null
              if (Math.abs(dx) > 60) go(dx < 0 ? 1 : -1)
            }}
          >
            <video key={mv.id} src={BASE + mv.file} poster={mv.poster ? BASE + mv.poster : undefined} controls playsInline preload="metadata" className="mx-auto max-h-[62vh] w-full bg-black object-contain" />
            {cur > 0 && (
              <button type="button" onClick={() => go(-1)} aria-label="Vidéo précédente" className="absolute left-2 top-1/2 flex h-9 w-9 -translate-y-1/2 items-center justify-center rounded-full bg-white/85 text-ink shadow" data-prev>
                <ChevronLeft size={18} />
              </button>
            )}
            {cur < list.length - 1 && (
              <button type="button" onClick={() => go(1)} aria-label="Vidéo suivante" className="absolute right-2 top-1/2 flex h-9 w-9 -translate-y-1/2 items-center justify-center rounded-full bg-white/85 text-ink shadow" data-next>
                <ChevronRight size={18} />
              </button>
            )}
          </div>
          <div className="mt-1.5 mb-3 text-[11px] text-ink-3">Ajoutée le {new Date(mv.added).toLocaleDateString('fr-FR')}</div>
          {buttons(mv.id, true)}
          {inShoot(mv.id)}
        </div>
      )}

      <div className="hidden gap-5 sm:grid-cols-2 lg:grid lg:grid-cols-3 xl:grid-cols-4">
        {list.map((v) => {
          return (
            <article key={v.id} id={v.id} className="card scroll-mt-6 overflow-hidden" data-video={v.id}>
              <video src={BASE + v.file} poster={v.poster ? BASE + v.poster : undefined} controls playsInline preload="metadata" className="aspect-[9/16] w-full bg-black object-contain" />
              <div className="p-3">
                <div className="flex items-baseline justify-between gap-2 text-[11.5px] text-ink-3">
                  <span className="font-medium text-ink-2">{v.source}</span>
                  <span>{v.format}</span>
                </div>
                {buttons(v.id)}
                {inShoot(v.id)}
                <div className="mt-2 text-[11px] text-ink-3">Ajoutée le {new Date(v.added).toLocaleDateString('fr-FR')}</div>
              </div>
            </article>
          )
        })}
      </div>
      {!list.length && <p className="text-[13px] text-ink-3">Aucune vidéo dans ce filtre.</p>}
    </Page>
  )
}
