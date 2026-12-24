"""Offline alert-triage example using synthetic data only.

This example demonstrates deterministic normalization and a concise triage
summary. It does not call external services or execute response actions.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import json


@dataclass(frozen=True)
class Alert:
    alert_id: str
    source: str
    title: str
    severity: str
    endpoint: str
    observed_at: str
    description: str


def validate_alert(raw: dict[str, str]) -> Alert:
    required = {
        "alert_id", "source", "title", "severity",
        "endpoint", "observed_at", "description",
    }
    missing = required.difference(raw)
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(sorted(missing))}")

    severity = raw["severity"].lower()
    if severity not in {"informational", "low", "medium", "high", "critical"}:
        raise ValueError(f"Unsupported severity: {raw['severity']}")

    parsed = datetime.fromisoformat(raw["observed_at"].replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("observed_at must include a timezone")

    return Alert(
        alert_id=raw["alert_id"],
        source=raw["source"],
        title=raw["title"],
        severity=severity,
        endpoint=raw["endpoint"],
        observed_at=parsed.astimezone(timezone.utc).isoformat(),
        description=raw["description"],
    )


def build_triage_summary(alert: Alert) -> dict[str, object]:
    """Create a transparent summary; this is not an automated verdict."""
    return {
        "alert": asdict(alert),
        "assessment": {
            "priority": alert.severity,
            "basis": "Source-reported severity; not independently verified.",
            "confidence": "not_assessed",
        },
        "recommended_next_steps": [
            "Review the alert in the source security platform.",
            "Correlate the endpoint and timestamp with related telemetry.",
            "Check asset criticality and relevant change records.",
            "Document supporting evidence and analyst findings.",
        ],
        "response_authorized": False,
        "note": (
            "Synthetic demonstration only. Recommendations require analyst "
            "validation; no containment or remediation action was performed."
        ),
    }


def main() -> None:
    sample = {
        "alert_id": "DEMO-0001",
        "source": "synthetic-cortex-xdr",
        "title": "Unusual process activity",
        "severity": "medium",
        "endpoint": "LAB-WIN-010",
        "observed_at": "2026-12-24T09:30:00Z",
        "description": "Synthetic event for offline demonstration.",
    }
    alert = validate_alert(sample)
    print(json.dumps(build_triage_summary(alert), indent=2))


if __name__ == "__main__":
    main()
