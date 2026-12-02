from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field
from app.repositories.cost_repository import get_daily_totals, get_cost_records, get_project_totals
from app.services.forecast_service import get_forecast
from app.services.anomaly_service import detect_anomalies
from app.services.ai_service import generate_insights, answer_question
from app.core.config import AI_PROVIDER, OPENAI_API_KEY
from app.services.optimization_service import get_recommendations

router = APIRouter()
VALID_PROVIDERS = {"aws", "gcp"}


class ChatRequest(BaseModel):
    provider: str = Field(pattern="^(aws|gcp)$")
    message: str = Field(min_length=2, max_length=1000)


def _provider(value):
    normalized = value.lower()
    if normalized not in VALID_PROVIDERS:
        raise HTTPException(status_code=422, detail="El proveedor debe ser aws o gcp.")
    return normalized


@router.get("/health")
def health():
    return {"status": "ok", "mode": "local_demo", "timestamp": datetime.now(timezone.utc).isoformat()}


@router.get("/costs")
def costs(provider: str = "aws", days: int = Query(default=30, ge=1, le=180)):
    provider = _provider(provider)
    return {"provider": provider, "days": days, "records": get_cost_records(provider, days)}


@router.get("/forecast")
def forecast(provider: str = "aws", horizon: int = Query(default=30, ge=1, le=60)):
    provider = _provider(provider)
    try:
        return get_forecast(provider, horizon)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@router.get("/anomalies")
def anomalies(provider: str = "aws"):
    provider = _provider(provider)
    return {"provider": provider, "method": "z-score", "threshold": 2.0, "anomalies": detect_anomalies(provider)}


@router.get("/insights")
def insights(provider: str = "aws"):
    provider = _provider(provider)
    try:
        return generate_insights(provider)
    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error


@router.get("/optimization")
def optimization():
    return get_recommendations()


@router.post("/chat")
def chat(request: ChatRequest):
    try:
        answer = answer_question(request.provider, request.message)
        return {"provider": request.provider, "answer": answer, "source": "openai" if AI_PROVIDER == "openai" and OPENAI_API_KEY else "local_rules"}
    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error


@router.get("/dashboard")
def dashboard(provider: str = "aws", days: int = Query(default=90, ge=30, le=180)):
    provider = _provider(provider)
    history = get_daily_totals(provider)
    forecast_result = get_forecast(provider, 30)
    anomaly_result = detect_anomalies(provider)
    insight_result = generate_insights(provider, forecast_result, anomaly_result)
    selected_history = history[-days:]
    records = get_cost_records(provider, 30)
    projects = get_project_totals(provider, 30)
    last_30 = sum(item["cost"] for item in history[-30:])
    previous_30 = sum(item["cost"] for item in history[-60:-30])
    change = ((last_30 - previous_30) / previous_30 * 100) if previous_30 else 0.0
    chart = [
        {"date": item["date"].isoformat(), "historical": item["cost"], "forecast": None}
        for item in selected_history
    ]
    chart.extend({"date": item["date"], "historical": None, "forecast": item["cost"]} for item in forecast_result["predictions"])
    optimization_result = get_recommendations() if provider == "gcp" else None

    return {
        "provider": provider,
        "period_days": days,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "mode": "simulated_data_local_execution",
        "metrics": {
            "last_30_days_usd": round(last_30, 2),
            "previous_30_days_usd": round(previous_30, 2),
            "change_percent": round(change, 1),
            "forecast_30_days_usd": forecast_result["next_30_total"],
            "average_daily_usd": round(last_30 / 30, 2),
            "anomaly_count": len(anomaly_result),
            "project_count": len(projects),
        },
        "chart": chart,
        "forecast": forecast_result,
        "anomalies": anomaly_result,
        "insights": insight_result,
        "optimization": optimization_result,
        "projects": projects,
        "recent_records": records[-20:],
    }
