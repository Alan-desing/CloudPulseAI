from app.services.forecast_service import get_forecast
from app.services.anomaly_service import detect_anomalies
from app.services.optimization_service import get_recommendations
from app.services.ai_service import generate_insights, answer_question


def test_forecast_returns_30_days():
    result = get_forecast("aws", 30)
    assert result["model"] == "RandomForestRegressor"
    assert len(result["predictions"]) == 30
    assert result["next_30_total"] > 0


def test_anomaly_detection_returns_valid_items():
    result = detect_anomalies("aws")
    assert isinstance(result, list)
    assert all("z_score" in item and "date" in item for item in result)


def test_gcp_optimization_returns_recommendations():
    result = get_recommendations()
    assert result["provider"] == "gcp"
    assert result["resources_analyzed"] == len(result["recommendations"])


def test_insights_and_chat_work_without_external_ai():
    result = generate_insights("gcp")
    answer = answer_question("gcp", "¿Cuánto se espera gastar el próximo mes?")
    assert result["executive_summary"]
    assert "USD" in answer
