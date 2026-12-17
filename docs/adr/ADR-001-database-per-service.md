# ADR-001 — Database per Service

## Status

Accepted

## Context

OrderFlow is composed of 6 components: `customer-service`, `product-service`,
`order-service`, `payment-service`, `notification-service` and `api-gateway`.
Each service represents a separate bounded context and must evolve
independently. Shared JPA entities and direct access to another service's
database are not allowed.

## Decision

Each business service has its own PostgreSQL instance:

- `customer-service` → `customer_db`
- `product-service` → `product_db`
- `order-service` → `order_db`
- `payment-service` → `payment_db`
- `notification-service` → `notification_db`

The `api-gateway` has no database of its own.

Rules:

- Each service accesses only its own database.
- No direct access to another service's database.
- Inter-service communication only via HTTP (synchronous) or Kafka (asynchronous).
- Each service manages its own migrations with Flyway.
- No distributed transactions; consistency is eventual.

## Consequences

### Positive

- Isolation between bounded contexts.
- Independent evolution and deployment per service.
- No coupling through a shared schema.

### Negative / Trade-offs

- Eventual consistency instead of transactional consistency.
- Need for Transactional Outbox for reliable event publishing.
- Operation of 5 PostgreSQL instances in Docker Compose.
- Cross-service queries require HTTP calls or local projections.
