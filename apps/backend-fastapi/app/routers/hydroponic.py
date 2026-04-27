"""Hydroponic simulation and data endpoints."""

import math
import random
from datetime import datetime, timedelta
from typing import Optional

from fastapi import APIRouter, Query, Request
from pydantic import BaseModel

from app.utils import get_current_user, success_response

router = APIRouter()


class SimulationParams(BaseModel):
    plant: str = "lettuce"
    lightHours: float = 16
    pH: float = 6.0
    ec: float = 1.5
    waterTemp: float = 22
    airTemp: float = 24
    humidity: float = 65
    days: int = 30


def simulate_growth(params: SimulationParams) -> list[dict]:
    """Simple growth simulation model."""
    ph_factor = 1 - abs(params.pH - 6.0) * 0.15
    ec_factor = 1 - abs(params.ec - 1.5) * 0.1
    light_factor = min(params.lightHours / 16, 1.2)
    temp_factor = 1 - abs(params.waterTemp - 22) * 0.03
    humidity_factor = 1 - abs(params.humidity - 65) * 0.005

    growth_rate = 0.8 * ph_factor * ec_factor * light_factor * temp_factor * humidity_factor

    results = []
    height = 2.0
    leaf_count = 2
    for day in range(params.days):
        height += growth_rate * (1 + math.sin(day / 5) * 0.1)
        if day % 3 == 0 and day > 0:
            leaf_count += 1
        results.append({
            "day": day + 1,
            "height": round(height, 1),
            "leafCount": leaf_count,
            "healthScore": round(min(100, 60 + growth_rate * 50 + random.uniform(-3, 3))),
        })
    return results


@router.post("/simulate")
async def run_simulation(params: SimulationParams, request: Request):
    get_current_user(request)
    results = simulate_growth(params)
    final = results[-1] if results else {}
    return success_response({
        "growthData": results,
        "summary": {
            "finalHeight": final.get("height", 0),
            "yieldScore": round((final.get("height", 0) / 35) * 100),
            "healthScore": final.get("healthScore", 0),
            "daysToHarvest": params.days,
        },
    })


@router.get("/history")
async def get_history(
    request: Request,
    days: int = Query(default=30, ge=1, le=365),
):
    get_current_user(request)
    base_date = datetime.now() - timedelta(days=days)
    records = []
    height = 2.0
    for i in range(days):
        date = base_date + timedelta(days=i)
        height += 1.1 + random.uniform(-0.3, 0.5)
        records.append({
            "date": date.strftime("%Y-%m-%d"),
            "pH": round(5.5 + random.uniform(0, 1.5), 1),
            "ec": round(1.0 + random.uniform(0, 1.5), 1),
            "waterTemp": round(20 + random.uniform(0, 6), 1),
            "airTemp": round(22 + random.uniform(0, 6), 1),
            "humidity": round(55 + random.uniform(0, 20)),
            "lightHours": round(12 + random.uniform(0, 6)),
            "height": round(height, 1),
        })
    return success_response(records)


@router.get("/overview")
async def get_overview(request: Request):
    get_current_user(request)
    return success_response({
        "predictedGrowth": 87,
        "yieldScore": 92,
        "healthScore": 95,
        "daysToHarvest": 14,
        "currentEnvironment": {
            "pH": 6.2,
            "ec": 1.8,
            "waterTemp": 24,
            "airTemp": 26,
            "humidity": 65,
            "lightHours": 16,
        },
    })
