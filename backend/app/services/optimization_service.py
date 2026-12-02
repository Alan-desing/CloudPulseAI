import json
from app.core.config import METRICS_FILE


def get_recommendations():
    with METRICS_FILE.open("r", encoding="utf-8") as file:
        resources = json.load(file)

    recommendations = []
    for resource in resources:
        cpu = float(resource["cpu_average"])
        memory = float(resource["memory_average"])
        current_cost = float(resource["monthly_cost_usd"])
        if cpu < 30 and memory < 65:
            action = "downsize"
            title = "Evaluar una instancia más pequeña"
            savings = round(current_cost * 0.25, 2)
            reason = "El uso promedio de CPU y memoria es bajo para el tamaño actual."
        elif cpu > 80 or memory > 85:
            action = "upsize"
            title = "Evaluar ampliar la capacidad"
            savings = 0.0
            reason = "El recurso presenta una utilización elevada y podría necesitar más capacidad."
        else:
            action = "keep"
            title = "Mantener la configuración actual"
            savings = 0.0
            reason = "La utilización observada se encuentra dentro de un rango equilibrado."

        recommendations.append({
            **resource,
            "action": action,
            "title": title,
            "reason": reason,
            "estimated_monthly_savings_usd": savings,
        })

    return {
        "provider": "gcp",
        "source": "simulated_metrics",
        "resources_analyzed": len(recommendations),
        "estimated_monthly_savings_usd": round(sum(item["estimated_monthly_savings_usd"] for item in recommendations), 2),
        "recommendations": recommendations,
    }
