import logging
import time
import uuid

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from src.metrics import metrics

logger = logging.getLogger(__name__)


class ObservabilityMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("x-request-id", str(uuid.uuid4()))
        start_time = time.perf_counter()

        try:
            response = await call_next(request)
            latency_ms = (time.perf_counter() - start_time) * 1000

            if response.status_code >= 500:
                metrics.record_failure(latency_ms)
            else:
                metrics.record_success(latency_ms)

            logger.info(
                "request_completed method=%s path=%s status=%s",
                request.method,
                request.url.path,
                response.status_code,
                extra={"request_id": request_id, "latency_ms": round(latency_ms, 2)},
            )
            response.headers["x-request-id"] = request_id
            return response

        except Exception:
            latency_ms = (time.perf_counter() - start_time) * 1000
            metrics.record_failure(latency_ms)
            logger.exception(
                "request_failed method=%s path=%s",
                request.method,
                request.url.path,
                extra={"request_id": request_id, "latency_ms": round(latency_ms, 2)},
            )
            raise
