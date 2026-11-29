import { useState } from 'react'
import { fetchAdvice } from '../api'

function AdviceCard({ predictionId }) {
  const [tips, setTips] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function handleClick() {
    setLoading(true)
    setError('')
    try {
      const data = await fetchAdvice(predictionId)
      const lines = data.advice
        .split('\n')
        .map((line) => line.replace(/^-\s*/, '').trim())
        .filter(Boolean)
      setTips(lines)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="mt-5 text-left">
      {tips.length === 0 && (
        <button
          onClick={handleClick}
          disabled={loading}
          className="w-full border border-emerald-600 text-emerald-700 font-semibold rounded-lg p-2 hover:bg-emerald-50 disabled:opacity-50"
        >
          {loading ? 'Thinking...' : '✨ Get AI study tips'}
        </button>
      )}

      {error && <p className="mt-2 text-sm text-red-600">{error}</p>}

      {tips.length > 0 && (
        <div className="bg-emerald-50 rounded-lg p-4">
          <p className="font-semibold text-emerald-700 mb-2">✨ AI study tips</p>
          <ul className="list-disc pl-5 space-y-1 text-sm text-slate-700">
            {tips.map((tip, i) => (
              <li key={i}>{tip}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}

export default AdviceCard