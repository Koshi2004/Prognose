import { useEffect, useState } from 'react'
import PredictionForm from './components/PredictionForm'
import HistoryTable from './components/HistoryTable'
import { fetchHistory } from './api'

function App() {
  const [history, setHistory] = useState([])

  async function loadHistory() {
    try {
      const data = await fetchHistory(10)
      setHistory(data)
    } catch (err) {
      console.error(err)
    }
  }

  useEffect(() => {
    loadHistory()
  }, [])

  return (
    <div className="min-h-screen bg-slate-50 flex flex-col items-center py-10 px-4">
      <h1 className="text-5xl font-bold text-emerald-600">Prognose</h1>
      <p className="mt-2 mb-8 text-slate-500">Know the grade before it happens.</p>
      <PredictionForm onPredicted={loadHistory} />
      <HistoryTable records={history} />
    </div>
  )
}

export default App