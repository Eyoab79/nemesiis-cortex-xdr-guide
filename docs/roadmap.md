# Development Roadmap

This roadmap describes proposed work; it is not a claim that these capabilities are already implemented.

## Phase 1 — Documentation and safe foundations

- [x] Define project scope and defensive-use principles.
- [x] Document a human-supervised Agentic SOC reference architecture.
- [x] Add a local synthetic alert-triage example.
- [ ] Add unit tests and sample fixtures.
- [ ] Add contribution and security-reporting guidance.

## Phase 2 — Structured analyst assistance

- [ ] Define versioned alert and investigation JSON schemas.
- [ ] Add evidence-linked alert summaries.
- [ ] Add analyst-editable investigation notes.
- [ ] Add a small evaluation dataset using synthetic alerts.
- [ ] Measure factual accuracy and analyst correction rates.

## Phase 3 — Read-only integrations

- [ ] Design a connector interface for XDR and SIEM sources.
- [ ] Add configuration validation and secret-management guidance.
- [ ] Implement a read-only integration example against a documented API.
- [ ] Add rate limiting, retries, pagination, and audit logging.
- [ ] Document data minimization and tenant isolation.

## Phase 4 — SOAR-assisted workflows

- [ ] Map recommendations to documented SOAR playbooks.
- [ ] Add explicit analyst approval and authorization checks.
- [ ] Record approvals, execution IDs, and outcomes.
- [ ] Test duplicate requests, timeouts, and rollback procedures.
- [ ] Keep high-impact response actions disabled by default.

## Phase 5 — Community and quality

- [ ] Add CI for linting and tests.
- [ ] Publish setup and deployment guides.
- [ ] Add architecture decision records.
- [ ] Welcome external issues and pull requests.
- [ ] Publish release notes for meaningful milestones.

## Contribution priorities

Good first contributions include documentation fixes, synthetic alert fixtures, schema validation, unit tests, and vendor-neutral connector interfaces. Never submit customer data, secrets, or unredacted incident artifacts.
