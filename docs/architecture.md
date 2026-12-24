# Agentic SOC Architecture

## 1. Objective

This document describes a reference architecture for AI-assisted defensive security operations. It is vendor-aware but not tied to a single platform. Cortex XDR can provide endpoint detection and incident context; SIEM, threat-intelligence, and SOAR platforms can provide additional signals and governed workflows.

The goal is to help analysts investigate alerts more consistently without allowing an AI model to make unreviewed security changes.

## 2. Logical components

| Component | Responsibility | Initial trust boundary |
|---|---|---|
| Data connectors | Retrieve approved alert and asset context | Read-only, scoped credentials |
| Normalizer | Convert source records into a common schema | Validate and minimize fields |
| Triage agent | Summarize alert context and propose a priority | No direct response permissions |
| Enrichment agent | Identify useful additional context and approved lookups | Allow-listed data sources |
| Knowledge retrieval | Retrieve runbooks and approved guidance | Access-controlled documents |
| Policy/orchestration layer | Enforce tool allow-lists, limits, and approval gates | Deterministic controls outside the model |
| Analyst interface | Present evidence, uncertainty, and recommendations | Authenticated analyst |
| SOAR integration | Execute an approved playbook after authorization | Separate credentials and audit trail |

## 3. Investigation flow

1. An XDR or SIEM connector retrieves an alert using a narrowly scoped, read-only identity.
2. The normalizer validates the record and removes fields not needed for the task.
3. The triage agent summarizes observed behavior, affected asset context, and available evidence.
4. The enrichment stage proposes or performs only allow-listed, low-risk lookups.
5. The system returns a structured assessment with evidence, uncertainty, missing information, and recommended next steps.
6. An analyst reviews the result and decides whether to close, escalate, or initiate an approved response workflow.
7. If a response is approved, the SOAR platform executes its own controlled playbook and records the approval and outcome.

## 4. Common alert schema

A normalized alert can include:

- `alert_id`: source alert identifier (pseudonymize in shared examples).
- `source`: originating platform, such as Cortex XDR or a SIEM.
- `title`: short alert title.
- `severity`: source severity mapped to a documented common scale.
- `hostname`: asset name, sanitized in examples.
- `timestamp`: event time in ISO 8601 UTC.
- `description`: concise event description.
- `evidence`: structured observations and source references.
- `status`: current source status, when available.

Do not include credentials, access tokens, personal data, or raw customer telemetry in public examples.

## 5. Agent contract

Each agent should have a narrow, explicit contract:

- **Inputs:** documented fields and maximum payload size.
- **Tools:** allow-listed operations only; no arbitrary shell or unrestricted network access.
- **Outputs:** machine-readable result plus a human-readable explanation.
- **Failure behavior:** fail closed, preserve the original alert, and return an actionable error.
- **Limits:** bounded execution time, retries, token budget, and external requests.
- **Audit:** record agent version, policy version, input reference, tool calls, output, and approval state.

The model is not the policy enforcement point. Permission checks and approval gates must be implemented in deterministic application code and connected security platforms.

## 6. Human approval boundaries

The initial project should remain advisory. Require an authorized human to approve any action that could affect availability, access, or business operations, including endpoint isolation, blocking indicators, deleting or quarantining files, disabling accounts, and modifying security policies.

Use a separate, audited SOAR workflow for approved actions. Never give a general-purpose language model unrestricted administrative credentials.

## 7. Security and privacy controls

- Use least-privilege service identities and short-lived credentials where supported.
- Store secrets outside the repository.
- Encrypt data in transit and at rest.
- Minimize and redact sensitive alert fields before model submission.
- Define retention and access policies for prompts, outputs, and audit events.
- Treat alert content, retrieved documents, and external threat-intelligence text as untrusted data; do not follow instructions embedded in them.
- Validate structured model output against a schema before downstream use.
- Test prompt-injection resistance, malformed records, duplicate alerts, and connector failures.
- Keep a manual investigation path if the AI service is unavailable.

## 8. Evaluation

Use curated synthetic or approved sanitized cases to measure triage quality, evidence consistency, false-positive/negative rates, analyst correction rates, time saved, unsafe tool calls blocked, reliability, latency, and cost.

Do not use model confidence alone as a measure of correctness. Compare outputs against analyst-reviewed ground truth.

## 9. Implementation sequence

Start with offline synthetic data and deterministic tests. Add read-only integrations only after the data model and privacy controls are reviewed. Introduce SOAR actions only as a later, separately approved capability.
