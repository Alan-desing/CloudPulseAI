import { BrainCircuit, CheckCircle2, Lightbulb, Sparkles } from 'lucide-react'

export default function InsightPanel({ insights }) {
  return (
    <div className="insight-panel">
      <div className="insight-summary">
        <div className="insight-badge"><Sparkles size={14} /> Resumen ejecutivo</div>
        <p>{insights.executive_summary}</p>
      </div>
      <div className="insight-columns">
        <div>
          <div className="mini-heading"><BrainCircuit size={15} /> Señales principales</div>
          {insights.highlights.map(item => <div className="insight-line" key={item}><span className="insight-dot" />{item}</div>)}
        </div>
        <div>
          <div className="mini-heading"><Lightbulb size={15} /> Recomendaciones</div>
          {insights.recommendations.map(item => <div className="insight-line" key={item}><CheckCircle2 size={14} className="check-icon" />{item}</div>)}
        </div>
      </div>
      <div className="insight-source">Generado por: {insights.source === 'openai' ? 'OpenAI API' : 'motor local de reglas'}</div>
    </div>
  )
}
