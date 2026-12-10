import { Page } from '../../components/AppShell'
import { PageHeader } from '../../components/ui'
import { BrandingFeedTz } from './BrandingMiniatures'

/* Page Instagram Tiziana : uniquement les propositions de feed et leur vote. */
export default function InstagramTzBranding() {
  return (
    <Page wide>
      <PageHeader eyebrow="Plateformes · Instagram" title="Instagram Tiziana" />
      <BrandingFeedTz />
    </Page>
  )
}
