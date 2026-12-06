import TextureVote from '../../components/TextureVote'
import { BANNIERES_YT, MINIATURES_YT } from '../../lib/seed/miniaturesYoutube'

type Item = { file: string; title: string }

/* Grille de propositions + vote top 3 partagé. */
function VoteGallery({ id, title, intro, items, board, voteTitle, cols }: { id: string; title: string; intro: string; items: Item[]; board: 'yt' | 'ytb'; voteTitle: string; cols: string }) {
  const base = import.meta.env.BASE_URL
  return (
    <div id={id} className="space-y-6">
      <div>
        <h2 className="text-[18px] font-semibold">{title}</h2>
        <p className="mt-1 text-[13px] text-ink-2">{intro}</p>
      </div>
      <div className={`grid gap-4 ${cols}`}>
        {items.map((m, i) => (
          <figure key={m.file} className="card overflow-hidden" data-thumb={`${board}-${i + 1}`}>
            <a href={`${base}${m.file}`} target="_blank" rel="noreferrer">
              <img src={`${base}${m.file}`} alt={m.title} loading="lazy" className="aspect-video w-full object-cover" />
            </a>
            <figcaption className="flex items-baseline gap-2 p-2.5 text-[12.5px]">
              <span className="display text-[18px] leading-none text-ink-3">{i + 1}</span>
              <span className="leading-snug">{m.title}</span>
            </figcaption>
          </figure>
        ))}
      </div>
      <TextureVote board={board} labels={items.map((m) => m.title)} title={voteTitle} />
    </div>
  )
}

export default function BrandingMiniatures() {
  return (
    <VoteGallery id="branding-miniatures" title="Branding miniatures" intro="16 propositions de miniatures. Chacun vote pour ses 3 préférées en bas de page." items={MINIATURES_YT} board="yt" voteTitle="Vote : tes 3 miniatures préférées" cols="sm:grid-cols-2 lg:grid-cols-4" />
  )
}

export function BrandingBannieres() {
  return (
    <VoteGallery id="branding-bannieres" title="Branding bannières" intro="4 propositions de bannières de chaîne. Chacun vote pour ses 3 préférées en bas de page." items={BANNIERES_YT} board="ytb" voteTitle="Vote : tes 3 bannières préférées" cols="sm:grid-cols-2" />
  )
}
