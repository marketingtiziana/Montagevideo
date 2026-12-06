import { RefreshCw, Trophy } from 'lucide-react'
import { useCallback, useEffect, useMemo, useState } from 'react'

/* Vote partagé sur les propositions de textures : chacun donne son 1er, 2e et 3e choix (3, 2 et 1 points).
   Stockage : table public.brand_texture_votes (Supabase, projet marketing), lisible et modifiable avec la clé publique.
   Un vote par prénom et par tableau : revoter avec le même prénom remplace son vote. */

const URL = 'https://rscnqkmeczicigxvgtxf.supabase.co/rest/v1/brand_texture_votes'
const KEY = 'sb_publishable_ZRFyPyUJEUMWpaxnESChaA_j3EZGLV2'
const H = { apikey: KEY, 'Content-Type': 'application/json' }
const NAME_KEY = 'fyn-texture-voter'

interface Vote { voter: string; choice1: number; choice2: number | null; choice3: number | null; updated_at: string }

/* combo : un choix = un code couleur (1…n) + une texture (0 = sans texture), encodé couleur*100 + texture */
export default function TextureVote({ board, labels, title, combo }: { board: 'fn' | 'tz' | 'yt' | 'ytb' | 'igtz' | 'igfn' | 'ttfn' | 'litz' | 'lifn'; labels: string[]; title: string; combo?: { colors: string[] } }) {
  const lab = (v: number) => (combo ? `Couleur ${Math.floor(v / 100)} · ${combo.colors[Math.floor(v / 100) - 1] ?? ''} — ${v % 100 ? `texture ${v % 100} · ${labels[(v % 100) - 1]}` : 'sans texture'}` : `Proposition ${v} · ${labels[v - 1]}`)
  const [votes, setVotes] = useState<Vote[]>([])
  const [err, setErr] = useState('')
  const [busy, setBusy] = useState(false)
  const [ok, setOk] = useState('')
  const [name, setName] = useState(() => {
    try {
      return localStorage.getItem(NAME_KEY) || ''
    } catch {
      return ''
    }
  })
  const [c, setC] = useState<[string, string, string]>(['', '', ''])
  const [cc, setCc] = useState<[string, string, string]>(['', '', ''])
  const [ct, setCt] = useState<[string, string, string]>(['0', '0', '0'])
  /* en mode combo, la valeur d’un choix se déduit de la couleur et de la texture */
  useEffect(() => {
    if (!combo) return
    setC(cc.map((col, i) => (col ? String(Number(col) * 100 + Number(ct[i] || 0)) : '')) as [string, string, string])
  }, [cc, ct, combo])

  const load = useCallback(async () => {
    try {
      const r = await fetch(`${URL}?board=eq.${board}&select=voter,choice1,choice2,choice3,updated_at&order=updated_at.desc`, { headers: H })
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

  /* pré-remplit avec le vote existant du prénom saisi */
  useEffect(() => {
    const v = votes.find((x) => x.voter.trim().toLowerCase() === name.trim().toLowerCase())
    if (!v) return
    const arr = [v.choice1, v.choice2, v.choice3]
    if (combo) {
      setCc(arr.map((x) => (x ? String(Math.floor(x / 100)) : '')) as [string, string, string])
      setCt(arr.map((x) => (x ? String(x % 100) : '0')) as [string, string, string])
    } else setC(arr.map((x) => (x ? String(x) : '')) as [string, string, string])
  }, [name, votes, combo])

  const ranking = useMemo(() => {
    const m = new Map<number, { pts: number; first: number; n: number }>()
    const add = (p: number | null, pts: number) => {
      if (!p) return
      const e = m.get(p) || { pts: 0, first: 0, n: 0 }
      e.pts += pts
      e.n += 1
      if (pts === 3) e.first += 1
      m.set(p, e)
    }
    for (const v of votes) {
      add(v.choice1, 3)
      add(v.choice2, 2)
      add(v.choice3, 1)
    }
    return [...m.entries()].sort((a, b) => b[1].pts - a[1].pts || b[1].first - a[1].first || a[0] - b[0])
  }, [votes])

  const submit = async () => {
    const [a, b, d] = c.map((x) => (x ? Number(x) : null))
    if (!name.trim()) return setErr('Indique ton prénom.')
    if (!a) return setErr('Choisis au moins ton 1er choix.')
    const picks = [a, b, d].filter(Boolean)
    if (new Set(picks).size !== picks.length) return setErr(combo ? 'Choisis trois combinaisons différentes.' : 'Choisis trois propositions différentes.')
    if (!b && d) return setErr('Indique ton 2e choix avant le 3e.')
    setBusy(true)
    setErr('')
    try {
      const body = { board, voter: name.trim().slice(0, 40), voter_key: name.trim().slice(0, 40).toLowerCase(), choice1: a, choice2: b, choice3: d, updated_at: new Date().toISOString() }
      const r = await fetch(`${URL}?on_conflict=board,voter_key`, { method: 'POST', headers: { ...H, Prefer: 'resolution=merge-duplicates,return=minimal' }, body: JSON.stringify(body) })
      if (!r.ok) throw new Error(String(r.status))
      try {
        localStorage.setItem(NAME_KEY, name.trim())
      } catch {
        /* storage unavailable */
      }
      setOk('Vote enregistré.')
      setTimeout(() => setOk(''), 2000)
      await load()
    } catch {
      setErr('Le vote n’a pas pu être enregistré. Réessaie dans un instant.')
    } finally {
      setBusy(false)
    }
  }

  const opt = (sel: string) => (
    <>
      <option value="">—</option>
      {labels.map((l, i) => (
        <option key={i} value={i + 1} disabled={c.includes(String(i + 1)) && sel !== String(i + 1)}>
          Proposition {i + 1} · {l}
        </option>
      ))}
    </>
  )
  const medal = ['#C9A45C', '#A8A9AD', '#B07A4E']

  return (
    <section className="mb-8 rounded-2xl border border-line bg-surface p-4">
      <div className="mb-3 flex flex-wrap items-baseline justify-between gap-2">
        <h2 className="flex items-center gap-2 text-[15px] font-semibold"><Trophy size={16} /> {title}</h2>
        <span className="text-[11.5px] text-ink-3">1er choix = 3 points · 2e = 2 points · 3e = 1 point · un vote par prénom, modifiable</span>
      </div>
      <div className="grid gap-5 lg:grid-cols-[minmax(0,420px)_1fr]">
        <div className="space-y-2">
          <input value={name} onChange={(e) => setName(e.target.value)} placeholder="Ton prénom" maxLength={40} className="w-full rounded-lg border border-line bg-surface-2 px-3 py-2 text-[13px] outline-none" />
          {(['1er choix', '2e choix', '3e choix'] as const).map((lb, i) => (
            <label key={lb} className="flex items-center gap-2 text-[12.5px]">
              <span className="w-[72px] shrink-0 font-semibold" style={{ color: medal[i] }}>{lb}</span>
              {combo ? (
                <span className="grid w-full grid-cols-2 gap-1.5">
                  <select value={cc[i]} onChange={(e) => setCc((p) => { const n = [...p] as [string, string, string]; n[i] = e.target.value; return n })} className="w-full rounded-lg border border-line bg-surface-2 px-2 py-2 text-[12px]">
                    <option value="">Code couleur…</option>
                    {combo.colors.map((l, k) => <option key={k} value={k + 1}>Couleur {k + 1} · {l}</option>)}
                  </select>
                  <select value={ct[i]} onChange={(e) => setCt((p) => { const n = [...p] as [string, string, string]; n[i] = e.target.value; return n })} className="w-full rounded-lg border border-line bg-surface-2 px-2 py-2 text-[12px]">
                    <option value="0">Sans texture</option>
                    {labels.map((l, k) => <option key={k} value={k + 1}>Texture {k + 1} · {l}</option>)}
                  </select>
                </span>
              ) : (
                <select value={c[i]} onChange={(e) => setC((p) => { const n = [...p] as [string, string, string]; n[i] = e.target.value; return n })} className="w-full rounded-lg border border-line bg-surface-2 px-2 py-2 text-[12.5px]">
                  {opt(c[i])}
                </select>
              )}
            </label>
          ))}
          <button type="button" disabled={busy} onClick={submit} className="w-full rounded-lg bg-ink px-3 py-2 text-[13px] font-semibold text-surface disabled:opacity-50">
            {busy ? 'Enregistrement…' : 'Voter'}
          </button>
          {err && <p className="text-[12px] text-[var(--v-expert)]">{err}</p>}
          {ok && <p className="text-[12px] text-[var(--v-ok)]">{ok}</p>}
        </div>
        <div>
          <div className="mb-2 flex items-center justify-between">
            <div className="text-[13px] font-semibold">Classement · {votes.length} votant{votes.length > 1 ? 's' : ''}</div>
            <button type="button" onClick={load} className="flex items-center gap-1 text-[12px] text-ink-3 hover:text-ink"><RefreshCw size={12} /> Actualiser</button>
          </div>
          {ranking.length === 0 ? (
            <p className="text-[12.5px] text-ink-3">Aucun vote pour l’instant.</p>
          ) : (
            <ol className="max-h-[320px] space-y-1 overflow-y-auto pr-1">
              {ranking.map(([p, e], i) => (
                <li key={p} className="flex items-center gap-3 rounded-lg border border-line px-3 py-1.5 text-[12.5px]">
                  <span className="w-6 text-center font-semibold" style={{ color: medal[i] || 'var(--ink-3)' }}>{i + 1}</span>
                  <span className="flex-1"><b>{lab(p).split(' · ')[0]}</b> · {lab(p).split(' · ').slice(1).join(' · ')}</span>
                  <span className="text-ink-3">{e.first} × 1er</span>
                  <span className="w-14 text-right font-semibold">{e.pts} pts</span>
                </li>
              ))}
            </ol>
          )}
          {votes.length > 0 && (
            <details className="mt-2 text-[12px] text-ink-3">
              <summary className="cursor-pointer">Voir le détail des votes</summary>
              <ul className="mt-1 space-y-0.5">
                {votes.map((v) => (
                  <li key={v.voter}>
                    <b className="text-ink">{v.voter}</b> : {[v.choice1, v.choice2, v.choice3].filter(Boolean).map((x) => (combo ? lab(x as number) : `n° ${x}`)).join(' | ')}
                  </li>
                ))}
              </ul>
            </details>
          )}
        </div>
      </div>
    </section>
  )
}
