import json
import urllib.error
import urllib.request
from app.core.config import AI_PROVIDER, OPENAI_API_KEY, OPENAI_MODEL
from app.repositories.cost_repository import get_daily_totals
from app.services.anomaly_service import detect_anomalies
from app.services.forecast_service import get_forecast


def _local_insights(provider, forecast=None, anomalies=None):
    history = get_daily_totals(provider)
    if forecast is None:
        forecast = get_forecast(provider)
    if anomalies is None:
        anomalies = detect_anomalies(provider)

    recent = sum(item["cost"] for item in history[-30:])
    previous = sum(item["cost"] for item in history[-60:-30])
    change = ((recent - previous) / previous * 100) if previous else 0.0
    direction = "aumentó" if change >= 0 else "disminuyó"
    summary = (
        f"El gasto de {provider.upper()} de los últimos 30 días fue de USD {recent:,.2f}. "
        f"Frente al período anterior, {direction} un {abs(change):.1f}%. "
        f"El modelo Random Forest estima USD {forecast['next_30_total']:,.2f} para los próximos 30 días."
    )

    highlights = [
        f"Promedio diario reciente: USD {recent / 30:,.2f}.",
        f"Predicción diaria promedio: USD {forecast['average_daily_forecast']:,.2f}.",
        f"Anomalías detectadas en el histórico: {len(anomalies)}.",
    ]

    recommendations = []
    if anomalies:
        recommendations.append("Revisar primero los días marcados como anómalos y contrastarlos con cambios de configuración o picos de demanda.")
    if change > 8:
        recommendations.append("Comparar el consumo de los proyectos con mayor gasto y establecer límites de presupuesto por servicio.")
    else:
        recommendations.append("Mantener el seguimiento semanal y revisar la evolución de la predicción antes de modificar recursos.")
    recommendations.append("Analizar los recursos de baja utilización antes de redimensionarlos, verificando que no afecte la disponibilidad.")

    return {
        "provider": provider,
        "source": "local_rules",
        "executive_summary": summary,
        "highlights": highlights,
        "recommendations": recommendations,
    }


def _openai_json(system_prompt, user_payload):
    payload = {
        "model": OPENAI_MODEL,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": json.dumps(user_payload, ensure_ascii=False)},
        ],
        "temperature": 0.3,
    }
    request = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            result = json.loads(response.read().decode("utf-8"))
        return json.loads(result["choices"][0]["message"]["content"])
    except (urllib.error.URLError, KeyError, IndexError, json.JSONDecodeError) as error:
        raise RuntimeError(f"No se pudo obtener una respuesta de OpenAI: {error}") from error


def generate_insights(provider, forecast=None, anomalies=None):
    local = _local_insights(provider, forecast, anomalies)
    if AI_PROVIDER != "openai" or not OPENAI_API_KEY:
        return local

    payload = {
        "provider": provider,
        "summary": local["executive_summary"],
        "highlights": local["highlights"],
        "recommendations": local["recommendations"],
    }
    generated = _openai_json(
        "Analizá costos cloud. Devolvé JSON con executive_summary, highlights (array) y recommendations (array). No inventes métricas; usá exclusivamente los datos recibidos.",
        payload,
    )
    return {"provider": provider, "source": "openai", **generated}


def answer_question(provider, message):
    local = _local_insights(provider)
    if AI_PROVIDER == "openai" and OPENAI_API_KEY:
        return _openai_json(
            "Sos CloudPulse AI, un asistente de costos cloud. Respondé en español con JSON {answer: string}. No inventes datos y usá exclusivamente el contexto provisto.",
            {"provider": provider, "question": message, "context": local},
        )["answer"]

    question = message.lower()
    forecast = get_forecast(provider)
    anomalies = detect_anomalies(provider)
    history = get_daily_totals(provider)
    recent = sum(item["cost"] for item in history[-30:])

    if any(word in question for word in ["predic", "pronostic", "próximo", "proximo", "forecast"]):
        return f"Para {provider.upper()}, el modelo Random Forest estima USD {forecast['next_30_total']:,.2f} durante los próximos 30 días, con un promedio diario de USD {forecast['average_daily_forecast']:,.2f}."
    if any(word in question for word in ["anomal", "atíp", "atip", "extrañ", "extrañ"]):
        if not anomalies:
            return f"No se detectaron anomalías con el umbral Z-score configurado para {provider.upper()}."
        latest = anomalies[0]
        return f"Se detectaron {len(anomalies)} anomalías. La más reciente es del {latest['date']}, con un gasto de USD {latest['cost']:,.2f} y Z-score {latest['z_score']}."
    if any(word in question for word in ["ahorr", "recomend", "optimiz"]):
        return "Revisá primero los días con gasto anómalo, compará los proyectos de mayor consumo y evaluá recursos con baja utilización antes de redimensionarlos. Las recomendaciones son orientativas y deben validarse con métricas reales."
    if any(word in question for word in ["gasto", "costo", "gastamos", "cuánto", "cuanto", "total"]):
        return f"El gasto acumulado de los últimos 30 días para {provider.upper()} es de USD {recent:,.2f}. {local['executive_summary']}"
    return f"Puedo ayudarte a revisar costos, predicciones, anomalías y recomendaciones de {provider.upper()}. Probá preguntarme cuánto se espera gastar el próximo mes o si se detectaron anomalías."
