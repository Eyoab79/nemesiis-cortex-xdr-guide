# Cortex XDR Integration Plan

This document describes a safe path for adding Cortex XDR data to the project. It is a design plan, not a claim that a live connector is implemented.

## Intended initial capabilities

- Retrieve alerts and incidents available to the integration account.
- Retrieve relevant endpoint and alert context.
- Normalize vendor fields into a common event schema.
- Preserve tenant, alert, incident, and endpoint identifiers.
- Handle pagination, API errors, rate limits, and timeouts.

## Credential handling

- Store API credentials in environment variables or a secrets manager.
- Never commit API keys, tokens, tenant identifiers containing sensitive information, or customer data.
- Use a dedicated service account with minimum read-only permissions.
- Rotate credentials and document ownership.
- Redact authorization headers and secrets from logs.

Example environment variable names (values intentionally omitted):

    CORTEX_XDR_BASE_URL=
    CORTEX_XDR_API_KEY_ID=
    CORTEX_XDR_API_KEY=

## Adapter interface

A future adapter should expose a small interface:

    from typing import Protocol, Any

    class AlertSource(Protocol):
        def get_alert(self, alert_id: str) -> dict[str, Any]:
            """Return one normalized alert, preserving source identifiers."""
            ...

Keep vendor API details inside the adapter. Agent code should consume validated normalized records, not construct arbitrary API requests.

## Validation checklist

- Confirm API version and authentication requirements against current official vendor documentation.
- Confirm the service account has read-only permissions.
- Validate response schemas and handle missing or unexpected fields.
- Apply pagination and rate-limit handling.
- Add unit tests using sanitized fixtures.
- Verify logs do not contain credentials or sensitive customer data.
- Keep response actions out of the initial connector.

Any future response integration must be a separate component with independent credentials, strict action allowlists, policy validation, and explicit analyst approval.
