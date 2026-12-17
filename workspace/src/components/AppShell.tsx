import clsx from 'clsx'
import { CalendarDays, ChevronLeft, Lock, ChevronRight, Clapperboard, Mail, Moon, Search, X } from 'lucide-react'
import { Fragment, useEffect, useState, type CSSProperties, type ReactNode } from 'react'
import { Link, NavLink, useLocation } from 'react-router-dom'
import { findNav, NAV } from '../lib/nav'
import { CommandPalette } from './CommandPalette'
import { IdeaSheet, ImageSheet, LongFormSheet, ProblemSheet } from './Sheets'
import { useBrandReady } from './brand/BrandParts'
import { Button, IconButton } from './ui'

export function applyTheme(t: string) {
  if (t === 'system') document.documentElement.removeAttribute('data-theme')
  else document.documentElement.setAttribute('data-theme', t)
}
function toggleTheme() {
  const dark =
    document.documentElement.getAttribute('data-theme') === 'dark' ||
    (!document.documentElement.getAttribute('data-theme') && window.matchMedia('(prefers-color-scheme: dark)').matches)
  const next = dark ? 'light' : 'dark'
  applyTheme(next)
  try {
    localStorage.setItem('theme', next)
  } catch {
    /* storage unavailable */
  }
}

export function AppShell({ children }: { children: ReactNode }) {
  const [search, setSearch] = useState(false)
  const [mobileNav, setMobileNav] = useState(false)
  const loc = useLocation()
  useBrandReady()

  useEffect(() => setMobileNav(false), [loc.pathname])
  useEffect(() => {
    const h = (e: KeyboardEvent) => {
      const typing = /INPUT|TEXTAREA|SELECT/.test((e.target as HTMLElement)?.tagName) || (e.target as HTMLElement)?.isContentEditable
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
        e.preventDefault()
        setSearch((s) => !s)
      } else if (!typing && e.key === '/') {
        e.preventDefault()
        setSearch(true)
      }
    }
    window.addEventListener('keydown', h)
    return () => window.removeEventListener('keydown', h)
  }, [])

  const here = findNav(loc.pathname)
  const isCanvas = loc.pathname === '/map'
  const isHome = loc.pathname === '/'

  return (
    <div className="flex h-full">
      {/* Sidebar */}
      <aside
        className={clsx(
          'fixed inset-y-0 left-0 z-30 flex w-[248px] shrink-0 flex-col border-r border-line bg-surface-2 transition-transform lg:static lg:translate-x-0',
          mobileNav ? 'translate-x-0 shadow-[var(--shadow-lg)]' : '-translate-x-full',
        )}
      >
        <div className="flex h-14 items-center justify-between gap-2 border-b border-line px-4">
          <div className="min-w-0">
            <div className="text-[11px] font-semibold tracking-[0.28em] text-ink">FYNOVATES</div>
            <div className="truncate text-[10.5px] text-ink-3">Guide stratégique &amp; créatif</div>
          </div>
          <IconButton label="Fermer le menu" className="lg:hidden" onClick={() => setMobileNav(false)}>
            <X size={15} />
          </IconButton>
        </div>
        <div className="px-3 pt-3">
          <button
            type="button"
            onClick={() => setSearch(true)}
            className="flex h-8 w-full items-center gap-2 rounded-md border border-line bg-surface px-2.5 text-[12.5px] text-ink-3 hover:border-line-strong"
          >
            <Search size={13} />
            Rechercher
            <kbd className="ml-auto rounded border border-line px-1 text-[10px]">⌘K</kbd>
          </button>
        </div>
        <nav className="flex-1 overflow-y-auto px-3 py-3 scroll-thin" aria-label="Navigation principale">
          {NAV.map((g) =>
            g.minimal ? (
              <div key={g.label} className={NAV[NAV.indexOf(g) + 1]?.minimal ? 'mb-1.5' : 'mb-4'}>
                {g.items.map((it) => (
                  <NavLink
                    key={it.path}
                    to={it.path}
                    end
                    data-minimal={it.path}
                    className={({ isActive }) =>
                      clsx(
                        'flex h-9 items-center gap-2 rounded-lg border px-2.5 text-[13px] font-medium transition-colors',
                        it.locked
                          ? clsx('border-dashed border-line text-ink-3', isActive && 'bg-surface-3')
                          : isActive ? 'border-ink bg-ink text-surface' : 'border-line text-ink hover:border-line-strong hover:bg-surface-3',
                      )
                    }
                  >
                    {it.symbol ? (
                      <span className="flex h-[18px] w-[18px] shrink-0 items-center justify-center rounded-full border border-current text-[10.5px] font-semibold leading-none opacity-80">{it.symbol}</span>
                    ) : it.locked ? (
                      <Lock size={13} strokeWidth={1.75} className="shrink-0" />
                    ) : (
                      <CalendarDays size={14} strokeWidth={1.75} className="shrink-0" />
                    )}
                    <span className="truncate">{it.label}</span>
                  </NavLink>
                ))}
              </div>
            ) : (
            <div key={g.label} className={clsx(g.whiteBox === 'top' ? 'mb-0' : 'mb-4', g.highlight && 'rounded-lg p-1.5', g.whiteBox && 'border-x border-line bg-white px-1.5', g.whiteBox === 'top' && 'rounded-t-lg border-t pt-1.5 pb-2', g.whiteBox === 'bottom' && 'rounded-b-lg border-b pb-1.5', g.cinema && 'rounded-lg border border-line bg-surface p-1.5')} style={g.highlight ? { background: g.bg ?? '#0d082e' } : undefined}>
              {g.cinema ? (
                <div className="eyebrow flex items-center gap-1.5 px-2 pb-1.5 pt-1">
                  <Clapperboard size={11} strokeWidth={2} />
                  {g.label}
                </div>
              ) : (
                <div className={clsx('eyebrow px-2 pb-1.5', g.whiteBox && 'pt-1 !text-black', g.highlight && (g.whiteLabel ? 'pt-1 !text-white' : 'pt-1 !text-white/60'))}>{g.label}</div>
              )}
              {g.items.map((it, ii) => (
                <Fragment key={it.path}>
                {it.section && it.section !== g.items[ii - 1]?.section && (
                  <div className={clsx('mx-2 mb-1 mt-2.5 flex items-center gap-1.5 border-t pt-2.5 text-[10px] font-semibold uppercase tracking-[0.14em]', g.highlight ? 'border-white/15 text-white/70' : 'border-line text-ink-3')}>
                    <Clapperboard size={11} strokeWidth={2} />
                    {it.section}
                  </div>
                )}
                <NavLink
                  key={it.path}
                  to={it.path}
                  end
                  style={g.highlight ? ({ '--hl': g.bg ?? '#0d082e' } as CSSProperties) : undefined}
                  className={({ isActive }) =>
                    clsx(
                      'flex h-[30px] items-center rounded-md px-2 text-[13px] transition-colors',
                      g.cinema
                        ? isActive
                          ? 'bg-ink font-medium text-surface'
                          : 'font-medium text-ink hover:bg-surface-3'
                        : g.whiteBox
                        ? isActive
                          ? 'bg-black/[0.07] font-semibold text-black'
                          : 'font-medium text-black hover:bg-black/[0.04]'
                        : g.highlight
                        ? isActive
                          ? 'bg-white font-semibold text-[var(--hl)]'
                          : 'font-medium text-white hover:bg-white/10'
                        : isActive
                          ? 'bg-surface font-medium text-ink shadow-[var(--shadow)] ring-1 ring-line'
                          : 'text-ink-2 hover:bg-surface-3 hover:text-ink',
                    )
                  }
                >
                  <span className={clsx('truncate', it.locked && 'opacity-55')}>{it.label}</span>
                  {it.vote && <Mail size={12} strokeWidth={1.75} className="ml-auto shrink-0 opacity-60" aria-label="Vote en cours" />}
                  {it.locked && <span className="ml-auto shrink-0 rounded border border-line px-1 text-[9.5px] uppercase tracking-[0.08em] text-ink-3">Indispo</span>}
                </NavLink>
                </Fragment>
              ))}
            </div>
            ),
          )}
        </nav>
        <div className="border-t border-line p-3">
          <Button variant="ghost" size="sm" className="w-full justify-start" icon={<Moon size={14} />} onClick={toggleTheme}>
            Clair / sombre
          </Button>
        </div>
      </aside>
      {mobileNav && <div className="fixed inset-0 z-20 bg-[rgb(17_17_20/0.2)] lg:hidden" onClick={() => setMobileNav(false)} />}

      {/* Main */}
      <div className="flex min-w-0 flex-1 flex-col">
        <header className="flex h-14 shrink-0 items-center gap-2 border-b border-line bg-bg/90 px-3 backdrop-blur md:px-6">
          {/* Smartphone : accueil en tuiles, chaque page s’ouvre avec une flèche retour */}
          {isHome ? (
            <span className="text-[11px] font-semibold tracking-[0.28em] text-ink lg:hidden">FYNOVATES</span>
          ) : (
            <Link to="/" aria-label="Retour à l’accueil" data-back className="-ml-1.5 flex h-9 w-9 items-center justify-center rounded-lg text-ink hover:bg-surface-2 lg:hidden">
              <ChevronLeft size={22} />
            </Link>
          )}
          <nav aria-label="Fil d’Ariane" className={clsx('flex min-w-0 items-center gap-1.5 text-[12.5px] text-ink-3', isHome && 'max-lg:hidden')}>
            <span className="hidden sm:inline">Guide</span>
            {here && (
              <>
                <ChevronRight size={12} className="hidden sm:inline" />
                <span className="hidden sm:inline">{here.group.label}</span>
                <ChevronRight size={12} className="hidden sm:inline" />
                <span className="truncate font-medium text-ink max-lg:text-[15px] max-lg:font-semibold">{here.item.label}</span>
              </>
            )}
          </nav>
          <div className="ml-auto flex items-center gap-2">
            <Button variant="ghost" size="sm" icon={<Search size={14} />} onClick={() => setSearch(true)} aria-label="Rechercher">
              <span className="hidden sm:inline">Rechercher</span>
            </Button>
          </div>
        </header>
        <main className={clsx('min-h-0 flex-1', isCanvas ? 'overflow-hidden' : 'overflow-y-auto scroll-thin')}>{children}</main>
      </div>

      <CommandPalette open={search} onClose={() => setSearch(false)} />
      <IdeaSheet />
      <ProblemSheet />
      <LongFormSheet />
      <ImageSheet />
    </div>
  )
}

export function Page({ children, wide }: { children: ReactNode; wide?: boolean }) {
  return <div className={clsx('mx-auto w-full px-4 py-5 md:px-8 lg:py-8', wide ? 'max-w-[1480px]' : 'max-w-[1240px]')}>{children}</div>
}
