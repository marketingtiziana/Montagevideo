import { Page } from '../components/AppShell'
import { ScreenSchema, SetSchema } from '../components/FormatSchemas'
import { PageHeader } from '../components/ui'
import { formatsTournage, type Line } from '../lib/seed/formatsTournage'

/* Notice visuelle des formats à tourner : définition validée + schémas. Le reste est marqué « Proposition à valider ». */

function Prop() {
  const c = 'var(--v-proposal)'
  return (
    <span
      className="ml-1.5 inline-flex whitespace-nowrap rounded px-1.5 py-[1px] align-middle text-[9.5px] font-semibold tracking-[0.04em]"
      style={{ color: c, background: `color-mix(in srgb, ${c} 10%, transparent)`, boxShadow: `inset 0 0 0 1px color-mix(in srgb, ${c} 22%, transparent)` }}
    >
      Proposition à valider
    </span>
  )
}

function Txt({ l }: { l: Line }) {
  return (
    <>
      <span className={l.p ? 'text-ink-3' : ''}>{l.x}</span>
      {l.p && <Prop />}
    </>
  )
}

export default function FormatsTournage() {
  return (
    <Page wide>
      <PageHeader
        eyebrow="Tiziana Caci"
        title="Formats à tourner"
        description="Les 6 formats vidéo de Tiziana, en schémas : le plateau vu de dessus, ce que voit le spectateur, les étapes et le matériel."
      />

      <div className="mb-6 flex flex-wrap items-center gap-x-5 gap-y-2 rounded-xl border border-line bg-surface px-4 py-2.5 text-[12px] text-ink-2">
        <span className="font-semibold text-ink">Légende</span>
        <span className="flex items-center gap-1.5"><span className="h-3 w-3 rounded-full bg-[var(--c-tz)]" /> Tiziana (pictogramme)</span>
        <span className="flex items-center gap-1.5"><span className="h-2.5 w-3.5 rounded-sm bg-ink-2" /> Caméra</span>
        <span className="flex items-center gap-1.5"><span className="h-3 w-3 rounded-full border border-dashed border-ink-2" /> Pointillés = proposé, à valider</span>
      </div>

      <div className="grid gap-5 lg:grid-cols-2">
        {formatsTournage.map((f) => (
          <article key={f.id} id={f.id} className="card scroll-mt-6 overflow-hidden" data-format={f.id}>
            <div className="border-b border-line p-4">
              <div className="flex items-baseline gap-2.5">
                <span className="display text-[28px] leading-none text-ink-3">{f.n}</span>
                <h2 className="text-[17px] font-semibold leading-snug">{f.name}</h2>
              </div>
              <p className="mt-2 text-[13.5px] leading-relaxed text-ink">{f.def}</p>
            </div>

            <div className="grid gap-3 bg-surface-2 p-3 sm:grid-cols-2">
              <figure className="rounded-lg bg-surface p-2">
                <figcaption className="mb-1 text-[10.5px] font-semibold uppercase tracking-[0.1em] text-ink-3">Plateau · vu de dessus</figcaption>
                <SetSchema f={f} />
              </figure>
              <figure className="rounded-lg bg-surface p-2">
                <figcaption className="mb-1 flex items-baseline justify-between gap-2 text-[10.5px] font-semibold uppercase tracking-[0.1em] text-ink-3">
                  <span>Ce que voit le spectateur</span>
                  <span className="normal-case tracking-normal">Ratio : {f.ratio.toLowerCase()}</span>
                </figcaption>
                <div className="flex min-h-[120px] items-center"><ScreenSchema f={f} /></div>
                <p className="mt-1 text-[11.5px] leading-snug text-ink-2">{f.screenNote}</p>
              </figure>
            </div>

            <div className="grid gap-4 p-4 sm:grid-cols-[1.3fr_1fr]">
              <div>
                <h3 className="eyebrow mb-2">Déroulé</h3>
                <ol className="space-y-1.5">
                  {f.steps.map((s, i) => (
                    <li key={i} className="flex gap-2 text-[12.5px] leading-snug">
                      <span className="tabular w-4 shrink-0 font-semibold text-ink-3">{i + 1}</span>
                      <span><Txt l={s} /></span>
                    </li>
                  ))}
                </ol>
              </div>
              <div>
                <h3 className="eyebrow mb-2">Matériel</h3>
                <ul className="space-y-1.5">
                  {f.gear.map((g, i) => (
                    <li key={i} className="flex gap-2 text-[12.5px] leading-snug">
                      <span className="mt-[7px] h-1 w-1 shrink-0 rounded-full bg-ink-3" />
                      <span><Txt l={g} /></span>
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          </article>
        ))}
      </div>
    </Page>
  )
}
