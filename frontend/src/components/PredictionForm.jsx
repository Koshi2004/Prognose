import { useState } from 'react'
import ResultCard from './ResultCard'

import { API_URL } from '../api'

const initialForm = {
  studytime: 2,
  failures: 0,
  absences: 0,
  G1: 10,
  G2: 10,
}

function PredictionForm({ onPredicted }) {
  const [form, setForm] = useState(initialForm)
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  function handleChange(e) {
    const { name, value } = e.target
    setForm({ ...form, [name]: Number(value) })
  }

  async function handleSubmit(e) {
    e.preventDefault()
    setLoading(true)
    setError('')
    setResult(null)

    try {
      const res = await fetch(`${API_URL}/predict`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form),
      })
      if (!res.ok) {
        throw new Error(`Request failed (${res.status})`)
      }
      const data = await res.json()
      setResult(data)
      onPredicted()
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  const inputClass = 'w-full border border-slate-300 rounded-lg p-2'
  const labelClass = 'block text-sm font-medium text-slate-700 mb-1'

  return (
    <div className="w-full max-w-md">
      <form onSubmit={handleSubmit} className="bg-white p-6 rounded-xl shadow space-y-4">
        <div>
          <label className={labelClass}>Study time</label>
          <select name="studytime" value={form.studytime} onChange={handleChange} className={inputClass}>
            <option value={1}>Less than 2 hours / week</option>
            <option value={2}>2 to 5 hours / week</option>
            <option value={3}>5 to 10 hours / week</option>
            <option value={4}>More than 10 hours / week</option>
          </select>
        </div>

        <div>
          <label className={labelClass}>Past failures</label>
          <select name="failures" value={form.failures} onChange={handleChange} className={inputClass}>
            <option value={0}>0</option>
            <option value={1}>1</option>
            <option value={2}>2</option>
            <option value={3}>3 or more</option>
          </select>
        </div>

        <div>
          <label className={labelClass}>Absences</label>
          <input type="number" name="absences" min="0" max="93"
            value={form.absences} onChange={handleChange} className={inputClass} />
        </div>

        <div>
          <label className={labelClass}>G1 (1st period grade, 0 to 20)</label>
          <input type="number" name="G1" min="0" max="20"
            value={form.G1} onChange={handleChange} className={inputClass} />
        </div>

        <div>
          <label className={labelClass}>G2 (2nd period grade, 0 to 20)</label>
          <input type="number" name="G2" min="0" max="20"
            value={form.G2} onChange={handleChange} className={inputClass} />
        </div>

        <button
          type="submit"
          disabled={loading}
          className="w-full bg-emerald-600 text-white font-semibold rounded-lg p-2 hover:bg-emerald-700 disabled:opacity-50"
        >
          {loading ? 'Predicting...' : 'Predict'}
        </button>
      </form>

      {error && <p className="mt-4 text-red-600 text-center">{error}</p>}

      {result && <ResultCard result={result} />}
    </div>
  )
}

export default PredictionForm