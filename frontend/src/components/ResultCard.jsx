import AdviceCard from './AdviceCard'

const RISK_STYLES = {
  Safe: {
    icon: '🟢',
    badge: 'bg-emerald-100 text-emerald-700',
    bar: 'bg-emerald-500',
    message: 'On track! Keep up the good work.',
  },
  Warning: {
    icon: '🟡',
    badge: 'bg-amber-100 text-amber-700',
    bar: 'bg-amber-500',
    message: 'Borderline. A little extra effort can make a big difference.',
  },
  'At Risk': {
    icon: '🔴',
    badge: 'bg-red-100 text-red-700',
    bar: 'bg-red-500',
    message: 'Needs attention. Acting early can change this result.',
  },
}

function ResultCard({ result }) {
  const style = RISK_STYLES[result.risk_level]
  const percent = (result.predicted_g3 / 20) * 100

  return (
    <div className="mt-4 bg-white p-6 rounded-xl shadow text-center">
      <p className="text-slate-500">Predicted final grade (G3)</p>

      <p className="text-5xl font-bold text-slate-800 mt-1">
        {result.predicted_g3}
        <span className="text-xl text-slate-400"> / 20</span>
      </p>

      <span className={`inline-block mt-3 px-4 py-1 rounded-full font-semibold ${style.badge}`}>
        {style.icon} {result.risk_level}
      </span>

      <div className="relative mt-5 h-3 bg-slate-200 rounded-full overflow-hidden">
        <div className={`h-full ${style.bar}`} style={{ width: `${percent}%` }} />
        <div className="absolute top-0 left-1/2 h-full w-0.5 bg-slate-500" />
      </div>
      <p className="mt-1 text-xs text-slate-400">Line in the middle = pass mark (10)</p>

      <p className="mt-4 text-slate-600">{style.message}</p>

      <p className="mt-4 text-slate-600">{style.message}</p>

      <AdviceCard key={result.id} predictionId={result.id} />

      <p className="mt-4 text-xs text-slate-400">
        This is an estimate based on past patterns, not a final verdict.
      </p>
    </div>
  )
}

export default ResultCard