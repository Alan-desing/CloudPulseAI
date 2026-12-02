const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

async function request(path, options = {}) {
  const response = await fetch(`${API_URL}${path}`, {
    headers: { 'Content-Type': 'application/json', ...options.headers },
    ...options,
  })
  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'Error de conexión con la API.' }))
    throw new Error(error.detail || 'No se pudo completar la solicitud.')
  }
  return response.json()
}

export function getDashboard(provider, days) {
  return request(`/dashboard?provider=${provider}&days=${days}`)
}

export function sendMessage(provider, message) {
  return request('/chat', {
    method: 'POST',
    body: JSON.stringify({ provider, message }),
  })
}
