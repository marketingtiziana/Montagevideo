import { Component, lazy, Suspense, type ReactNode } from 'react'
import { HashRouter, Navigate, Route, Routes, useParams } from 'react-router-dom'
import { NAV } from './lib/nav'
import { AppShell, Page } from './components/AppShell'
import { Locked } from './components/Locked'
import { Button, EmptyState, Loading, ToastProvider } from './components/ui'
import Channel from './views/Channel'
import Insights from './views/Insights'
import Journeys from './views/Journeys'
import LongForms from './views/LongForms'
import PalettesD from './views/PalettesD'
import FynTextures from './views/FynTextures'
import VideoQuestions from './views/VideoQuestions'
import BrandBook from './views/BrandBook'
import RhythmView from './views/Rhythm'
import InspirationVideos from './views/InspirationVideos'
import FormatsTournage from './views/FormatsTournage'
import { Home } from './views/MobileHome'

const LinkedinFn = lazy(() => import('./views/plaquette/LinkedinFn'))
const YoutubeBranding = lazy(() => import('./views/plaquette/YoutubeBranding'))
const InstagramTzBranding = lazy(() => import('./views/plaquette/InstagramTzBranding'))
const InstagramTzBusinessBranding = lazy(() => import('./views/plaquette/InstagramTzBusinessBranding'))
const InstagramFnBranding = lazy(() => import('./views/plaquette/InstagramFnBranding'))
const TiktokFnBranding = lazy(() => import('./views/plaquette/TiktokFnBranding'))
const LinkedinTzBranding = lazy(() => import('./views/plaquette/LinkedinTzBranding'))
const Setter = lazy(() => import('./views/Setter'))
const Funnels = lazy(() => import('./views/Funnels'))
const Prescripteurs = lazy(() => import('./views/Prescripteurs'))
const PostsPlanifies = lazy(() => import('./views/PostsPlanifies'))
const ShootTodo = lazy(() => import('./views/ShootTodo'))
const DossiersTournage = lazy(() => import('./views/DossiersTournage'))
const LinkedinFnBranding = lazy(() => import('./views/plaquette/LinkedinFnBranding'))
const PlaquetteAssets = lazy(() => import('./views/plaquette/Assets'))

class ErrorBoundary extends Component<{ children: ReactNode }, { error: Error | null }> {
  state = { error: null as Error | null }
  static getDerivedStateFromError(error: Error) {
    return { error }
  }
  render() {
    if (this.state.error)
      return (
        <Page>
          <EmptyState
            title="Cette page a rencontré une erreur"
            description={this.state.error.message}
            action={<Button onClick={() => this.setState({ error: null })}>Réessayer</Button>}
          />
        </Page>
      )
    return this.props.children
  }
}

function LockedChannel() {
  const { id = '' } = useParams()
  const label = NAV.flatMap((g) => g.items).find((i) => i.path === `/channel/${id}`)?.label ?? 'Plateforme'
  return (
    <Locked title={label}>
      <Channel />
    </Locked>
  )
}

export default function App() {
  return (
    <ToastProvider>
      <HashRouter>
        <Routes>
          <Route path="/plaquettes/assets" element={<Locked title="Assets des plaquettes"><Suspense fallback={null}><PlaquetteAssets /></Suspense></Locked>} />
          <Route
            path="*"
            element={
        <AppShell>
          <ErrorBoundary>
            <Suspense fallback={<Loading />}>
              <Routes>
                <Route path="/" element={<Home />} />
                <Route path="/setter" element={<Setter />} />
                <Route path="/funnels" element={<Funnels />} />
                <Route path="/prescripteurs" element={<Prescripteurs />} />
                <Route path="/a-tourner" element={<ShootTodo />} />
                <Route path="/dossiers-tournage" element={<DossiersTournage />} />
                <Route path="/brand-book/:id" element={<BrandBook />} />
                <Route path="/insights" element={<Insights />} />
                <Route path="/journeys" element={<Journeys />} />
                <Route path="/rhythm" element={<Locked always title="Rythme de publication"><RhythmView /></Locked>} />
                <Route path="/posts-planifies" element={<Suspense fallback={null}><PostsPlanifies /></Suspense>} />
                <Route path="/channel/yt-fn" element={<YoutubeBranding />} />
                <Route path="/channel/ig-tz" element={<InstagramTzBranding />} />
                <Route path="/channel/ig-tzb" element={<InstagramTzBusinessBranding />} />
                <Route path="/channel/ig-fn" element={<InstagramFnBranding />} />
                <Route path="/channel/tt-fn" element={<TiktokFnBranding />} />
                <Route path="/channel/li-tz" element={<LinkedinTzBranding />} />
                <Route path="/channel/li-fn" element={<LinkedinFnBranding />} />
                <Route path="/channel/:id" element={<LockedChannel />} />
                <Route path="/da/tz-palettes" element={<PalettesD />} />
                <Route path="/da/fn-textures" element={<FynTextures />} />
                <Route path="/longform" element={<LongForms />} />
                <Route path="/questions-videos" element={<VideoQuestions />} />
                <Route path="/videos-inspiration" element={<InspirationVideos />} />
                <Route path="/a-reagir/extraits" element={<InspirationVideos key="extrait" kind="extrait" />} />
                <Route path="/a-reagir/commentaires" element={<InspirationVideos key="commentaire" kind="commentaire" />} />
                <Route path="/formats-tournage" element={<FormatsTournage />} />
                <Route path="/plaquettes/linkedin-fynovates" element={<Locked title="Identité LinkedIn Fynovates"><LinkedinFn /></Locked>} />
                <Route path="/plaquettes/youtube-fynovates" element={<Navigate to="/channel/yt-fn" replace />} />
                <Route path="*" element={<Page><EmptyState title="Page introuvable" /></Page>} />
              </Routes>
            </Suspense>
          </ErrorBoundary>
        </AppShell>
            }
          />
        </Routes>
      </HashRouter>
    </ToastProvider>
  )
}
