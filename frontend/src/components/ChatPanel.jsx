import { useEffect, useRef, useState } from 'react'
import { Bot, MessageCircle, Send, Sparkles, UserRound } from 'lucide-react'
import { sendMessage } from '../api'

const suggestions = ['¿Cuánto se espera gastar el próximo mes?', '¿Se detectaron anomalías?', '¿Qué podemos hacer para ahorrar?']

export default function ChatPanel({ provider }) {
  const [messages, setMessages] = useState([{ role: 'assistant', text: 'Hola. Soy el consultor de CloudPulse AI. Puedo ayudarte a interpretar costos, predicciones y anomalías.' }])
  const [value, setValue] = useState('')
  const [busy, setBusy] = useState(false)
  const bottomRef = useRef(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, busy])

  async function submit(text = value) {
    const message = text.trim()
    if (!message || busy) return
    setMessages(current => [...current, { role: 'user', text: message }])
    setValue('')
    setBusy(true)
    try {
      const result = await sendMessage(provider, message)
      setMessages(current => [...current, { role: 'assistant', text: result.answer }])
    } catch (error) {
      setMessages(current => [...current, { role: 'assistant', text: error.message }])
    } finally {
      setBusy(false)
    }
  }

  return (
    <div className="chat-panel">
      <div className="chat-intro"><div className="chat-avatar"><Bot size={19} /></div><div><strong>CloudPulse Assistant</strong><span><i /> Consultor local · {provider.toUpperCase()}</span></div><div className="chat-ai-label"><Sparkles size={12} /> AI</div></div>
      <div className="chat-messages">
        {messages.map((message, index) => (
          <div className={`chat-message ${message.role}`} key={`${message.role}-${index}`}>
            <div className="message-avatar">{message.role === 'assistant' ? <Bot size={14} /> : <UserRound size={14} />}</div>
            <div className="message-bubble">{message.text}</div>
          </div>
        ))}
        {busy ? <div className="typing-indicator">Analizando los datos…</div> : null}
        <div ref={bottomRef} />
      </div>
      {messages.length === 1 ? <div className="chat-suggestions">{suggestions.map(item => <button key={item} onClick={() => submit(item)}>{item}</button>)}</div> : null}
      <form className="chat-form" onSubmit={event => { event.preventDefault(); submit() }}>
        <input value={value} onChange={event => setValue(event.target.value)} placeholder="Preguntá sobre tus costos…" maxLength={1000} />
        <button type="submit" disabled={!value.trim() || busy} aria-label="Enviar mensaje"><Send size={16} /></button>
      </form>
      <div className="chat-disclaimer"><MessageCircle size={11} /> Las respuestas usan los datos de demostración cargados en el proyecto.</div>
    </div>
  )
}
