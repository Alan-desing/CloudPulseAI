import { ArrowDownRight, ArrowUpRight } from 'lucide-react'

export default function MetricCard({ label, value, detail, trend, icon: Icon, tone = 'blue' }) {
  const isPositive = typeof trend === 'number' && trend > 0
  return (
    <article className="metric-card">
      <div className={`metric-icon ${tone}`}><Icon size={19} /></div>
      <div className="metric-label">{label}</div>
      <div className="metric-value">{value}</div>
      <div className="metric-detail">
        {typeof trend === 'number' ? (
          <span className={isPositive ? 'trend up' : 'trend down'}>
            {isPositive ? <ArrowUpRight size={14} /> : <ArrowDownRight size={14} />}
            {Math.abs(trend).toFixed(1)}%
          </span>
        ) : null}
        <span>{detail}</span>
      </div>
    </article>
  )
}
