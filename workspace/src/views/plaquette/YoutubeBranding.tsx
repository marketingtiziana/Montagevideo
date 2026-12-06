import { useState } from 'react'
import { Page } from '../../components/AppShell'
import { PageHeader, Tabs } from '../../components/ui'
import BrandingMiniatures, { BrandingBannieres } from './BrandingMiniatures'

/* Page YouTube Fynovates : uniquement les propositions de branding et leurs votes. */
export default function YoutubeBranding() {
  const [tab, setTab] = useState<'branding' | 'banners'>('branding')
  return (
    <Page wide>
      <PageHeader eyebrow="Plateformes · YouTube" title="YouTube Fynovates" />
      <Tabs
        className="mb-5"
        value={tab}
        onChange={setTab}
        items={[
          { value: 'branding', label: 'Branding miniatures' },
          { value: 'banners', label: 'Branding bannières' },
        ]}
      />
      {tab === 'branding' && <BrandingMiniatures />}
      {tab === 'banners' && <BrandingBannieres />}
    </Page>
  )
}
