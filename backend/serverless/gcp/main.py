import json
import sys
from pathlib import Path

FUNCTION_DIR = Path(__file__).resolve().parent
BACKEND_CANDIDATE = FUNCTION_DIR.parent.parent
BACKEND_DIR = BACKEND_CANDIDATE if (BACKEND_CANDIDATE / "app").exists() else FUNCTION_DIR
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.services.optimization_service import get_recommendations


def optimization_http(request):
    if getattr(request, "method", "GET") != "GET":
        return (json.dumps({"error": "Método no permitido"}), 405, {"Content-Type": "application/json"})
    result = get_recommendations()
    return (json.dumps(result, ensure_ascii=False), 200, {"Content-Type": "application/json"})
