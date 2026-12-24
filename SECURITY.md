# Security Policy

## Scope

This repository contains educational documentation and reference examples for defensive cybersecurity operations. The initial Python example uses synthetic data and does not connect to production systems.

## Reporting a vulnerability

Do not publish credentials, customer data, personal information, or sensitive incident details in a public issue. Contact the repository maintainer privately through the security reporting options available on GitHub.

Include a concise description, affected path or component, impact, and safe reproduction details. Allow time for investigation and remediation before public disclosure.

## Safe use

- Use synthetic or properly sanitized telemetry in examples and tests.
- Do not commit secrets, tokens, private keys, or customer information.
- Use least-privilege service accounts for integrations.
- Keep integrations read-only until behavior has been reviewed.
- Require explicit human approval for disruptive response actions.
- Follow applicable laws, vendor terms, and organizational security policies.
