from dataclasses import dataclass, field


@dataclass
class ServiceMetrics:
    total_requests: int = 0
    successful_requests: int = 0
    failed_requests: int = 0
    latencies_ms: list[float] = field(default_factory=list)

    def record_success(self, latency_ms: float) -> None:
        self.total_requests += 1
        self.successful_requests += 1
        self.latencies_ms.append(latency_ms)

    def record_failure(self, latency_ms: float) -> None:
        self.total_requests += 1
        self.failed_requests += 1
        self.latencies_ms.append(latency_ms)

    def snapshot(self) -> dict:
        sorted_latencies = sorted(self.latencies_ms)
        avg = sum(sorted_latencies) / len(sorted_latencies) if sorted_latencies else 0
        p95_index = int(len(sorted_latencies) * 0.95) - 1 if sorted_latencies else 0
        p95 = sorted_latencies[max(p95_index, 0)] if sorted_latencies else 0

        return {
            "total_requests": self.total_requests,
            "successful_requests": self.successful_requests,
            "failed_requests": self.failed_requests,
            "average_latency_ms": round(avg, 2),
            "p95_latency_ms": round(p95, 2),
        }


metrics = ServiceMetrics()
