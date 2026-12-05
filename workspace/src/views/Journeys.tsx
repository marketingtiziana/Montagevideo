import { ArrowRight, Ban } from 'lucide-react'
import { Fragment, useEffect } from 'react'
import { useLocation } from 'react-router-dom'
import { Page } from '../components/AppShell'
import { CtaBadge } from '../components/CtaBits'
import { PageHeader, Section } from '../components/ui'
import { PLATFORM_IDS, PLATFORMS } from '../lib/constants'
import { ctaByPlatform, ctaById, ctaStop, type CtaId } from '../lib/seed/cta'

/* Page simplifiée : un contenu = un objectif = une phrase de CTA. */

const GOALS: { n: string; title: string; who: string; path: string[]; ctas: CtaId[] }[] = [
  { n: '1', title: 'Faire découvrir l’expertise', who: 'Fynovates', path: ['Story ou Reel', 'Commentaire', 'Simon envoie la vidéo', 'Vidéo YouTube'], ctas: ['video'] },
  { n: '2', title: 'Obtenir une prise de contact', who: 'Fynovates', path: ['Story de conversion', 'Message ou lien en bio', 'Qualification'], ctas: ['rdv', 'message', 'bio'] },
  { n: '3', title: 'Créer la relation avec Tiziana', who: 'Tiziana', path: ['Story Tiziana', 'Interaction'], ctas: ['interaction'] },
]

export default function Journeys() {
  const loc = useLocation()
  useEffect(() => {
    if (loc.hash) document.getElementById(loc.hash.slice(1))?.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }, [loc.hash])
  const soft = ctaById.soft

  return (
    <Page>
      <PageHeader
        eyebrow="Stratégie"
        title="Parcours & CTA"
        description="Un contenu a un seul objectif. Choisis l’objectif, puis utilise la phrase indiquée. La plupart des contenus n’ont pas de CTA commercial."
      />

      <Section title="3 objectifs possibles">
        <div className="grid gap-4 lg:grid-cols-3">
          {GOALS.map((g) => (
            <div key={g.n} className="card flex flex-col p-5">
              <div className="flex items-baseline gap-2.5">
                <span className="display text-[30px] leading-none text-ink-3">{g.n}</span>
                <div>
                  <div className="text-[15px] font-semibold leading-snug">{g.title}</div>
                  <div className="text-[11.5px] text-ink-3">Comptes {g.who}</div>
                </div>
              </div>

              <div className="mt-4 flex flex-wrap items-center gap-1.5 text-[12px]">
                {g.path.map((s, i) => (
                  <Fragment key={s}>
                    <span className="rounded-md bg-surface-2 px-2 py-1">{s}</span>
                    {i < g.path.length - 1 && <ArrowRight size={12} className="text-ink-3" />}
                  </Fragment>
                ))}
              </div>

              <div className="mt-4 space-y-3">
                {g.ctas.map((id) => {
                  const c = ctaById[id]
                  return (
                    <div key={id} id={`cta-${id}`} className="scroll-mt-6 border-t border-line pt-3">
                      <div className="eyebrow mb-1.5">{c.name}</div>
                      <div className="rounded-md bg-ink px-3 py-2 text-[13px] font-medium text-surface">{id === 'interaction' ? c.wordings.join(' · ') : `« ${c.wordings[0]} »`}</div>
                      <p className="mt-1.5 text-[12px] leading-relaxed text-ink-3">Sur : {c.where.join(' · ')}</p>
                    </div>
                  )
                })}
              </div>
            </div>
          ))}
        </div>

        <div id="cta-soft" className="mt-4 scroll-mt-6 rounded-xl border border-dashed border-line-strong bg-surface p-4">
          <div className="text-[14px] font-semibold">Tout le reste : pas de CTA commercial</div>
          <p className="mt-1 text-[12.5px] leading-relaxed text-ink-2">
            Le contenu apporte de la valeur et renvoie au mieux vers un autre contenu, par exemple « {soft.wordings[0]} ». Concerne : {soft.where.join(' · ')}.
          </p>
        </div>
      </Section>

      <Section title="Aide-mémoire par plateforme">
        <div className="overflow-x-auto rounded-xl border border-line">
          <table className="w-full min-w-[560px] text-left text-[13px]">
            <tbody>
              {PLATFORM_IDS.flatMap((p) =>
                ctaByPlatform[p].map((r, i) => (
                  <tr key={p + r.content} className="border-t border-line first:border-t-0">
                    <td className="w-[200px] px-3 py-2 align-top">
                      {i === 0 && (
                        <span className="inline-flex items-center gap-1.5 font-semibold">
                          <span className="h-2 w-2 rounded-full" style={{ background: PLATFORMS[p].color }} />
                          {PLATFORMS[p].label}
                        </span>
                      )}
                    </td>
                    <td className="px-3 py-2 text-ink-2">{r.content}</td>
                    <td className="px-3 py-2 text-right"><CtaBadge id={r.cta} link={false} /></td>
                  </tr>
                )),
              )}
            </tbody>
          </table>
        </div>
      </Section>

      <Section title="On ne fait plus">
        <ul className="space-y-1.5">
          {ctaStop.map((s) => (
            <li key={s} className="flex gap-2 text-[13px]">
              <Ban size={14} className="mt-0.5 shrink-0 text-[var(--v-expert)]" />
              {s}
            </li>
          ))}
        </ul>
        <p className="mt-2 text-[12px] text-ink-3">Raison : ils attirent des prospects insuffisamment qualifiés.</p>
      </Section>
    </Page>
  )
}
