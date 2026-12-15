import { Check, ExternalLink, RefreshCw, X } from 'lucide-react'
import { useCallback, useEffect, useMemo, useState } from 'react'
import { Page } from '../components/AppShell'
import { PageHeader } from '../components/ui'

/* Posts planifiés dans Metricool, recopiés dans public.metricool_posts (Supabase) par une synchronisation régulière. */

const URL = 'https://rscnqkmeczicigxvgtxf.supabase.co/rest/v1/metricool_posts'
const H = { apikey: 'sb_publishable_ZRFyPyUJEUMWpaxnESChaA_j3EZGLV2' }
const TZ = 'Europe/Madrid'

interface Net { n: string; s: string; u?: string }
interface Post { uuid: string; brand: 'tz' | 'fn'; publish_at: string; text: string | null; kind: string | null; title: string | null; networks: Net[]; media: string[]; approval: string | null; note: string | null; synced_at: string }

const NET: Record<string, string> = { instagram: 'Instagram', linkedin: 'LinkedIn', tiktok: 'TikTok', youtube: 'YouTube', facebook: 'Facebook', threads: 'Threads', twitter: 'X' }
const KIND: Record<string, string> = { STORY: 'Story', REEL: 'Reel', TRIAL_REEL: 'Reel', POST: 'Post' }
const BRAND = { tz: 'Tiziana Caci', fn: 'Fynovates' }

type BrandF = 'all' | 'tz' | 'fn'
type When = 'avenir' | 'passes'

const dayKey = (d: string) => new Date(d).toLocaleDateString('fr-CA', { timeZone: TZ })
const dayLabel = (d: string) => {
  const s = new Date(d).toLocaleDateString('fr-FR', { timeZone: TZ, weekday: 'long', day: 'numeric', month: 'long' })
  return s.charAt(0).toUpperCase() + s.slice(1)
}
const hour = (d: string) => new Date(d).toLocaleTimeString('fr-FR', { timeZone: TZ, hour: '2-digit', minute: '2-digit' })
const isVideo = (u: string) => /\.(mp4|mov|webm)(\?|$)/i.test(u)

function Card({ p }: { p: Post }) {
  const [open, setOpen] = useState(false)
  const published = p.networks.length > 0 && p.networks.every((n) => n.s === 'PUBLISHED')
  const label = p.kind && p.networks.some((n) => n.n === 'instagram') ? KIND[p.kind] ?? p.kind : 'Post'
  const text = p.text?.trim() || ''
  return (
    <article className="card flex flex-col overflow-hidden" data-mpost={p.uuid}>
      {p.media.length > 0 && (
        isVideo(p.media[0]) ? (
          <video src={p.media[0]} controls playsInline preload="metadata" className="aspect-[9/16] max-h-[360px] w-full bg-black object-contain" />
        ) : p.media.length > 1 ? (
          <div className="flex snap-x gap-1.5 overflow-x-auto bg-surface-2 p-1.5" data-slides>
            {p.media.map((m, i) => (
              <a key={m} href={m} target="_blank" rel="noreferrer" className="shrink-0 snap-start">
                <img src={m} alt={`${label} ${i + 1}`} loading="lazy" className="h-[260px] w-auto rounded-md object-cover" />
              </a>
            ))}
          </div>
        ) : (
          <a href={p.media[0]} target="_blank" rel="noreferrer" className="block bg-surface-2"><img src={p.media[0]} alt="" loading="lazy" className="max-h-[320px] w-full object-contain" /></a>
        )
      )}
      <div className="flex flex-1 flex-col p-3">
        <div className="flex flex-wrap items-center gap-1.5 text-[11.5px]">
          <span className="font-semibold text-ink">{hour(p.publish_at)}</span>
          <span className={`rounded-full px-2 py-0.5 font-medium ${p.brand === 'fn' ? 'bg-[#0D082E] text-white' : 'bg-ink/10 text-ink'}`}>{BRAND[p.brand]}</span>
          <span className="rounded-full border border-line px-2 py-0.5 text-ink-2">{label}{p.media.length > 1 && !isVideo(p.media[0]) ? ` · ${p.media.length} visuels` : ''}</span>
          {published ? (
            <span className="ml-auto flex items-center gap-1 text-[#1d6b3a]"><Check size={12} /> Publié</span>
          ) : p.approval === 'rejected' ? (
            <span className="ml-auto flex items-center gap-1 font-medium text-[var(--v-expert)]" data-rejected><X size={12} /> Refusé</span>
          ) : p.approval === 'approved' ? (
            <span className="ml-auto flex items-center gap-1 text-ink-3"><Check size={12} /> Validé</span>
          ) : null}
        </div>
        {p.title && <div className="mt-2 text-[13.5px] font-semibold leading-snug">{p.title}</div>}
        {text && (
          <div className="mt-1.5 text-[12.5px] leading-relaxed text-ink-2">
            <p className={`whitespace-pre-line ${open ? '' : 'line-clamp-4'}`}>{text}</p>
            {text.length > 220 && (
              <button type="button" onClick={() => setOpen(!open)} className="mt-1 text-[12px] font-medium text-ink underline-offset-2 hover:underline">{open ? 'Réduire' : 'Lire tout'}</button>
            )}
          </div>
        )}
        {p.note && (
          <div className="mt-2 rounded-lg border border-[var(--v-expert)]/30 bg-[var(--v-expert)]/5 p-2 text-[12px] leading-snug">
            <span className="font-semibold">Retour de validation : </span>
            <span className="whitespace-pre-line">{p.note}</span>
          </div>
        )}
        <div className="mt-auto flex flex-wrap gap-1.5 pt-3">
          {p.networks.map((n) =>
            n.u ? (
              <a key={n.n} href={n.u} target="_blank" rel="noreferrer" className="flex items-center gap-1 rounded-md border border-[#1d6b3a]/40 px-2 py-0.5 text-[11.5px] text-[#1d6b3a] hover:bg-[#1d6b3a]/5">
                {NET[n.n] ?? n.n} <ExternalLink size={11} />
              </a>
            ) : (
              <span key={n.n} className={`rounded-md border px-2 py-0.5 text-[11.5px] ${n.s === 'ERROR' || n.s === 'FAILED' ? 'border-[var(--v-expert)] text-[var(--v-expert)]' : 'border-line text-ink-2'}`}>
                {NET[n.n] ?? n.n}{n.s === 'ERROR' || n.s === 'FAILED' ? ' · erreur' : ''}
              </span>
            ),
          )}
        </div>
      </div>
    </article>
  )
}

export default function PostsPlanifies() {
  const [posts, setPosts] = useState<Post[] | null>(null)
  const [err, setErr] = useState('')
  const [brand, setBrand] = useState<BrandF>('all')
  const [net, setNet] = useState('all')
  const [when, setWhen] = useState<When>('avenir')

  const load = useCallback(async () => {
    try {
      const r = await fetch(`${URL}?select=*&order=publish_at.asc`, { headers: H })
      if (!r.ok) throw new Error(String(r.status))
      setPosts(await r.json())
      setErr('')
    } catch {
      setErr('Impossible de charger les posts planifiés.')
    }
  }, [])
  useEffect(() => { load() }, [load])

  const today = dayKey(new Date().toISOString())
  const list = useMemo(() => {
    const l = (posts ?? []).filter((p) => (brand === 'all' || p.brand === brand) && (net === 'all' || p.networks.some((n) => n.n === net)) && (when === 'avenir' ? dayKey(p.publish_at) >= today : dayKey(p.publish_at) < today))
    return when === 'passes' ? l.reverse() : l
  }, [posts, brand, net, when, today])
  const days = useMemo(() => {
    const m = new Map<string, Post[]>()
    for (const p of list) {
      const k = dayKey(p.publish_at)
      m.set(k, [...(m.get(k) ?? []), p])
    }
    return [...m.entries()]
  }, [list])
  const nets = useMemo(() => [...new Set((posts ?? []).flatMap((p) => p.networks.map((n) => n.n)))], [posts])
  const synced = posts?.length ? posts.reduce((a, p) => (p.synced_at > a ? p.synced_at : a), '') : ''
  const rejected = (posts ?? []).filter((p) => p.approval === 'rejected' && dayKey(p.publish_at) >= today).length

  const chip = (on: boolean) => `shrink-0 rounded-full border px-3 py-1 text-[12.5px] ${on ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2 hover:border-line-strong'}`

  return (
    <Page wide>
      <div className="hidden lg:block">
        <PageHeader eyebrow="Organisation" title="Posts planifiés" description="Tout ce qui est programmé dans Metricool, jour par jour, pour Tiziana Caci et Fynovates : visuels, textes, réseaux et statut de validation." />
      </div>

      <div className="-mx-4 mb-2 flex items-center gap-1.5 overflow-x-auto px-4 lg:mx-0 lg:flex-wrap lg:px-0">
        {([['avenir', 'À venir'], ['passes', 'Passés']] as [When, string][]).map(([k, l]) => (
          <button key={k} type="button" onClick={() => setWhen(k)} className={chip(when === k)} data-when={k}>{l}</button>
        ))}
        <span className="mx-1 h-4 w-px shrink-0 bg-line" />
        {([['all', 'Toutes les marques'], ['tz', 'Tiziana Caci'], ['fn', 'Fynovates']] as [BrandF, string][]).map(([k, l]) => (
          <button key={k} type="button" onClick={() => setBrand(k)} className={chip(brand === k)} data-brand={k}>{l}</button>
        ))}
      </div>
      <div className="-mx-4 mb-4 flex items-center gap-1.5 overflow-x-auto px-4 lg:mx-0 lg:mb-6 lg:flex-wrap lg:px-0">
        <button type="button" onClick={() => setNet('all')} className={chip(net === 'all')}>Tous les réseaux</button>
        {nets.map((n) => (
          <button key={n} type="button" onClick={() => setNet(n)} className={chip(net === n)} data-net={n}>{NET[n] ?? n}</button>
        ))}
        <button type="button" onClick={load} className="ml-auto flex shrink-0 items-center gap-1 text-[12px] text-ink-3 hover:text-ink"><RefreshCw size={12} /> <span className="max-lg:hidden">Actualiser</span></button>
      </div>

      {synced && (
        <p className="mb-4 text-[11.5px] text-ink-3">
          Synchronisé avec Metricool le {new Date(synced).toLocaleString('fr-FR', { timeZone: TZ, day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' })}
          {rejected > 0 && <> · <span className="font-medium text-[var(--v-expert)]">{rejected} post{rejected > 1 ? 's' : ''} refusé{rejected > 1 ? 's' : ''} à corriger</span></>}
        </p>
      )}
      {err && <p className="mb-4 text-[12.5px] text-[var(--v-expert)]">{err}</p>}
      {posts && !list.length && <p className="text-[13px] text-ink-3">Aucun post dans ce filtre.</p>}

      <div className="space-y-8">
        {days.map(([k, ps]) => (
          <section key={k} data-day={k}>
            <h2 className="mb-3 flex items-baseline gap-2 text-[15px] font-semibold">
              {dayLabel(ps[0].publish_at)}
              {k === today && <span className="rounded-full bg-[#8f1d1d] px-2 py-0.5 text-[11px] font-medium text-white">Aujourd’hui</span>}
              <span className="text-[12px] font-normal text-ink-3">{ps.length} post{ps.length > 1 ? 's' : ''}</span>
            </h2>
            <div className="grid items-start gap-4 sm:grid-cols-2 xl:grid-cols-3 [&>*]:min-w-0">
              {ps.map((p) => <Card key={p.uuid} p={p} />)}
            </div>
          </section>
        ))}
      </div>
    </Page>
  )
}
