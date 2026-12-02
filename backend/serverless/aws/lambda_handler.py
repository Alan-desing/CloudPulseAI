import json
import sys
from pathlib import Path

FUNCTION_DIR = Path(__file__).resolve().parent
BACKEND_CANDIDATE = FUNCTION_DIR.parent.parent
BACKEND_DIR = BACKEND_CANDIDATE if (BACKEND_CANDIDATE / "app").exists() else FUNCTION_DIR
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.services.forecast_service import get_forecast
from app.services.anomaly_service import detect_anomalies
from app.services.ai_service import generate_insights


def lambda_handler(event, context):
    path = event.get("rawPath") or event.get("path") or "/forecast"
    parameters = event.get("queryStringParameters") or {}
    provider = (parameters.get("provider") or "aws").lower()

    if path.endswith("/forecast"):
        result = get_forecast(provider, 30)
    elif path.endswith("/anomalies"):
        result = {"provider": provider, "anomalies": detect_anomalies(provider)}
    elif path.endswith("/insights"):
        result = generate_insights(provider)
    else:
        result = {"error": "Ruta no soportada"}
        return {"statusCode": 404, "headers": {"Content-Type": "application/json"}, "body": json.dumps(result)}

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(result, ensure_ascii=False),
    }
