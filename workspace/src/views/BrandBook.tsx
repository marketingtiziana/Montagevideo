import { FileText } from 'lucide-react'
import { useParams } from 'react-router-dom'
import { Page } from '../components/AppShell'
import { EmptyState, PageHeader } from '../components/ui'
import { adnFynovates } from '../lib/seed/adnFynovates'
import { brandBookTiziana } from '../lib/seed/brandBookTiziana'
import type { BBBlock, BrandBookDoc } from '../lib/seed/brandBookTypes'

/* Lecture seule : transcription des deux documents de marque fournis en PDF (texte repris tel quel). */

const DOCS: Record<string, BrandBookDoc> = { tz: brandBookTiziana, fn: adnFynovates }

const COLS = { 2: 'md:grid-cols-2', 3: 'md:grid-cols-3', 4: 'md:grid-cols-2 xl:grid-cols-4' } as const

function Says({ x }: { x: string }) {
  return (
    <div className="mt-2.5 border-l-2 border-[var(--ink-3)] pl-2.5 text-[12.5px] italic leading-snug text-ink">
      <span className="mr-1 not-italic text-[10px] font-semibold uppercase tracking-[0.12em] text-ink-3">Elle dit</span>
      {x}
    </div>
  )
}

function Block({ b }: { b: BBBlock }) {
  switch (b.t) {
    case 'lead':
      return <p className="display text-[20px] leading-snug text-ink md:text-[22px]">{b.x}</p>
    case 'p':
      return <p className="text-[14px] leading-relaxed text-ink-2">{b.x}</p>
    case 'h':
      return <h3 className="pt-3 text-[11px] font-semibold uppercase tracking-[0.14em] text-ink-3">{b.x}</h3>
    case 'ul':
      return (
        <ul className="space-y-1.5 text-[14px] leading-relaxed text-ink-2">
          {b.items.map((x) => (
            <li key={x} className="flex gap-2.5"><span className="mt-[9px] h-1 w-1 shrink-0 rounded-full bg-[var(--ink-3)]" />{x}</li>
          ))}
        </ul>
      )
    case 'ol':
      return (
        <ol className="space-y-2 text-[14px] leading-relaxed text-ink-2">
          {b.items.map((x, i) => (
            <li key={x} className="flex gap-3"><span className="display w-5 shrink-0 text-[18px] leading-tight text-ink-3">{i + 1}</span>{x}</li>
          ))}
        </ol>
      )
    case 'quote':
      return (
        <figure className="rounded-2xl bg-ink px-5 py-4 text-surface">
          {b.label && <figcaption className="mb-1.5 text-[10.5px] font-semibold uppercase tracking-[0.14em] opacity-70">{b.label}</figcaption>}
          <blockquote className="display text-[18px] leading-snug md:text-[20px]">{b.x}</blockquote>
        </figure>
      )
    case 'note':
      return <p className="rounded-xl border border-dashed border-line-strong bg-surface-2 px-3.5 py-2.5 text-[13px] leading-relaxed text-ink-2">{b.x}</p>
    case 'chips':
      return (
        <div className="flex flex-wrap gap-1.5">
          {b.items.map((x) => (
            <span key={x} className={`rounded-full border px-3 py-1 text-[12.5px] ${b.tone === 'no' ? 'border-[var(--v-expert)] text-[var(--v-expert)]' : b.tone === 'ok' ? 'border-ink bg-ink text-surface' : 'border-line bg-surface text-ink-2'}`}>{x}</span>
          ))}
        </div>
      )
    case 'stats':
      return (
        <div className="grid gap-3 sm:grid-cols-3">
          {b.items.map(([v, l]) => (
            <div key={v} className="rounded-2xl border border-line bg-surface p-4">
              <div className="display text-[34px] leading-none text-ink">{v}</div>
              <div className="mt-1.5 text-[12.5px] text-ink-3">{l}</div>
            </div>
          ))}
        </div>
      )
    case 'table':
      return (
        <>
        {/* smartphone : chaque ligne devient une fiche */}
        <div className="divide-y divide-line rounded-xl border border-line bg-surface sm:hidden">
          {b.rows.map((r, i) => (
            <div key={i} className="px-3 py-2.5 text-[13px] leading-relaxed">
              <div className="font-medium text-ink">{r[0]}</div>
              {r.slice(1).map((c, j) => (
                <div key={j} className="mt-1 text-ink-2">
                  <span className="mr-1.5 text-[10.5px] font-semibold uppercase tracking-[0.08em] text-ink-3">{b.head[j + 1]}</span>
                  {c}
                </div>
              ))}
            </div>
          ))}
        </div>
        <div className="overflow-x-auto rounded-xl border border-line max-sm:hidden">
          <table className="w-full min-w-[560px] border-collapse text-left text-[13px]">
            <thead>
              <tr className="bg-surface-2">
                {b.head.map((h) => <th key={h} className="px-3 py-2 text-[11px] font-semibold uppercase tracking-[0.08em] text-ink-3">{h}</th>)}
              </tr>
            </thead>
            <tbody>
              {b.rows.map((r, i) => (
                <tr key={i} className="border-t border-line align-top">
                  {r.map((c, j) => <td key={j} className={`px-3 py-2 leading-relaxed ${j === 0 ? 'font-medium text-ink' : 'text-ink-2'}`}>{c}</td>)}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        </>
      )
    case 'cards':
      return (
        <div className={`grid gap-3 ${COLS[b.cols ?? 3]}`}>
          {b.items.map((c, i) => (
            <div key={i} className="rounded-2xl border border-line bg-surface p-4">
              {c.k && <div className="mb-1 text-[10.5px] font-semibold uppercase tracking-[0.14em] text-ink-3">{c.k}</div>}
              {c.title && <div className="text-[15px] font-semibold leading-snug text-ink">{c.title}</div>}
              {c.body && <p className="mt-1.5 text-[13px] leading-relaxed text-ink-2">{c.body}</p>}
              {c.list && (
                <ul className="mt-2 space-y-1 text-[13px] leading-relaxed text-ink-2">
                  {c.list.map((x) => <li key={x} className="flex gap-2"><span className="mt-[8px] h-1 w-1 shrink-0 rounded-full bg-[var(--ink-3)]" />{x}</li>)}
                </ul>
              )}
              {c.says && <Says x={c.says} />}
            </div>
          ))}
        </div>
      )
  }
}

export default function BrandBook() {
  const { id = '' } = useParams()
  const doc = DOCS[id]
  if (!doc) return <Page><EmptyState title="Document introuvable" /></Page>
  return (
    <Page>
      <PageHeader eyebrow={doc.eyebrow} title={doc.title} description={doc.intro} />
      <p className="-mt-3 mb-6 flex items-center gap-1.5 text-[12px] text-ink-3"><FileText size={13} /> Source : {doc.source} · transcription fidèle, texte non modifié</p>

      <div className="grid gap-8 lg:grid-cols-[200px_1fr]">
        <nav className="hidden lg:block">
          <ol className="sticky top-4 space-y-1 text-[12.5px]">
            {doc.sections.map((s) => (
              <li key={s.id}>
                <a href={`#${s.id}`} onClick={(e) => { e.preventDefault(); document.getElementById(s.id)?.scrollIntoView({ behavior: 'smooth' }) }} className="flex gap-2 rounded-md px-2 py-1 text-ink-2 hover:bg-surface-2 hover:text-ink">
                  <span className="w-5 shrink-0 text-ink-3">{s.n}</span>
                  <span>{s.kicker ?? s.title}</span>
                </a>
              </li>
            ))}
          </ol>
        </nav>

        <div className="min-w-0 space-y-14">
          {doc.sections.map((s) => (
            <section key={s.id} id={s.id} className="scroll-mt-4">
              <div className="mb-5 border-b border-line pb-3">
                <div className="eyebrow mb-1.5">{s.n}{s.kicker ? ` · ${s.kicker}` : ''}</div>
                <h2 className="display text-[28px] leading-[1.1] text-ink md:text-[32px]">{s.title}</h2>
                {s.sub && <p className="mt-2 max-w-[760px] text-[14px] leading-relaxed text-ink-2">{s.sub}</p>}
              </div>
              <div className="space-y-4">
                {s.blocks.map((b, i) => <Block key={i} b={b} />)}
              </div>
            </section>
          ))}
        </div>
      </div>
    </Page>
  )
}
