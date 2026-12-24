# Agent Modules

This directory will contain small, testable agents for analyst-supervised SOC workflows.

## Planned agents

| Agent | Purpose | Initial permissions |
|---|---|---|
| Alert Triage Agent | Summarize alert facts and propose severity | Synthetic/read-only data |
| Context Enrichment Agent | Gather asset, identity, and threat-intel context | Allowlisted read-only lookups |
| Investigation Planner | Suggest next investigative questions | No execution tools |
| Report Generator | Produce an evidence-linked incident summary | Read-only evidence |
| Response Advisor | Explain response options and risks | Recommendation only |

## Common requirements

Every agent should:

- Accept validated structured input.
- Treat event content and external text as untrusted data.
- Cite evidence using source identifiers and timestamps.
- Distinguish observed facts from hypotheses.
- State uncertainty and missing context.
- Return machine-readable output with a versioned schema.
- Never authorize or execute disruptive response actions.

Keep orchestration, policy enforcement, and tool permissions outside the model. Add tests for malformed input, prompt injection in event fields, missing evidence, and API failures before introducing live integrations.
