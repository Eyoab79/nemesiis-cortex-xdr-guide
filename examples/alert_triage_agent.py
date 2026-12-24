"""Offline, illustrative alert triage example.

Uses synthetic data and the Python standard library only. It does not connect
to Cortex XDR, call external services, or take response actions.
"""
from dataclasses import dataclass
from typing import Any
import json


@dataclass(frozen=True)
class Alert:
    alert_id: str
    source: str
    title: str
    severity: str
    hostname: str
    description: str


SEVERITY_ORDER = {
    "critical": 4,
    "high": 3,
    "medium": 2,
    "low": 1,
    "informational": 0,
}


def normalize_alert(record: dict[str, Any]) -> Alert:
    """Validate and normalize a small alert record."""
    required = ("alert_id", "source", "title", "severity", "hostname", "description")
    missing = [field for field in required if not record.get(field)]
    if missing:
        raise ValueError(f"Missing required alert fields: {', '.join(missing)}")

    severity = str(record["severity"]).strip().lower()
    if severity not in SEVERITY_ORDER:
        raise ValueError(f"Unsupported severity: {severity}")

    return Alert(
        alert_id=str(record["alert_id"]).strip(),
        source=str(record["source"]).strip(),
        title=str(record["title"]).strip(),
        severity=severity,
        hostname=str(record["hostname"]).strip(),
        description=str(record["description"]).strip(),
    )


def build_triage_assessment(alert: Alert) -> dict[str, Any]:
    """Return a transparent recommendation; never execute response actions."""
    priority = (
        "P1" if alert.severity in {"critical", "high"}
        else "P2" if alert.severity == "medium"
        else "P3"
    )
    return {
        "alert_id": alert.alert_id,
        "priority": priority,
        "summary": (
            f"{alert.title} was reported by {alert.source} "
            f"for asset {alert.hostname}."
        ),
        "observed_severity": alert.severity,
        "evidence": [alert.description],
        "recommended_next_steps": [
            "Review the original alert and supporting telemetry.",
            "Validate the affected asset and business context.",
            "Correlate with relevant endpoint, identity, and network events.",
            "Document findings before deciding on a response.",
        ],
        "requires_analyst_review": True,
        "response_action_executed": False,
    }


def main() -> None:
    synthetic_record = {
        "alert_id": "DEMO-001",
        "source": "Example-XDR",
        "title": "Suspicious process behavior",
        "severity": "high",
        "hostname": "workstation-demo",
        "description": "Synthetic example: an endpoint alert requires analyst validation.",
    }
    alert = normalize_alert(synthetic_record)
    print(json.dumps(build_triage_assessment(alert), indent=2))


if __name__ == "__main__":
    main()
