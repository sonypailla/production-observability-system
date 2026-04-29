import random
import time

from fastapi import APIRouter, HTTPException

from src.metrics import metrics

router = APIRouter()


@router.get("/health")
def health() -> dict:
    return {"status": "healthy", "service": "production-observability-system"}


@router.get("/metrics")
def get_metrics() -> dict:
    return metrics.snapshot()


@router.get("/workload")
def workload() -> dict:
    simulated_latency = random.uniform(0.01, 0.08)
    time.sleep(simulated_latency)
    return {"status": "completed", "latency_seconds": round(simulated_latency, 3)}


@router.get("/simulate-incident")
def simulate_incident() -> None:
    raise HTTPException(status_code=503, detail="Simulated downstream service outage")
