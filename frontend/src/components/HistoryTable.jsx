const BADGE = {
  Safe: 'bg-emerald-100 text-emerald-700',
  Warning: 'bg-amber-100 text-amber-700',
  'At Risk': 'bg-red-100 text-red-700',
}

function formatDate(value) {
  const iso = value.endsWith('Z') ? value : value + 'Z'
  return new Date(iso).toLocaleString()
}

function HistoryTable({ records }) {
  if (records.length === 0) {
    return <p className="mt-8 text-slate-400">No predictions yet.</p>
  }

  return (
    <div className="w-full max-w-3xl mt-10">
      <h2 className="text-xl font-semibold text-slate-700 mb-3">Recent predictions</h2>
      <div className="overflow-x-auto bg-white rounded-xl shadow">
        <table className="w-full text-sm text-left">
          <thead className="bg-slate-100 text-slate-600">
            <tr>
              <th className="p-3">Time</th>
              <th className="p-3">G1</th>
              <th className="p-3">G2</th>
              <th className="p-3">Absences</th>
              <th className="p-3">Predicted G3</th>
              <th className="p-3">Risk</th>
            </tr>
          </thead>
          <tbody>
            {records.map((r) => (
              <tr key={r.id} className="border-t border-slate-100">
                <td className="p-3">{formatDate(r.created_at)}</td>
                <td className="p-3">{r.g1}</td>
                <td className="p-3">{r.g2}</td>
                <td className="p-3">{r.absences}</td>
                <td className="p-3 font-semibold">{r.predicted_g3}</td>
                <td className="p-3">
                  <span className={`px-3 py-1 rounded-full font-medium ${BADGE[r.risk_level]}`}>
                    {r.risk_level}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

export default HistoryTable