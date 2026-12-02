from datetime import timedelta
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from app.repositories.cost_repository import get_daily_totals


def _features(values, current_date, index):
    return [
        index,
        current_date.weekday(),
        current_date.day,
        current_date.month,
        values[-1],
        values[-7],
        values[-14],
        float(np.mean(values[-7:])),
        float(np.mean(values[-30:])),
    ]


def get_forecast(provider, horizon=30):
    history = get_daily_totals(provider)
    if len(history) < 45:
        raise ValueError("Se necesitan al menos 45 días de datos para entrenar el modelo.")

    dates = [item["date"] for item in history]
    values = [float(item["cost"]) for item in history]
    features = []
    targets = []

    for index in range(30, len(values)):
        features.append(_features(values[:index], dates[index], index))
        targets.append(values[index])

    model = RandomForestRegressor(
        n_estimators=180,
        max_depth=9,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1,
    )
    model.fit(np.asarray(features), np.asarray(targets))
    score = float(model.score(np.asarray(features), np.asarray(targets)))

    predicted_values = list(values)
    last_date = dates[-1]
    predictions = []

    for step in range(1, horizon + 1):
        forecast_date = last_date + timedelta(days=step)
        vector = _features(predicted_values, forecast_date, len(predicted_values))
        predicted = max(0.0, float(model.predict(np.asarray([vector]))[0]))
        predicted_values.append(predicted)
        predictions.append({
            "date": forecast_date.isoformat(),
            "cost": round(predicted, 2),
        })

    return {
        "provider": provider,
        "model": "RandomForestRegressor",
        "training_days": len(history),
        "training_score": round(score, 4),
        "horizon_days": horizon,
        "next_30_total": round(sum(item["cost"] for item in predictions), 2),
        "average_daily_forecast": round(sum(item["cost"] for item in predictions) / len(predictions), 2),
        "predictions": predictions,
    }
