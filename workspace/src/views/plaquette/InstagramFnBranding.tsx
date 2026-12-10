import { Page } from '../../components/AppShell'
import { PageHeader } from '../../components/ui'
import { BrandingFeedFn } from './BrandingMiniatures'

/* Page Instagram Fynovates : uniquement les propositions de feed et leur vote. */
export default function InstagramFnBranding() {
  return (
    <Page wide>
      <PageHeader eyebrow="Plateformes · Instagram" title="Instagram Fynovates" />
      <BrandingFeedFn />
    </Page>
  )
}
