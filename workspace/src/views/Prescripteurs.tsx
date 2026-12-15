import { Check, ChevronDown, Copy, ExternalLink, Search } from 'lucide-react'
import { useMemo, useState } from 'react'
import { Page } from '../components/AppShell'
import { PageHeader, Section } from '../components/ui'
import { P_FAMS, P_GARDEFOUS, P_LEVIERS, P_METHODE, PRESCRIPTEURS, type PFam, type Prescripteur } from '../lib/seed/prescripteurs'

/* Prescripteurs LinkedIn : liste de travail des profils à contacter, avec ce que chacun gagne. Lecture seule. */

const PRIO: Record<number, { label: string; cls: string }> = {
  1: { label: 'Priorité 1', cls: 'bg-[#6b1414] text-white' },
  2: { label: 'Priorité 2', cls: 'bg-[#0d082e] text-white' },
  3: { label: 'Priorité 3', cls: 'bg-surface-2 text-ink-2 border border-line' },
}
const FAM_LABEL = Object.fromEntries(P_FAMS.map((f) => [f.id, f.label])) as Record<PFam, string>
const liSearch = (k: string) => `https://www.linkedin.com/search/results/people/?keywords=${encodeURIComponent(k)}`

function CopyHook({ text }: { text: string }) {
  const [done, setDone] = useState(false)
  return (
    <button
      type="button"
      data-copyhook
      onClick={async () => {
        try {
          await navigator.clipboard.writeText(text)
          setDone(true)
          setTimeout(() => setDone(false), 1500)
        } catch {
          /* presse-papiers indisponible */
        }
      }}
      className={`inline-flex shrink-0 items-center gap-1.5 rounded-lg px-2.5 py-1.5 text-[12px] font-medium ${done ? 'bg-emerald-600 text-white' : 'border border-line bg-white text-ink hover:bg-surface-2'}`}
    >
      {done ? <Check size={13} /> : <Copy size={13} />}
      {done ? 'Copié' : 'Copier'}
    </button>
  )
}

export function PrescripteursContent() {
  const [fam, setFam] = useState<PFam | 'all'>('all')
  const [prio, setPrio] = useState<0 | 1 | 2 | 3>(0)
  const [q, setQ] = useState('')
  const [open, setOpen] = useState<string | null>(null)

  const list = useMemo(() => {
    const n = q.trim().toLowerCase()
    return PRESCRIPTEURS.filter(
      (p) =>
        (fam === 'all' || p.fam === fam) &&
        (prio === 0 || p.prio === prio) &&
        (!n || [p.name, p.why, ...p.search, ...p.them, ...p.us, ...p.formats].join(' ').toLowerCase().includes(n)),
    ).sort((a, b) => a.prio - b.prio)
  }, [fam, prio, q])

  const chip = (active: boolean) =>
    `shrink-0 rounded-full px-3 py-1.5 text-[12.5px] font-medium ${active ? 'bg-[#0d082e] text-white' : 'border border-line bg-white text-ink-2 hover:bg-surface-2'}`

  const card = (p: Prescripteur) => {
    const isOpen = open === p.id
    return (
      <article key={p.id} data-presc={p.id} className="overflow-hidden rounded-2xl border border-line bg-surface">
        <button
          type="button"
          data-presc-toggle
          onClick={() => setOpen(isOpen ? null : p.id)}
          className="flex w-full items-start gap-3 p-4 text-left lg:pointer-events-none"
        >
          <div className="min-w-0 flex-1">
            <div className="mb-1.5 flex flex-wrap items-center gap-1.5">
              <span className={`rounded-full px-2 py-0.5 text-[10.5px] font-semibold ${PRIO[p.prio].cls}`}>{PRIO[p.prio].label}</span>
              <span className="text-[11px] text-ink-3">{FAM_LABEL[p.fam]}</span>
            </div>
            <h3 className="text-[15.5px] font-semibold leading-snug text-ink">{p.name}</h3>
            <p className="mt-1 text-[13px] leading-relaxed text-ink-2">{p.why}</p>
          </div>
          <ChevronDown size={18} className={`mt-1 shrink-0 text-ink-3 transition-transform lg:hidden ${isOpen ? 'rotate-180' : ''}`} />
        </button>

        <div className={`${isOpen ? 'block' : 'hidden'} border-t border-line px-4 pb-4 pt-3 lg:block`}>
          <div className="grid gap-3 md:grid-cols-2 [&>*]:min-w-0">
            <div className="rounded-xl bg-[#eef4ef] p-3">
              <div className="mb-1.5 text-[11.5px] font-semibold uppercase tracking-[.06em] text-[#123d2a]">Ce qu’ils y gagnent</div>
              <ul className="space-y-1.5 text-[13px] leading-snug text-ink">
                {p.them.map((x) => (
                  <li key={x} className="flex gap-2"><span className="mt-[7px] h-1 w-1 shrink-0 rounded-full bg-[#123d2a]" />{x}</li>
                ))}
              </ul>
            </div>
            <div className="rounded-xl bg-[#eeedf5] p-3">
              <div className="mb-1.5 text-[11.5px] font-semibold uppercase tracking-[.06em] text-[#0d082e]">Ce qu’on y gagne</div>
              <ul className="space-y-1.5 text-[13px] leading-snug text-ink">
                {p.us.map((x) => (
                  <li key={x} className="flex gap-2"><span className="mt-[7px] h-1 w-1 shrink-0 rounded-full bg-[#0d082e]" />{x}</li>
                ))}
              </ul>
            </div>
          </div>

          <div className="mt-3">
            <div className="mb-1.5 text-[11.5px] font-semibold text-ink-3">Formats de collaboration</div>
            <div className="flex flex-wrap gap-1.5">
              {p.formats.map((f) => (
                <span key={f} className="rounded-md border border-line bg-white px-2 py-1 text-[12px] text-ink-2">{f}</span>
              ))}
            </div>
          </div>

          <div className="mt-3">
            <div className="mb-1.5 text-[11.5px] font-semibold text-ink-3">À taper dans la recherche LinkedIn</div>
            <div className="flex flex-wrap gap-1.5">
              {p.search.map((k) => (
                <a key={k} href={liSearch(k)} target="_blank" rel="noreferrer" className="inline-flex items-center gap-1 rounded-md bg-[#0a66c2]/10 px-2 py-1 text-[12px] font-medium text-[#0a66c2] hover:bg-[#0a66c2]/20">
                  {k}
                  <ExternalLink size={11} />
                </a>
              ))}
            </div>
          </div>

          <div className="mt-3 rounded-xl border border-line bg-white p-3">
            <div className="mb-1 flex items-center justify-between gap-2">
              <div className="text-[11.5px] font-semibold text-ink-3">Angle du premier message</div>
              <CopyHook text={p.hook} />
            </div>
            <p className="text-[13.5px] italic leading-relaxed text-ink">« {p.hook} »</p>
          </div>

          {p.care && <p className="mt-3 rounded-lg bg-amber-50 px-3 py-2 text-[12.5px] leading-snug text-amber-900">⚠ {p.care}</p>}
        </div>
      </article>
    )
  }

  return (
    <>
      <Section title="Ce qu’on peut proposer à tous">
        <div className="grid gap-2.5 sm:grid-cols-2 lg:grid-cols-3 [&>*]:min-w-0">
          {P_LEVIERS.map((l) => (
            <div key={l.t} className="rounded-xl border border-line bg-surface p-3">
              <div className="text-[13.5px] font-semibold text-ink">{l.t}</div>
              <p className="mt-1 text-[12.5px] leading-snug text-ink-2">{l.d}</p>
            </div>
          ))}
        </div>
      </Section>

      <div className="mb-8 grid gap-4 lg:grid-cols-2 [&>*]:min-w-0">
        <div className="rounded-2xl border border-line bg-surface p-4">
          <h2 className="mb-2 text-[13px] font-semibold text-ink">Comment les approcher sur LinkedIn</h2>
          <ol className="space-y-1.5 text-[13px] leading-snug text-ink-2">
            {P_METHODE.map((m, i) => (
              <li key={m} className="flex gap-2.5"><span className="flex h-5 w-5 shrink-0 items-center justify-center rounded-full bg-[#0d082e] text-[11px] font-semibold text-white">{i + 1}</span>{m}</li>
            ))}
          </ol>
        </div>
        <div className="rounded-2xl border border-amber-200 bg-amber-50/60 p-4">
          <h2 className="mb-2 text-[13px] font-semibold text-amber-900">À vérifier avant tout partenariat</h2>
          <ul className="space-y-1.5 text-[13px] leading-snug text-amber-950">
            {P_GARDEFOUS.map((g) => (
              <li key={g} className="flex gap-2"><span className="mt-[7px] h-1 w-1 shrink-0 rounded-full bg-amber-700" />{g}</li>
            ))}
          </ul>
        </div>
      </div>

      <Section title={`Les profils à contacter · ${list.length} sur ${PRESCRIPTEURS.length}`}>
        <div className="mb-3 space-y-2">
          <label className="flex items-center gap-2 rounded-xl border border-line bg-white px-3 py-2">
            <Search size={15} className="text-ink-3" />
            <input data-psearch value={q} onChange={(e) => setQ(e.target.value)} placeholder="Rechercher (banque, TVA, podcast…)" className="min-w-0 flex-1 bg-transparent text-[14px] outline-none" />
          </label>
          <div className="flex gap-1.5 overflow-x-auto pb-1 scroll-thin">
            <button type="button" className={chip(fam === 'all')} onClick={() => setFam('all')}>Toutes les familles</button>
            {P_FAMS.map((f) => (
              <button key={f.id} type="button" data-pfam={f.id} className={chip(fam === f.id)} onClick={() => setFam(f.id)} title={f.desc}>{f.label}</button>
            ))}
          </div>
          <div className="flex gap-1.5 overflow-x-auto pb-1">
            {([0, 1, 2, 3] as const).map((n) => (
              <button key={n} type="button" data-pprio={n} className={chip(prio === n)} onClick={() => setPrio(n)}>{n === 0 ? 'Toutes priorités' : PRIO[n].label}</button>
            ))}
          </div>
          {fam !== 'all' && <p className="text-[12.5px] text-ink-3">{P_FAMS.find((f) => f.id === fam)?.desc}</p>}
        </div>
        <div className="space-y-3">{list.map(card)}</div>
        {list.length === 0 && <p className="py-6 text-center text-[13px] text-ink-3">Aucun profil ne correspond.</p>}
      </Section>
    </>
  )
}

export default function Prescripteurs() {
  return (
    <Page>
      <PageHeader
        eyebrow="Espace setter"
        title="Prescripteurs LinkedIn"
        description="Les professions et profils à contacter sur LinkedIn pour collaborer, avec pour chacun ce qu’ils y gagnent concrètement et ce que Fynovates y gagne : audience, leads, réseau, crédibilité. Liste de travail proposée à partir de l’ADN Fynovates (section Clients) : priorités et formats à valider par Tiziana."
      />
      <PrescripteursContent />
    </Page>
  )
}
