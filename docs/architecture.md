# Agentic SOC Reference Architecture

## Objective

Define a modular, analyst-supervised architecture for AI-assisted alert triage and investigation. The design prioritizes explainability, bounded tool access, and controlled response.

## Logical components

| Component | Responsibility | Recommended boundary |
|---|---|---|
| Telemetry adapters | Read alerts and endpoint context from XDR/SIEM sources | Read-only credentials |
| Normalizer | Convert vendor events into a common schema | Validate source identifiers |
| Evidence store | Hold event facts and enrichment results | Access control, retention, encryption |
| Triage agent | Summarize evidence and propose investigation steps | No response permissions |
| Enrichment tools | Query asset, identity, and threat-intel context | Allowlisted APIs and rate limits |
| Policy engine | Check confidence, severity, and authorization | Deterministic rules outside the LLM |
| Analyst interface | Present evidence and recommendations | Explicit approval |
| SOAR adapter | Submit approved actions | Separate credentials and approval checks |
| Audit service | Record decisions and tool activity | Protected retention |

## Investigation lifecycle

1. Ingest an alert and preserve its source ID and timestamp.
2. Validate the event schema and normalize fields.
3. Retrieve permitted asset, identity, and related-alert context.
4. Ask the agent to summarize collected evidence and identify missing information.
5. Validate proposed conclusions against deterministic rules and source evidence.
6. Present recommendations, confidence rationale, and supporting evidence to an analyst.
7. Require authorized approval before disruptive response.
8. Execute only the approved action through a constrained SOAR/API integration.
9. Record approval, action result, and analyst feedback.

## Agent output contract

Agents should return structured output:

- summary: concise description of the alert.
- severity_assessment: proposed severity and rationale.
- evidence: source-backed observations.
- unknowns: information that could not be verified.
- recommended_next_steps: non-destructive investigation steps.
- response_recommendation: optional proposal, never an execution command.
- confidence: estimate with explanation.

Treat alert descriptions, command lines, filenames, URLs, and other event fields as untrusted input. They may contain prompt-injection attempts. Event content must not modify system policy, reveal secrets, or authorize tool execution.

## Safety and governance

- Keep model reasoning separate from authorization decisions.
- Use read-only integrations for investigation wherever possible.
- Enforce tool allowlists, schema validation, timeouts, and rate limits.
- Do not expose unrestricted shell or endpoint command execution to an agent.
- Require human approval for endpoint isolation, account disablement, blocking, deletion, or other disruptive changes.
- Use idempotency keys and change records for approved actions.
- Redact secrets and minimize customer data.
- Test with synthetic telemetry and mock APIs before production use.

## Deployment progression

**Stage 1 — Offline lab:** synthetic events, deterministic triage, unit tests.

**Stage 2 — Read-only integrations:** retrieve alerts and enrichment context from a test tenant.

**Stage 3 — Analyst copilot:** evidence-backed summaries and recommendations with analyst feedback.

**Stage 4 — Controlled SOAR handoff:** approved, narrowly scoped actions with audit records.

Do not skip stages or enable autonomous response simply because an agent can call a tool.
