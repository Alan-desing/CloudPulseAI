from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
COSTS_FILE = DATA_DIR / "costs.csv"
METRICS_FILE = DATA_DIR / "compute_metrics.json"
AI_PROVIDER = os.getenv("AI_PROVIDER", "local").lower()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
API_CORS_ORIGINS = os.getenv("API_CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173")
CORS_ORIGINS = [origin.strip() for origin in API_CORS_ORIGINS.split(",") if origin.strip()]
