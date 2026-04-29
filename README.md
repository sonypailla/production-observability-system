# Production Observability System (Metrics, Logs, Tracing)

A lightweight observability service that demonstrates structured logging, request tracing, service health checks, latency metrics, and incident-focused monitoring patterns for distributed systems.

This project is designed to show practical platform engineering skills around production visibility, debugging, and reducing mean time to resolution.

## Why this project matters

Production services need more than working code. They need visibility into latency, errors, throughput, traces, and health. This project shows how to build observability into a backend service from day one.

## Key Features

- Structured JSON logs
- Request correlation IDs
- Latency tracking
- Service health endpoint
- Error-rate tracking
- In-memory metrics dashboard API
- Incident simulation endpoint
- Docker-ready deployment
- Clean, recruiter-friendly backend code

## Tech Stack

- Python 3.11
- FastAPI
- Middleware-based tracing
- Docker
- JSON logging

## Project Structure

```text
production-observability-system/
├── src/
│   ├── main.py
│   ├── logging_config.py
│   ├── metrics.py
│   ├── middleware.py
│   └── routes.py
├── requirements.txt
├── Dockerfile
├── .gitignore
└── README.md
```

## Run Locally

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn src.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Endpoints

### Health Check

```http
GET /health
```

### Metrics

```http
GET /metrics
```

Example response:

```json
{
  "total_requests": 15,
  "successful_requests": 14,
  "failed_requests": 1,
  "average_latency_ms": 22.4,
  "p95_latency_ms": 70.2
}
```

### Simulate Normal Request

```http
GET /workload
```

### Simulate Incident

```http
GET /simulate-incident
```

## Resume Alignment

This project maps directly to platform engineering and SRE-style skills:

- Logs, metrics, and tracing
- MTTR reduction
- Production debugging
- Incident visibility
- API reliability
- Distributed system observability

## Future Improvements

- Export metrics to Prometheus
- Add OpenTelemetry tracing
- Add Grafana dashboard JSON
- Deploy to Kubernetes
- Add CloudWatch-compatible log formatting
