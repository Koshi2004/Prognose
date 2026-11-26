export const API_URL = 'http://127.0.0.1:8000'

export async function fetchHistory(limit = 10) {
  const res = await fetch(`${API_URL}/predictions?limit=${limit}`)
  if (!res.ok) {
    throw new Error(`Request failed (${res.status})`)
  }
  return res.json()
}