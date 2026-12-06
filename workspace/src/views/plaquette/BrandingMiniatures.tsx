import TextureVote from '../../components/TextureVote'
import { MINIATURES_YT } from '../../lib/seed/miniaturesYoutube'

/* Branding miniatures : les 16 miniatures proposées + vote top 3 partagé. */
export default function BrandingMiniatures() {
  const base = import.meta.env.BASE_URL
  return (
    <div id="branding-miniatures" className="space-y-6">
      <div>
        <h2 className="text-[18px] font-semibold">Branding miniatures</h2>
        <p className="mt-1 text-[13px] text-ink-2">16 propositions de miniatures. Chacun vote pour ses 3 préférées en bas de page.</p>
      </div>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {MINIATURES_YT.map((m, i) => (
          <figure key={m.file} className="card overflow-hidden" data-thumb={i + 1}>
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
      <TextureVote board="yt" labels={MINIATURES_YT.map((m) => m.title)} title="Vote : tes 3 miniatures préférées" />
    </div>
  )
}
