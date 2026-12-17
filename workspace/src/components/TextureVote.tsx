import { Check, RefreshCw, Trophy } from 'lucide-react'
import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from 'react'

/* Vote partagé au clic : chacun clique jusqu’à 3 propositions par tableau, dans l’ordre de préférence
   (1er clic = choix 1 → 3 points, 2e = choix 2 → 2 points, 3e = choix 3 → 1 point). Recliquer une proposition la retire.
   Stockage : table public.brand_texture_votes (Supabase), colonnes choice1, choice2, choice3 ; une ligne par prénom et par tableau. */

const URL = 'https://rscnqkmeczicigxvgtxf.supabase.co/rest/v1/brand_texture_votes'
const KEY = 'sb_publishable_ZRFyPyUJEUMWpaxnESChaA_j3EZGLV2'
const H = { apikey: KEY, 'Content-Type': 'application/json' }
const NAME_KEY = 'fyn-texture-voter'

export type Board = 'fn' | 'tz' | 'yt' | 'ytb' | 'igtz' | 'igfn' | 'ttfn' | 'litz' | 'lifn' | 'igtzb'
interface Vote { voter: string; voter_key: string; choice1: number; choice2: number | null; choice3: number | null; updated_at: string }
const picksOf = (v: Vote) => [v.choice1, v.choice2, v.choice3].filter((x): x is number => !!x)
export const POINTS = [3, 2, 1]

interface Ctx {
  name: string
  setName: (s: string) => void
  votes: Vote[]
  score: Map<number, { pts: number; n: number; first: number }>
  mine: number[]
  busy: boolean
  err: string
  ok: string
  vote: (v: number) => void
  load: () => void
  label: (v: number) => string
}
const VoteCtx = createContext<Ctx | null>(null)

export function VoteProvider({ board, label, children }: { board: Board; label: (v: number) => string; children: ReactNode }) {
  const [votes, setVotes] = useState<Vote[]>([])
  const [err, setErr] = useState('')
  const [ok, setOk] = useState('')
  const [busy, setBusy] = useState(false)
  const [name, setNameState] = useState(() => {
    try {
      return localStorage.getItem(NAME_KEY) || ''
    } catch {
      return ''
    }
  })
  const setName = (s: string) => {
    setNameState(s)
    setErr('')
    try {
      localStorage.setItem(NAME_KEY, s.trim())
    } catch {
      /* storage unavailable */
    }
  }

  const load = useCallback(async () => {
    try {
      const r = await fetch(`${URL}?board=eq.${board}&select=voter,voter_key,choice1,choice2,choice3,updated_at&order=updated_at.desc`, { headers: H })
      if (!r.ok) throw new Error(String(r.status))
      setVotes(await r.json())
      setErr('')
    } catch {
      setErr('Impossible de charger les votes pour le moment.')
    }
  }, [board])
  useEffect(() => {
    load()
  }, [load])

  const key = name.trim().slice(0, 40).toLowerCase()
  const row = votes.find((v) => v.voter_key === key)
  const mine = row ? picksOf(row) : []
  const score = useMemo(() => {
    const m = new Map<number, { pts: number; n: number; first: number }>()
    for (const v of votes)
      picksOf(v).forEach((p, i) => {
        const e = m.get(p) || { pts: 0, n: 0, first: 0 }
        e.pts += POINTS[i]
        e.n += 1
        if (i === 0) e.first += 1
        m.set(p, e)
      })
    return m
  }, [votes])

  const vote = async (v: number) => {
    if (!name.trim()) {
      setErr('Indique ton prénom en haut pour que ton vote soit enregistré.')
      document.getElementById('vote-name')?.focus()
      return
    }
    setBusy(true)
    setErr('')
    try {
      let next: number[]
      if (mine.includes(v)) {
        if (mine.length === 1) {
          setErr('Garde au moins un choix : clique d’abord une autre proposition, puis retire celle-ci.')
          return
        }
        next = mine.filter((x) => x !== v)
      } else {
        if (mine.length >= 3) {
          setErr('Tu as déjà tes 3 choix. Reclique sur l’un d’eux pour le retirer, puis choisis la nouvelle.')
          return
        }
        next = [...mine, v]
      }
      const body = { board, voter: name.trim().slice(0, 40), voter_key: key, choice1: next[0], choice2: next[1] ?? null, choice3: next[2] ?? null, updated_at: new Date().toISOString() }
      const r = await fetch(`${URL}?on_conflict=board,voter_key`, { method: 'POST', headers: { ...H, Prefer: 'resolution=merge-duplicates,return=minimal' }, body: JSON.stringify(body) })
      if (!r.ok) throw new Error(String(r.status))
      setOk(mine.includes(v) ? `Retiré : ${label(v)}.` : `Choix ${next.length} enregistré : ${label(v)}.`)
      setTimeout(() => setOk(''), 2500)
      await load()
    } catch {
      setErr('Le vote n’a pas pu être enregistré. Réessaie dans un instant.')
    } finally {
      setBusy(false)
    }
  }

  return <VoteCtx.Provider value={{ name, setName, votes, score, mine, busy, err, ok, vote, load, label }}>{children}</VoteCtx.Provider>
}

function useVote() {
  const c = useContext(VoteCtx)
  if (!c) throw new Error('VoteProvider manquant')
  return c
}

/* Bandeau collant : prénom + consigne + top du classement */
export function VoteBar({ title, sticky = true }: { title: string; sticky?: boolean }) {
  const { name, setName, votes, score, mine, err, ok, load, label } = useVote()
  const top = [...score.entries()].sort((a, b) => b[1].pts - a[1].pts || b[1].first - a[1].first || a[0] - b[0])
  const medal = ['#C9A45C', '#A8A9AD', '#B07A4E']
  return (
    <section className={`${sticky ? 'sticky top-0 z-20' : ''} mb-6 rounded-2xl border border-line bg-surface/95 p-3 shadow-[var(--shadow)] backdrop-blur`}>
      <div className="flex flex-wrap items-center gap-x-4 gap-y-2">
        <h2 className="flex items-center gap-2 text-[14px] font-semibold"><Trophy size={15} /> {title}</h2>
        <input id="vote-name" value={name} onChange={(e) => setName(e.target.value)} placeholder="Ton prénom (obligatoire)" maxLength={40} className={`w-[200px] rounded-lg border bg-surface-2 px-3 py-1.5 text-[13px] outline-none ${name.trim() ? 'border-line' : 'border-[var(--v-expert)]'}`} />
        <span className="text-[12px] text-ink-3">
          {mine.length ? (
            <>Tes choix : {mine.map((m, i) => <span key={m} className="mr-2"><b style={{ color: medal[i] }}>{i + 1}.</b> <b className="text-ink">{label(m)}</b></span>)}{mine.length < 3 && <span>· encore {3 - mine.length} choix possible{mine.length === 1 ? 's' : ''}</span>}</>
          ) : (
            'Clique « Voter » sous tes 3 préférées, dans l’ordre : 1er clic = choix 1 (3 pts), 2e = choix 2 (2 pts), 3e = choix 3 (1 pt). Reclique pour retirer.'
          )}
        </span>
        <button type="button" onClick={load} className="ml-auto flex items-center gap-1 text-[12px] text-ink-3 hover:text-ink"><RefreshCw size={12} /> Actualiser</button>
      </div>
      {(err || ok) && <p className={`mt-1.5 text-[12px] ${err ? 'text-[var(--v-expert)]' : 'text-[var(--v-ok)]'}`}>{err || ok}</p>}
      <details className="mt-2 text-[12px]">
        <summary className="cursor-pointer text-ink-3">
          Classement · {votes.length} votant{votes.length > 1 ? 's' : ''}
          {top.length > 0 && <> · en tête : <b className="text-ink">{label(top[0][0])}</b> ({top[0][1].pts} pts)</>}
        </summary>
        {top.length === 0 ? (
          <p className="mt-1 text-ink-3">Aucun vote pour l’instant.</p>
        ) : (
          <ol className="mt-2 max-h-[240px] space-y-1 overflow-y-auto pr-1">
            {top.map(([p, e], i) => (
              <li key={p} className="flex items-center gap-3 rounded-lg border border-line px-3 py-1">
                <span className="w-5 text-center font-semibold" style={{ color: medal[i] || 'var(--ink-3)' }}>{i + 1}</span>
                <span className="flex-1">{label(p)}</span>
                <span className="text-ink-3">{votes.filter((v) => picksOf(v).includes(p)).map((v) => `${v.voter} (${picksOf(v).indexOf(p) + 1})`).join(', ')}</span>
                <span className="w-14 text-right font-semibold">{e.pts} pts</span>
              </li>
            ))}
          </ol>
        )}
      </details>
    </section>
  )
}

/* Bouton de vote sous une proposition */
export function VoteButton({ value, className = '', text = 'Voter' }: { value: number; className?: string; text?: string }) {
  const { score, mine, busy, vote } = useVote()
  const pts = score.get(value)?.pts || 0
  const rank = mine.indexOf(value)
  const on = rank >= 0
  return (
    <button
      type="button"
      disabled={busy}
      onClick={(e) => {
        e.preventDefault()
        e.stopPropagation()
        vote(value)
      }}
      aria-pressed={on}
      className={`flex w-full items-center justify-center gap-1.5 rounded-lg border px-3 py-1.5 text-[12.5px] font-semibold transition-colors disabled:opacity-60 ${on ? 'border-ink bg-ink text-surface' : 'border-line bg-surface hover:border-ink'} ${className}`}
    >
      {on && <Check size={13} />}
      {on ? `Mon choix ${rank + 1}` : text}
      <span className={`ml-1 font-normal ${on ? 'text-surface/70' : 'text-ink-3'}`}>· {pts} pt{pts > 1 ? 's' : ''}</span>
    </button>
  )
}

export function useIsVoted(value: number) {
  return useVote().mine.includes(value)
}
