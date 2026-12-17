import clsx from 'clsx'
import { CalendarDays, ChevronRight, Clapperboard, Lock, Mail } from 'lucide-react'
import { useEffect, useState } from 'react'
import { Link, Navigate } from 'react-router-dom'
import { NAV, type NavGroup, type NavItem } from '../lib/nav'

/* découpe les pages d’un bloc par sous-partie (ex. « À réagir » dans Espace Tiziana) */
function chunks(items: NavItem[]) {
  const out: { section?: string; items: NavItem[] }[] = []
  for (const it of items) {
    const last = out[out.length - 1]
    if (last && last.section === it.section) last.items.push(it)
    else out.push({ section: it.section, items: [it] })
  }
  return out
}
import { REACT_KINDS } from '../lib/seed/inspirationVideos'
import { videoQuestions } from '../lib/seed/videoQuestions'

/* Accueil smartphone : les bulles du menu deviennent des tuiles, avec un compteur sur ce qui demande une action.
   Sur ordinateur, « / » renvoie vers l’Espace setter comme avant. */

const SB = 'https://rscnqkmeczicigxvgtxf.supabase.co/rest/v1'
const H = { apikey: 'sb_publishable_ZRFyPyUJEUMWpaxnESChaA_j3EZGLV2' }

export const isMobile = () => typeof window !== 'undefined' && window.matchMedia('(max-width: 1023px)').matches

export function Home() {
  return isMobile() ? <MobileHome /> : <Navigate to="/setter" replace />
}

async function count(path: string) {
  try {
    const r = await fetch(`${SB}/${path}`, { headers: H })
    return r.ok ? ((await r.json()) as unknown[]).length : null
  } catch {
    return null
  }
}

export default function MobileHome() {
  const [n, setN] = useState<Record<string, string>>({ '/questions-videos': `${videoQuestions.length} questions · ${new Set(videoQuestions.map((v) => v.problem)).size} thématiques` })
  useEffect(() => {
    ;(async () => {
      const [todo, sorted, setter, planned] = await Promise.all([count('shoot_todo?select=id&done=is.false'), fetch(`${SB}/inspiration_video_status?select=video_id`, { headers: H }).then((r) => (r.ok ? (r.json() as Promise<{ video_id: string }[]>) : null)).catch(() => null), count('setter_videos?select=id'), count(`metricool_posts?select=uuid&publish_at=gte.${new Date().toISOString()}`)])
      setN((o) => ({
        ...o,
        ...(todo != null && { '/a-tourner': todo ? `${todo} à tourner` : 'Tout est tourné' }),
        ...(sorted != null &&
          Object.fromEntries(
            Object.values(REACT_KINDS).map((k) => {
              const left = Math.max(0, k.items.length - sorted.filter((x) => x.video_id.startsWith(k.prefix)).length)
              return [k.path, k.items.length ? `${left} à trier` : 'Vide pour l’instant']
            }),
          )),
        ...(planned != null && { '/posts-planifies': planned ? `${planned} à venir` : 'Rien de planifié' }),
        ...(setter != null && { '/setter': `${setter} vidéo${setter > 1 ? 's' : ''}` }),
      }))
    })()
  }, [])

  /* Fynovates + Tiziana Caci partagent une même bulle blanche, comme dans le menu */
  const blocks: NavGroup[][] = []
  for (const g of NAV) {
    if (g.whiteBox === 'bottom' && blocks.length) blocks[blocks.length - 1].push(g)
    else blocks.push([g])
  }

  return (
    <div className="px-4 pb-10 pt-5">
      <div className="text-[11px] font-semibold tracking-[0.28em] text-ink">FYNOVATES</div>
      <h1 className="display mt-0.5 text-[34px] leading-none">Bonjour 👋</h1>
      <p className="mt-1 text-[12.5px] text-ink-3">Guide stratégique &amp; créatif</p>

      <div className="mt-5 space-y-3">
        {blocks.map((gs) => {
          const g = gs[0]
          if (g.minimal)
            return g.items.map((it) => (
              <Link key={it.path} to={it.path} data-minimal={it.path} className={clsx('flex items-center gap-3 rounded-2xl border bg-white px-4 py-3.5 active:scale-[0.99]', it.locked ? 'border-dashed border-line text-black/45' : 'border-line text-black')}>
                {it.symbol ? (
                  <span className="flex h-[22px] w-[22px] shrink-0 items-center justify-center rounded-full border border-black/70 text-[12.5px] font-semibold leading-none">{it.symbol}</span>
                ) : it.locked ? (
                  <Lock size={16} strokeWidth={1.75} className="shrink-0" />
                ) : (
                  <CalendarDays size={18} strokeWidth={1.75} className="shrink-0" />
                )}
                <span className="flex-1 text-[15px] font-semibold">{it.label}</span>
                {it.locked && <span className="text-[12px]">Indisponible</span>}
                {n[it.path] && <span className="text-[12px] text-black/55">{n[it.path]}</span>}
                <ChevronRight size={16} className="opacity-40" />
              </Link>
            ))
          const dark = !!g.highlight
          const white = !dark
          return (
            <section
              key={g.label}
              data-bubble={g.label}
              className={clsx('rounded-2xl p-3', white && 'border border-line bg-white')}
              style={dark ? { background: g.bg ?? '#0d082e' } : undefined}
            >
              {gs.map((grp, gi) => {
                const single = grp.items.length === 1
                return (
                  <div key={grp.label} className={gi > 0 ? 'mt-3' : ''}>
                    <div className={clsx('mb-2 px-0.5 text-[10.5px] font-semibold uppercase tracking-[0.14em]', dark ? 'text-white' : 'text-black')}>{grp.label}</div>
                    {single ? (
                      <Link to={grp.items[0].path} className={clsx('flex items-center justify-between rounded-xl px-3 py-3', dark ? 'bg-white/10 text-white' : 'bg-[#f3f1ec] text-black')}>
                        <span className="text-[15px] font-semibold">{grp.items[0].label}</span>
                        {n[grp.items[0].path] ? (
                          <span className="rounded-full bg-[#6b1414] px-2.5 py-0.5 text-[11.5px] font-medium text-white">{n[grp.items[0].path]}</span>
                        ) : (
                          <ChevronRight size={16} className="opacity-50" />
                        )}
                      </Link>
                    ) : (
                      chunks(grp.items).map((ch) => (
                      <div key={ch.section ?? '-'}>
                      {ch.section && (
                        <div className={clsx('mb-2 mt-3.5 flex items-center gap-1.5 border-t pt-3 px-0.5 text-[10.5px] font-semibold uppercase tracking-[0.14em]', dark ? 'border-white/15 text-white/75' : 'border-black/10 text-black/60')}>
                          <Clapperboard size={12} strokeWidth={2} />
                          {ch.section}
                        </div>
                      )}
                      <div className="grid grid-cols-2 gap-2">
                        {ch.items.map((it, i) => {
                          const wide = ch.items.length % 2 === 1 && i === ch.items.length - 1
                          const sub = n[it.path] ?? (it.vote ? 'Vote en cours' : undefined)
                          return (
                            <Link
                              key={it.path}
                              to={it.path}
                              data-tile={it.path}
                              className={clsx(
                                'flex min-h-[68px] flex-col justify-between rounded-xl px-3 py-2.5 active:scale-[0.98]',
                                wide && 'col-span-2',
                                dark ? 'bg-white/10 text-white' : 'bg-[#f3f1ec] text-black',
                              )}
                            >
                              <span className="flex items-start justify-between gap-1 text-[13.5px] font-semibold leading-snug">
                                {it.label}
                                {it.vote && <Mail size={13} strokeWidth={1.75} className="mt-0.5 shrink-0 opacity-70" />}
                              </span>
                              {sub && <span className="mt-1 text-[11.5px] opacity-75">{sub}</span>}
                            </Link>
                          )
                        })}
                      </div>
                      </div>
                      ))
                    )}
                  </div>
                )
              })}
            </section>
          )
        })}
      </div>
    </div>
  )
}
