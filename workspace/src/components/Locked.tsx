import { Lock } from 'lucide-react'
import type { ReactNode } from 'react'
import { Page } from './AppShell'

/* Partie Plateformes : indisponible tant que la décision de branding n'est pas prise.
   Passer PLATFORMS_LOCKED à false pour réafficher les pages (le contenu est conservé). */
export const PLATFORMS_LOCKED = true
export const LOCK_REASON = 'En attente de décision de branding'

export function Locked({ title, children, always }: { title: string; children?: ReactNode; always?: boolean }) {
  if (!always && !PLATFORMS_LOCKED) return <>{children}</>
  return (
    <Page>
      <div className="mx-auto mt-16 max-w-[520px] rounded-2xl border border-dashed border-line-strong bg-surface p-8 text-center">
        <Lock size={22} className="mx-auto text-ink-3" />
        <div className="eyebrow mt-4">{always ? 'Indisponible' : 'Plateformes · indisponible'}</div>
        <h1 className="display mt-2 text-[28px] leading-tight text-ink">{title}</h1>
        <p className="mt-3 text-[14px] leading-relaxed text-ink-2">{always ? 'Cette page est mise de côté pour le moment.' : `${LOCK_REASON}. Cette page sera de nouveau disponible une fois le branding validé.`}</p>
      </div>
    </Page>
  )
}
