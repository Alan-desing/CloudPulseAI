import { AlertTriangle, ArrowUpRight, CalendarDays } from 'lucide-react'

const money = value => new Intl.NumberFormat('es-AR', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(value)

export default function AnomalyPanel({ anomalies }) {
  return (
    <div className="anomaly-list">
      {anomalies.length === 0 ? (
        <div className="empty-state"><div className="empty-icon"><AlertTriangle size={20} /></div><strong>Sin anomalías detectadas</strong><span>El histórico no muestra desvíos sobre el umbral configurado.</span></div>
      ) : anomalies.slice(0, 5).map(item => (
        <div className="anomaly-item" key={`${item.provider}-${item.date}`}>
          <div className="anomaly-symbol"><AlertTriangle size={16} /></div>
          <div className="anomaly-content">
            <div className="anomaly-title">Variación de gasto detectada</div>
            <div className="anomaly-meta"><CalendarDays size={12} /> {new Date(`${item.date}T12:00:00`).toLocaleDateString('es-AR')} · Z-score {item.z_score}</div>
          </div>
          <div className="anomaly-amount"><strong>{money(item.cost)}</strong><span><ArrowUpRight size={12} /> {item.severity === 'high' ? 'Alta' : 'Media'}</span></div>
        </div>
      ))}
    </div>
  )
}
