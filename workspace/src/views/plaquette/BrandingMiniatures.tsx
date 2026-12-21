import { VoteBar, VoteButton, VoteProvider } from '../../components/TextureVote'
import { BANNIERES_YT, FEEDS_IG_FN, FEEDS_TT_FN, FEEDS_IG_TZ, FEEDS_IG_TZB, MINIATURES_YT, BANNIERES_LI_TZ, BANNIERES_LI_FN } from '../../lib/seed/miniaturesYoutube'

type Item = { file: string; title: string }

/* Grille de propositions + vote top 3 partagé. */
function VoteGallery({ id, title, intro, items, board, voteTitle, cols, aspect = 'aspect-video', fit = 'object-cover' }: { id: string; title: string; intro: string; items: Item[]; board: 'yt' | 'ytb' | 'igtz' | 'igfn' | 'ttfn' | 'litz' | 'lifn' | 'igtzb'; voteTitle: string; cols: string; aspect?: string; fit?: string }) {
  const base = import.meta.env.BASE_URL
  return (
    <VoteProvider board={board} label={(v) => `Proposition ${v} · ${items[v - 1]?.title ?? ''}`}>
    <div id={id} className="space-y-6">
      <div>
        <h2 className="text-[18px] font-semibold">{title}</h2>
        <p className="mt-1 text-[13px] text-ink-2">{intro}</p>
      </div>
      <VoteBar title={voteTitle} />
      <div className={`grid gap-4 ${cols}`}>
        {items.map((m, i) => (
          <figure key={m.file} className="card overflow-hidden" data-thumb={`${board}-${i + 1}`}>
            <a href={`${base}${m.file}`} target="_blank" rel="noreferrer">
              <img src={`${base}${m.file}`} alt={m.title} loading="lazy" className={`${aspect} w-full ${fit}`} />
            </a>
            <figcaption className="flex items-baseline gap-2 p-2.5 text-[12.5px]">
              <span className="display text-[18px] leading-none text-ink-3">{i + 1}</span>
              <span className="leading-snug">{m.title}</span>
            </figcaption>
            <div className="px-2.5 pb-2.5"><VoteButton value={i + 1} /></div>
          </figure>
        ))}
      </div>
    </div>
    </VoteProvider>
  )
}

export default function BrandingMiniatures() {
  return (
    <VoteGallery id="branding-miniatures" title="Branding miniatures" intro="16 propositions de miniatures. Clique « Voter » sous tes 3 préférées, dans l’ordre de préférence." items={MINIATURES_YT} board="yt" voteTitle="Vote : tes 3 miniatures préférées" cols="sm:grid-cols-2 lg:grid-cols-4" />
  )
}

export function BrandingBannieres() {
  return (
    <VoteGallery id="branding-bannieres" title="Branding bannières" intro="4 propositions de bannières de chaîne. Clique « Voter » sous tes 3 préférées, dans l’ordre de préférence." items={BANNIERES_YT} board="ytb" voteTitle="Vote : tes 3 bannières préférées" cols="sm:grid-cols-2" />
  )
}

export function BrandingFeedTz() {
  return (
    <VoteGallery id="branding-feed" title="Branding feed" intro="12 propositions de feed. Clique « Voter » sous tes 3 préférées, dans l’ordre de préférence." items={FEEDS_IG_TZ} board="igtz" voteTitle="Vote : tes 3 feeds préférés" cols="sm:grid-cols-2 lg:grid-cols-3" aspect="aspect-[4/5]" />
  )
}

export function BrandingFeedTzBusiness() {
  return (
    <VoteGallery id="branding-feed" title="Branding feed" intro={`${FEEDS_IG_TZB.length} directions de feed. Clique « Voter » sous tes 3 préférées, dans l’ordre de préférence.`} items={FEEDS_IG_TZB} board="igtzb" voteTitle="Vote : tes 3 directions préférées" cols="sm:grid-cols-2 lg:grid-cols-3" aspect="aspect-[1368/2000]" />
  )
}

export function BrandingFeedFn() {
  return (
    <VoteGallery id="branding-feed" title="Branding feed" intro="8 propositions de feed. Clique « Voter » sous tes 3 préférées, dans l’ordre de préférence." items={FEEDS_IG_FN} board="igfn" voteTitle="Vote : tes 3 feeds préférés" cols="sm:grid-cols-2 lg:grid-cols-4" aspect="aspect-[2/3]" fit="object-contain bg-white" />
  )
}

export function BrandingFeedTt() {
  return (
    <VoteGallery id="branding-feed" title="Branding feed" intro="9 propositions de feed. Clique « Voter » sous tes 3 préférées, dans l’ordre de préférence." items={FEEDS_TT_FN} board="ttfn" voteTitle="Vote : tes 3 feeds préférés" cols="sm:grid-cols-2 lg:grid-cols-3" aspect="aspect-[4/5]" fit="object-contain bg-[#f1f1f3]" />
  )
}

export function BrandingBanniereLiTz() {
  return (
    <VoteGallery id="branding-banniere" title="Branding bannière" intro={`${BANNIERES_LI_TZ.length} propositions de bannière. Clique « Voter » sous tes 3 préférées, dans l’ordre de préférence.`} items={BANNIERES_LI_TZ} board="litz" voteTitle="Vote : tes 3 bannières préférées" cols="lg:grid-cols-2" aspect="aspect-[4/1]" />
  )
}

export function BrandingBanniereLiFn() {
  return (
    <VoteGallery id="branding-banniere" title="Branding bannière" intro={`${BANNIERES_LI_FN.length} propositions de bannière. Clique « Voter » sous tes 3 préférées, dans l’ordre de préférence.`} items={BANNIERES_LI_FN} board="lifn" voteTitle="Vote : tes 3 bannières préférées" cols="lg:grid-cols-2" aspect="aspect-[4/1]" />
  )
}
