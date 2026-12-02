import math
from app.repositories.cost_repository import get_daily_totals


def detect_anomalies(provider, threshold=2.0, window=30):
    history = get_daily_totals(provider)
    anomalies = []

    for index in range(window, len(history)):
        previous = [item["cost"] for item in history[index - window:index]]
        mean = sum(previous) / len(previous)
        variance = sum((value - mean) ** 2 for value in previous) / len(previous)
        standard_deviation = math.sqrt(variance)
        current = history[index]
        if standard_deviation == 0:
            continue
        z_score = (current["cost"] - mean) / standard_deviation
        if abs(z_score) >= threshold:
            anomalies.append({
                "date": current["date"].isoformat(),
                "provider": provider,
                "cost": round(current["cost"], 2),
                "baseline": round(mean, 2),
                "z_score": round(z_score, 2),
                "severity": "high" if abs(z_score) >= 3 else "medium",
                "description": "El gasto superó la variación habitual de los últimos 30 días." if z_score > 0 else "El gasto quedó por debajo de la variación habitual de los últimos 30 días.",
            })

    return list(reversed(anomalies[-20:]))
