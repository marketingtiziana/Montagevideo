import { Page } from '../../components/AppShell'
import { PageHeader } from '../../components/ui'
import { BrandingFeedTt } from './BrandingMiniatures'

/* Page TikTok Fynovates : uniquement les propositions de feed et leur vote. */
export default function TiktokFnBranding() {
  return (
    <Page wide>
      <PageHeader eyebrow="Plateformes · TikTok" title="TikTok Fynovates" />
      <BrandingFeedTt />
    </Page>
  )
}
