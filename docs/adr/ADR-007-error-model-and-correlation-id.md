# ADR-007 — Error Model and Correlation ID

## Status

Accepted

## Context

Services expose HTTP APIs and exchange Kafka events. Errors must be consistent
across services, and distributed operations must be traceable end to end.

## Decision

Standardize error responses via a transversal mechanism (`@ControllerAdvice`)
per service:

| Scenario              | Status |
|-----------------------|:------:|
| Validation            | 400    |
| Unauthenticated       | 401    |
| Forbidden / ownership | 403    |
| Not found             | 404    |
| Conflict              | 409    |
| Business rule         | 422    |
| Unexpected error      | 500    |

Propagate a correlation/request ID across:

- HTTP headers
- logs (MDC)
- Kafka headers

The correlation ID is generated at the gateway (or first entry point) and
propagated through the entire flow: Client → Gateway → Service → Kafka →
Consumer.

## Consequences

### Positive

- Consistent error contract across services.
- End-to-end traceability of distributed operations.
- Easier debugging and log correlation.

### Negative / Trade-offs

- Every service must implement the advice and correlation filter.
- Logs and Kafka producers/consumers must propagate the header consistently.
