import { useEffect, useState } from 'react'
import {
  Activity, AlertCircle, BarChart3, Bell, Bot, BrainCircuit, Cloud, CloudCog,
  Database, LayoutDashboard, RefreshCw, Settings2,
  ShieldCheck, Sparkles, Wallet, Zap,
} from 'lucide-react'
import { getDashboard } from './api'
import MetricCard from './components/MetricCard'
import CostChart from './components/CostChart'
import AnomalyPanel from './components/AnomalyPanel'
import InsightPanel from './components/InsightPanel'
import OptimizationPanel from './components/OptimizationPanel'
import ChatPanel from './components/ChatPanel'

const money = value => new Intl.NumberFormat('es-AR', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(value || 0)

export default function App() {
  const [provider, setProvider] = useState('aws')
  const [days, setDays] = useState(90)
  const [dashboard, setDashboard] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  async function loadDashboard() {
    setLoading(true)
    setError('')
    try {
      const result = await getDashboard(provider, days)
      setDashboard(result)
    } catch (requestError) {
      setError(requestError.message)
      setDashboard(null)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    loadDashboard()
  }, [provider, days])

  const metrics = dashboard?.metrics
  const providerName = provider === 'aws' ? 'Amazon Web Services' : 'Google Cloud Platform'

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand"><div className="brand-mark"><Activity size={21} strokeWidth={2.6} /></div><div><strong>CloudPulse<span>AI</span></strong><small>CLOUD INTELLIGENCE</small></div></div>
        <div className="workspace-label">WORKSPACE</div>
        <button className="nav-item active"><LayoutDashboard size={17} /> Overview</button>
        <a className="nav-item" href="#costs"><BarChart3 size={17} /> Cost analytics</a>
        <a className="nav-item" href="#anomalies"><Bell size={17} /> Anomalies <span className="nav-count">{metrics?.anomaly_count ?? '—'}</span></a>
        <a className="nav-item" href="#optimization"><CloudCog size={17} /> Optimization</a>
        <a className="nav-item" href="#assistant"><Bot size={17} /> AI assistant</a>
        <div className="sidebar-divider" />
        <div className="workspace-label">PLATFORM</div>
        <div className="platform-item"><span className="platform-dot aws-dot" /> Amazon AWS <span className="platform-status">DEMO</span></div>
        <div className="platform-item"><span className="platform-dot gcp-dot" /> Google Cloud <span className="platform-status">DEMO</span></div>
        <div className="sidebar-bottom"><div className="local-badge"><ShieldCheck size={15} /><span><strong>Local environment</strong><small>No cloud billing enabled</small></span></div><div className="profile"><div className="profile-avatar">CP</div><div><strong>CloudPulse Admin</strong><small>Demo workspace</small></div><Settings2 size={16} /></div></div>
      </aside>

      <main className="main-content">
        <header className="topbar"><div className="breadcrumb">Workspace <span>/</span> <strong>Overview</strong></div><div className="top-actions"><span className="live-indicator"><i /> LOCAL DEMO</span><button className="icon-button" onClick={loadDashboard} aria-label="Actualizar"><RefreshCw size={17} /></button><div className="top-avatar">CP</div></div></header>
        <div className="page-content">
          <section className="page-heading"><div><div className="eyebrow"><Sparkles size={13} /> CLOUD COST INTELLIGENCE</div><h1>Cost overview</h1><p>Monitoreá, entendé y optimizá el gasto de tu infraestructura cloud.</p></div><div className="heading-actions"><label className="select-wrap"><Cloud size={15} /><select value={provider} onChange={event => setProvider(event.target.value)}><option value="aws">Amazon AWS</option><option value="gcp">Google Cloud</option></select></label><label className="select-wrap period-select"><select value={days} onChange={event => setDays(Number(event.target.value))}><option value={30}>Últimos 30 días</option><option value={60}>Últimos 60 días</option><option value={90}>Últimos 90 días</option><option value={180}>Últimos 180 días</option></select></label></div></section>

          {error ? <div className="error-banner"><AlertCircle size={18} /><div><strong>No se pudo cargar el dashboard</strong><span>{error} Revisá que el backend esté ejecutándose en http://localhost:8000.</span></div><button onClick={loadDashboard}>Reintentar</button></div> : null}
          {loading && !dashboard ? <div className="loading-state"><div className="loader" />Cargando indicadores de {providerName}…</div> : null}

          {dashboard ? <>
            <section className="metrics-grid">
              <MetricCard label="Gasto últimos 30 días" value={money(metrics.last_30_days_usd)} detail="vs. período anterior" trend={metrics.change_percent} icon={Wallet} tone="blue" />
              <MetricCard label="Forecast · próximos 30 días" value={money(metrics.forecast_30_days_usd)} detail="predicción Random Forest" icon={BrainCircuit} tone="green" />
              <MetricCard label="Promedio diario" value={money(metrics.average_daily_usd)} detail="gasto por día" icon={Activity} tone="violet" />
              <MetricCard label="Anomalías detectadas" value={metrics.anomaly_count} detail="método Z-score · umbral 2.0" icon={AlertCircle} tone="orange" />
            </section>

            <section className="content-grid" id="costs">
              <article className="panel chart-panel"><div className="panel-heading"><div><div className="panel-kicker">SPENDING ANALYTICS</div><h2>Cost history & forecast</h2><p>Gasto diario histórico y proyección a 30 días</p></div><div className="chart-legend"><span><i className="legend-historical" /> Histórico</span><span><i className="legend-forecast" /> Predicción</span></div></div><CostChart data={dashboard.chart} /><div className="chart-footer"><span><Database size={13} /> {dashboard.forecast.training_days} días usados para entrenar</span><span><BrainCircuit size={13} /> {dashboard.forecast.model} · R² {dashboard.forecast.training_score}</span></div></article>
              <article className="panel breakdown-panel"><div className="panel-heading"><div><div className="panel-kicker">COST DISTRIBUTION</div><h2>Top projects</h2><p>Distribución de los últimos 30 días</p></div><span className="section-count">Por proyecto</span></div><div className="project-list">{dashboard.projects.map((project, index) => { const total = dashboard.projects.reduce((sum, item) => sum + item.cost, 0); const width = total ? project.cost / total * 100 : 0; return <div className="project-row" key={project.project}><div className="project-name"><span className={`project-index index-${index % 4}`}>{String(index + 1).padStart(2, '0')}</span><strong>{project.project}</strong><span>{money(project.cost)}</span></div><div className="project-track"><i style={{ width: `${width}%` }} /></div><div className="project-percent">{width.toFixed(1)}%</div></div> })}</div><div className="breakdown-total"><span>Total del período</span><strong>{money(metrics.last_30_days_usd)}</strong></div></article>
            </section>

            <section className="content-grid lower-grid">
              <article className="panel" id="anomalies"><div className="panel-heading"><div><div className="panel-kicker">RISK DETECTION</div><h2>Anomaly detection</h2><p>Desvíos relevantes frente al comportamiento habitual</p></div><span className="section-count">{dashboard.anomalies.length} eventos</span></div><AnomalyPanel anomalies={dashboard.anomalies} /></article>
              <article className="panel" id="optimization"><div className="panel-heading"><div><div className="panel-kicker">RESOURCE EFFICIENCY</div><h2>Cloud optimization</h2><p>Recomendaciones basadas en uso de recursos</p></div><span className="recommendation-tag"><Zap size={12} /> GCP</span></div><OptimizationPanel optimization={dashboard.optimization} provider={provider} /></article>
            </section>

            <section className="panel insights-panel"><div className="panel-heading"><div><div className="panel-kicker">INTELLIGENCE LAYER</div><h2>AI executive insights</h2><p>Lectura ejecutiva de los indicadores y próximos pasos sugeridos</p></div><span className="ai-tag"><Sparkles size={13} /> INSIGHTS</span></div><InsightPanel insights={dashboard.insights} /></section>

            <section className="panel assistant-section" id="assistant"><div className="panel-heading"><div><div className="panel-kicker">ASK YOUR CLOUD DATA</div><h2>AI cost consultant</h2><p>Consultá los datos de {providerName} en lenguaje natural.</p></div><span className="assistant-online"><i /> READY</span></div><ChatPanel key={provider} provider={provider} /></section>
          </> : null}
          <footer className="footer"><span>© 2026 CloudPulse AI</span><span><span className="footer-dot" /> Datos simulados · Ejecución local</span><span>Built for cloud clarity</span></footer>
        </div>
      </main>
    </div>
  )
}
