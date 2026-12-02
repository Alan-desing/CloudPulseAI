import csv
from collections import defaultdict
from datetime import date
from app.core.config import COSTS_FILE


def load_cost_records():
    if not COSTS_FILE.exists():
        raise FileNotFoundError(f"No se encontró el archivo de datos: {COSTS_FILE}")
    records = []
    with COSTS_FILE.open("r", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            records.append({
                "date": date.fromisoformat(row["date"]),
                "provider": row["provider"].lower(),
                "project": row["project"],
                "service": row["service"],
                "cost_usd": float(row["cost_usd"]),
            })
    return records


def get_daily_totals(provider):
    totals = defaultdict(float)
    for record in load_cost_records():
        if record["provider"] == provider.lower():
            totals[record["date"]] += record["cost_usd"]
    return [{"date": day, "cost": round(cost, 2)} for day, cost in sorted(totals.items())]


def get_cost_records(provider, days=30):
    records = [record for record in load_cost_records() if record["provider"] == provider.lower()]
    dates = sorted({record["date"] for record in records})
    selected = set(dates[-days:])
    return [
        {**record, "date": record["date"].isoformat(), "cost_usd": round(record["cost_usd"], 2)}
        for record in records if record["date"] in selected
    ]


def get_project_totals(provider, days=30):
    totals = defaultdict(float)
    records = get_cost_records(provider, days)
    for record in records:
        totals[record["project"]] += record["cost_usd"]
    return [{"project": project, "cost": round(cost, 2)} for project, cost in sorted(totals.items(), key=lambda item: item[1], reverse=True)]
