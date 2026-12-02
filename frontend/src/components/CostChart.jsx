import { Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'

const currency = value => new Intl.NumberFormat('es-AR', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 }).format(value)

export default function CostChart({ data }) {
  const chartData = data.map(item => ({
    ...item,
    label: new Date(`${item.date}T12:00:00`).toLocaleDateString('es-AR', { day: '2-digit', month: 'short' }),
  }))

  return (
    <div className="chart-wrap">
      <ResponsiveContainer width="100%" height="100%">
        <AreaChart data={chartData} margin={{ top: 12, right: 8, left: 0, bottom: 0 }}>
          <defs>
            <linearGradient id="historicalFill" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#5b8cff" stopOpacity={0.30} />
              <stop offset="100%" stopColor="#5b8cff" stopOpacity={0.015} />
            </linearGradient>
            <linearGradient id="forecastFill" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stopColor="#22c99a" stopOpacity={0.24} />
              <stop offset="100%" stopColor="#22c99a" stopOpacity={0.015} />
            </linearGradient>
          </defs>
          <CartesianGrid stroke="#202a3d" strokeDasharray="4 5" vertical={false} />
          <XAxis dataKey="label" tick={{ fill: '#7f8ca5', fontSize: 11 }} axisLine={false} tickLine={false} minTickGap={26} />
          <YAxis tickFormatter={value => `$${Math.round(value)}`} tick={{ fill: '#7f8ca5', fontSize: 11 }} axisLine={false} tickLine={false} width={54} />
          <Tooltip
            contentStyle={{ background: '#111a2b', border: '1px solid #29364d', borderRadius: 12, color: '#f4f7ff' }}
            labelStyle={{ color: '#a9b6cc' }}
            formatter={(value, name) => [currency(value), name === 'historical' ? 'Gasto real' : 'Predicción']}
          />
          <Area type="monotone" dataKey="historical" stroke="#6795ff" strokeWidth={2.2} fill="url(#historicalFill)" connectNulls={false} dot={false} activeDot={{ r: 4, strokeWidth: 0 }} />
          <Area type="monotone" dataKey="forecast" stroke="#27c99b" strokeWidth={2.2} strokeDasharray="6 5" fill="url(#forecastFill)" connectNulls={false} dot={false} activeDot={{ r: 4, strokeWidth: 0 }} />
        </AreaChart>
      </ResponsiveContainer>
    </div>
  )
}
