import { Page } from '../../components/AppShell'
import { PageHeader } from '../../components/ui'
import { BrandingFeedTzBusiness } from './BrandingMiniatures'

/* 2e compte Instagram de Tiziana, orienté entrepreneuse / femme d'affaires : propositions de feed et vote. */
export default function InstagramTzBusinessBranding() {
  return (
    <Page wide>
      <PageHeader eyebrow="Plateformes · Instagram" title="Instagram Tiziana · Femme d’affaires" description="Second compte de Tiziana, centré sur l’entrepreneuse et la dirigeante." />
      <BrandingFeedTzBusiness />
    </Page>
  )
}
