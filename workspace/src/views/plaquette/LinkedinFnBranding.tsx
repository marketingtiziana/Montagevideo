import { Page } from '../../components/AppShell'
import { PageHeader } from '../../components/ui'
import { BrandingBanniereLiFn } from './BrandingMiniatures'

/* Page LinkedIn Fynovates : uniquement les propositions de bannière et leur vote. */
export default function LinkedinFnBranding() {
  return (
    <Page wide>
      <PageHeader eyebrow="Plateformes · LinkedIn" title="LinkedIn Fynovates" />
      <BrandingBanniereLiFn />
    </Page>
  )
}
