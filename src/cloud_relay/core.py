"""Core domain service for cloud-relay."""

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class HealthReport:
    service: str
    status: str
    checked_at: str


def health_check() -> HealthReport:
    return HealthReport(
        service="cloud-relay",
        status="ok",
        checked_at=datetime.now(timezone.utc).isoformat(),
    )
