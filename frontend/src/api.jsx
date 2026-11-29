export const API_URL = 'http://127.0.0.1:8000'

export async function fetchHistory(limit = 10) {
  const res = await fetch(`${API_URL}/predictions?limit=${limit}`)
  if (!res.ok) {
    throw new Error(`Request failed (${res.status})`)
  }
  return res.json()
}

export async function fetchAdvice(predictionId) {
  const res = await fetch(`${API_URL}/advice/${predictionId}`, { method: 'POST' })

  if (!res.ok) {
    let message = `Request failed (${res.status})`
    try {
      const body = await res.json()
      if (typeof body.detail === 'string') {
        message = body.detail
      }
    } catch {
      // response was not JSON, keep the default message
    }
    throw new Error(message)
  }

  return res.json()
}