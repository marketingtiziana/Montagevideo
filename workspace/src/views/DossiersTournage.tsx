import { useEffect } from 'react'
import { useLocation } from 'react-router-dom'
import { Page } from '../components/AppShell'
import { PageHeader } from '../components/ui'
import { dossiersTournage, type DossierTournage } from '../lib/seed/dossiersTournage'

/* Dossiers de tournage de Tiziana : un dossier par vidéo (tableau.png + script.txt),
   dans l'ordre conseillé. Textes retranscrits mot pour mot du document de l'équipe. */

const BASE = import.meta.env.BASE_URL
const DIR = `${BASE}dossiers-tournage`
const NAVY = '#173f73'
const OR = '#a8823f'
const ROUGE = '#c8463d'

const ATTENTES = [
  'Ton : comme en rendez-vous avec un client. Calme, direct, rassurant. Jamais alarmiste, jamais « optimisation », jamais « payer zéro impôt ».',
  'Tutoiement du début à la fin.',
  "Regard caméra pendant l'accroche et l'appel à l'action. Le reste du temps, tu peux regarder l'iPad.",
  "Rythme : phrases courtes. Marque une pause d'une seconde après chaque idée clé, le monteur s'en sert pour couper.",
  "Tableau : un seul dessin, construit dans l'ordre du déroulé. On n'efface jamais. À la fin, ton tableau doit ressembler à tableau.png.",
  "Couleurs au stylet : navy pour la structure, or pour l'idée clé, rouge pour les risques.",
  "Le texte est un guide : tu peux reformuler avec tes mots, mais garde l'accroche et l'appel à l'action mot pour mot.",
  "Aucun montant promis. On parle d'« estimation » et de « selon ta situation ».",
  'Si tu te trompes, reprends la phrase entière depuis le début. Le monteur coupera.',
]
const AVANT = [
  'iPad + stylet, appli de dessin, fond blanc.',
  "Astuce : importe tableau.png en calque à 15 % d'opacité et repasse dessus en direct. Le dessin sera propre du premier coup.",
  "Deux enregistrements en même temps : l'écran de l'iPad, et la caméra face à toi. Un clap au début pour synchroniser.",
  'Micro cravate. Lumière de face. Fond sobre.',
  'Lis le script une fois à voix haute et chronomètre-toi. Vise la durée indiquée, à 30 secondes près.',
]
const APRES = [
  'Sous-titres incrustés sur toute la vidéo : la majorité regarde sans le son.',
  "Plans : face caméra pendant l'accroche et l'appel à l'action. Plein écran tableau pour le reste, avec Tiziana en petite incrustation dans un coin.",
  "Export 16:9 pour la page. Découper aussi l'accroche en 9:16 (15 à 30 secondes) pour la pub.",
  'Dernière image : tableau complet pendant 3 secondes, avec le texte « Réserve ton appel juste en dessous ».',
]

function Puces({ items }: { items: string[] }) {
  return (
    <ul className="space-y-1.5">
      {items.map((t) => (
        <li key={t} className="flex gap-2 text-[13px] leading-relaxed text-ink">
          <span className="mt-[7px] h-1.5 w-1.5 flex-none rounded-full bg-ink-3" />
          <span>{t}</span>
        </li>
      ))}
    </ul>
  )
}

function Telecharger({ href, label, download }: { href: string; label: string; download: string }) {
  return (
    <a
      href={href}
      download={download}
      className="inline-flex items-center gap-1.5 rounded-lg border border-line bg-surface px-3 py-1.5 font-mono text-[12px] text-ink hover:border-ink-3"
    >
      <span aria-hidden>↓</span>
      {label}
    </a>
  )
}

function Dossier({ d }: { d: DossierTournage }) {
  const dir = `${DIR}/${d.dossier}`
  return (
    <article id={d.dossier} className="card scroll-mt-6 overflow-hidden" data-dossier={d.dossier}>
      <header className="border-b border-line p-4 md:p-5">
        <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
          <span className="display text-[30px] leading-none text-ink-3">{d.n}</span>
          <h2 className="text-[19px] font-semibold leading-snug">{d.titre}</h2>
          <span className="rounded-md bg-surface-2 px-2 py-0.5 font-mono text-[11.5px] text-ink-2">📁 {d.dossier}</span>
        </div>
        <p className="mt-2 text-[13px] text-ink-2">
          <b className="text-ink">Durée cible :</b> {d.duree} · <b className="text-ink">Utilisée sur :</b> {d.utiliseeSur}
        </p>
        <p className="mt-1.5 text-[13.5px] leading-relaxed text-ink">
          <b>Objectif :</b> {d.objectif}
        </p>
      </header>

      <div className="grid gap-0 lg:grid-cols-[minmax(0,5fr)_minmax(0,6fr)]">
        <div className="border-b border-line bg-surface-2 p-4 lg:border-b-0 lg:border-r">
          <div className="lg:sticky lg:top-4">
            <figure>
              <figcaption className="mb-2 flex items-baseline justify-between gap-2">
                <span className="font-mono text-[12px] font-semibold text-ink">tableau.png</span>
                <span className="text-[11.5px] text-ink-2">Le dessin final, ce que ton tableau doit montrer à la fin</span>
              </figcaption>
              <a href={`${dir}/tableau.png`} target="_blank" rel="noreferrer">
                <img src={`${dir}/tableau.png`} alt={`Dessin final du tableau, ${d.titre}`} className="w-full rounded-lg border border-line bg-white" loading="lazy" />
              </a>
            </figure>
            <div className="mt-3 flex flex-wrap gap-2">
              <Telecharger href={`${dir}/tableau.png`} label="tableau.png" download={`${d.dossier}-tableau.png`} />
              <Telecharger href={`${dir}/script.txt`} label="script.txt" download={`${d.dossier}-script.txt`} />
            </div>
          </div>
        </div>

        <div className="p-4 md:p-5">
          <div className="mb-3 font-mono text-[12px] font-semibold text-ink">script.txt</div>
          <ol className="space-y-5">
            {d.plans.map((p) => {
              const face = /face caméra/.test(p.titre)
              return (
                <li key={p.temps}>
                  <div className="flex flex-wrap items-center gap-2">
                    <span className="rounded-md px-2 py-0.5 font-mono text-[11.5px] font-semibold text-white" style={{ background: face ? OR : NAVY }}>
                      {p.temps}
                    </span>
                    <h3 className="text-[14px] font-semibold leading-snug">{p.titre}</h3>
                  </div>
                  <blockquote className="mt-2 border-l-[3px] pl-3 text-[14px] leading-relaxed text-ink" style={{ borderColor: face ? OR : NAVY }}>
                    {p.quote}
                  </blockquote>
                  <div className="mt-2 rounded-lg bg-surface-2 px-3 py-2">
                    <div className="mb-1 text-[10.5px] font-semibold uppercase tracking-[0.1em] text-ink-3">Ce qu'on attend de toi</div>
                    <Puces items={p.notes} />
                  </div>
                </li>
              )
            })}
          </ol>

          <div className="mt-6 rounded-xl border-2 px-4 py-3" style={{ borderColor: ROUGE, background: '#fdf1ef' }}>
            <div className="mb-1.5 text-[12px] font-bold uppercase tracking-[0.08em]" style={{ color: ROUGE }}>
              À vérifier avant de tourner
            </div>
            <Puces items={d.verifier} />
          </div>
        </div>
      </div>
    </article>
  )
}

export default function DossiersTournage() {
  const { hash } = useLocation()
  useEffect(() => {
    if (hash) document.getElementById(hash.slice(1))?.scrollIntoView({ block: 'start' })
  }, [hash])
  const longues = dossiersTournage.filter((d) => d.n <= 3)
  const courtes = dossiersTournage.filter((d) => d.n >= 4)

  return (
    <Page wide>
      <PageHeader
        eyebrow="Fynovates · Dossier de tournage pour Tiziana"
        title="Dossiers de tournage"
        description="Un dossier par vidéo. Huit vidéos à tourner, un script par vidéo."
        actions={<Telecharger href={`${DIR}/dossier-tournage-tiziana.zip`} label="Tout télécharger (.zip)" download="dossier-tournage-tiziana.zip" />}
      />

      <section className="mb-6 grid gap-4 lg:grid-cols-[minmax(0,6fr)_minmax(0,5fr)]">
        <div className="card p-4 md:p-5">
          <div className="mb-2 text-[11px] font-semibold uppercase tracking-[0.1em] text-ink-3">Dans chaque dossier</div>
          <ul className="space-y-2 text-[13.5px] leading-relaxed">
            <li>
              <span className="font-mono font-semibold">tableau.png</span> : le dessin final, sans titre. C'est ce que ton tableau doit montrer à la fin de la vidéo.
            </li>
            <li>
              <span className="font-mono font-semibold">script.txt</span> : le texte à dire, plan par plan, avec ce qu'on attend de toi et ce que tu dessines à chaque moment.
            </li>
          </ul>
          <div className="mt-4 rounded-lg px-3 py-2 text-[13px] font-medium" style={{ background: '#fdf1ef', color: ROUGE }}>
            Avant chaque tournage, lis la rubrique « À vérifier avant de tourner » en bas du script.
          </div>
        </div>

        <div className="card p-4 md:p-5">
          <div className="mb-2 text-[11px] font-semibold uppercase tracking-[0.1em] text-ink-3">Ordre conseillé de tournage</div>
          <p className="mb-1.5 text-[12.5px] text-ink-2">D'abord les plus longues, à faire reposée</p>
          <div className="flex flex-wrap gap-1.5">
            {longues.map((d) => (
              <a key={d.n} href={`#/dossiers-tournage#${d.dossier}`} onClick={(e) => { e.preventDefault(); document.getElementById(d.dossier)?.scrollIntoView({ behavior: 'smooth' }) }} className="rounded-full px-2.5 py-1 text-[12.5px] font-medium text-white" style={{ background: NAVY }}>
                {d.n} {d.titre}
              </a>
            ))}
          </div>
          <p className="mb-1.5 mt-3 text-[12.5px] text-ink-2">Puis 4 à 8, les vidéos courtes des landings</p>
          <div className="flex flex-wrap gap-1.5">
            {courtes.map((d) => (
              <a key={d.n} href={`#/dossiers-tournage#${d.dossier}`} onClick={(e) => { e.preventDefault(); document.getElementById(d.dossier)?.scrollIntoView({ behavior: 'smooth' }) }} className="rounded-full border px-2.5 py-1 text-[12.5px] font-medium" style={{ borderColor: OR, color: OR }}>
                {d.n} {d.titre}
              </a>
            ))}
          </div>
        </div>
      </section>

      <details className="card mb-8 p-4 md:p-5">
        <summary className="cursor-pointer text-[14px] font-semibold">Mode d'emploi : les consignes qui valent pour les huit vidéos</summary>
        <div className="mt-4 grid gap-5 md:grid-cols-3">
          <div>
            <div className="mb-2 text-[12.5px] font-semibold">Ce qu'on attend de toi, Tiziana</div>
            <Puces items={ATTENTES} />
          </div>
          <div>
            <div className="mb-2 text-[12.5px] font-semibold">Avant de tourner</div>
            <Puces items={AVANT} />
          </div>
          <div>
            <div className="mb-2 text-[12.5px] font-semibold">Après le tournage (pour le monteur)</div>
            <Puces items={APRES} />
          </div>
        </div>
      </details>

      <h2 className="mb-3 text-[12px] font-semibold uppercase tracking-[0.1em] text-ink-3">1 à 3 · Les plus longues, à faire reposée</h2>
      <div className="mb-10 space-y-6">{longues.map((d) => <Dossier key={d.n} d={d} />)}</div>
      <h2 className="mb-3 text-[12px] font-semibold uppercase tracking-[0.1em] text-ink-3">4 à 8 · Les vidéos courtes des landings</h2>
      <div className="space-y-6">{courtes.map((d) => <Dossier key={d.n} d={d} />)}</div>
    </Page>
  )
}
