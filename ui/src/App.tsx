import { useState, type FormEvent } from 'react'

type Operation = 'add' | 'subtract' | 'multiply'

interface CalcResult {
  operation: string
  a: number
  b: number
  result: number
}

const OPERATIONS: { value: Operation; label: string; symbol: string }[] = [
  { value: 'add', label: 'Add', symbol: '+' },
  { value: 'subtract', label: 'Subtract', symbol: '−' },
  { value: 'multiply', label: 'Multiply', symbol: '×' },
]

// nginx (and the Vite dev server) forward /api/* to the calculator API container.
const API_BASE = '/api'

export default function App() {
  const [a, setA] = useState('')
  const [b, setB] = useState('')
  const [operation, setOperation] = useState<Operation>('add')
  const [result, setResult] = useState<CalcResult | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)

  const symbol = OPERATIONS.find((o) => o.value === operation)!.symbol

  async function handleSubmit(e: FormEvent) {
    e.preventDefault()
    setError(null)
    setResult(null)
    setLoading(true)
    try {
      const res = await fetch(`${API_BASE}/${operation}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ a: Number(a), b: Number(b) }),
      })
      if (!res.ok) throw new Error(`API returned ${res.status}`)
      setResult((await res.json()) as CalcResult)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Request failed')
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="card">
      <h1>Calculator</h1>
      <form onSubmit={handleSubmit}>
        <div className="row">
          <input
            type="number"
            step="any"
            aria-label="First number"
            placeholder="First number"
            value={a}
            onChange={(e) => setA(e.target.value)}
            required
          />
          <select
            aria-label="Operation"
            value={operation}
            onChange={(e) => setOperation(e.target.value as Operation)}
          >
            {OPERATIONS.map((o) => (
              <option key={o.value} value={o.value}>
                {o.symbol} {o.label}
              </option>
            ))}
          </select>
          <input
            type="number"
            step="any"
            aria-label="Second number"
            placeholder="Second number"
            value={b}
            onChange={(e) => setB(e.target.value)}
            required
          />
        </div>
        <button type="submit" disabled={loading}>
          {loading ? 'Calculating…' : 'Calculate'}
        </button>
      </form>

      {result && (
        <p className="result" role="status">
          {result.a} {symbol} {result.b} = <strong>{result.result}</strong>
        </p>
      )}
      {error && (
        <p className="error" role="alert">
          {error}
        </p>
      )}
    </main>
  )
}
