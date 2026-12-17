import { Page } from '../../components/AppShell'
import { PageHeader } from '../../components/ui'
import { BrandingBanniereLiTz } from './BrandingMiniatures'

/* Page LinkedIn Tiziana : uniquement les propositions de bannière et leur vote. */
export default function LinkedinTzBranding() {
  return (
    <Page wide>
      <PageHeader eyebrow="Plateformes · LinkedIn" title="LinkedIn Tiziana" />
      <BrandingBanniereLiTz />
    </Page>
  )
}
