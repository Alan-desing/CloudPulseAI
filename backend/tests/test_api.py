from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_dashboard_for_both_providers():
    for provider in ["aws", "gcp"]:
        response = client.get(f"/dashboard?provider={provider}&days=90")
        assert response.status_code == 200
        assert response.json()["metrics"]["forecast_30_days_usd"] > 0


def test_chat():
    response = client.post("/chat", json={"provider": "aws", "message": "¿Qué predicción hay?"})
    assert response.status_code == 200
    assert response.json()["answer"]
