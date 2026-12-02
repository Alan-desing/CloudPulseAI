import { Cpu, Gauge, MemoryStick, TrendingDown, TrendingUp, Minus } from 'lucide-react'

const money = value => new Intl.NumberFormat('es-AR', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(value)

export default function OptimizationPanel({ optimization, provider }) {
  if (provider !== 'gcp' || !optimization) {
    return <div className="cloud-placeholder"><div className="placeholder-icon"><Cpu size={20} /></div><div><strong>Optimización de recursos GCP</strong><span>Seleccioná Google Cloud para ver el análisis de CPU, memoria y recomendaciones de capacidad.</span></div></div>
  }

  return (
    <div className="optimization-content">
      <div className="optimization-summary"><span>{optimization.resources_analyzed} recursos analizados</span><strong>{money(optimization.estimated_monthly_savings_usd)} <small>ahorro mensual estimado</small></strong></div>
      <div className="resource-list">
        {optimization.recommendations.map(item => {
          const Icon = item.action === 'downsize' ? TrendingDown : item.action === 'upsize' ? TrendingUp : Minus
          return (
            <div className="resource-item" key={item.resource_id}>
              <div className={`resource-action ${item.action}`}><Icon size={16} /></div>
              <div className="resource-main"><strong>{item.name}</strong><span>{item.title}</span><small>{item.reason}</small></div>
              <div className="resource-metrics"><span><Gauge size={12} /> {item.cpu_average}%</span><span><MemoryStick size={12} /> {item.memory_average}%</span></div>
              <div className="resource-saving">{item.estimated_monthly_savings_usd > 0 ? `-${money(item.estimated_monthly_savings_usd)}` : '—'}</div>
            </div>
          )
        })}
      </div>
      <div className="data-note">Métricas simuladas para demostración; no representan recursos reales de GCP.</div>
    </div>
  )
}
