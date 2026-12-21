# Technical Contract — payment-service

## Responsibility

Owns payments. Consumes `order.created` from Kafka (idempotent by eventId),
processes payment and publishes `payment.processed` / `payment.failed`.
Validates JWT issued by auth-service. Enforces ownership. Does NOT issue JWT
or manage credentials/Redis.

## Bounded Context

- Payment processing
- Payment status
- Payment events

## Domain Scope (initial)

- Payment: id (UUID), orderId, customerId, amount, status, createdAt, updatedAt
- PaymentStatus: PENDING, PROCESSED, FAILED, REFUNDED

## API Scope (/api/v1)

- GET  /payments                  — list (ownership: customer sees own)
- GET  /payments/{id}             — detail (ownership)
- GET  /payments/order/{orderId}  — payment by order (ownership)
- POST /payments/{id}/refund      — refund payment (ADMIN)

## Persistence

- Database: payment_db (PostgreSQL, host port 15435)
- Flyway migrations
- Tables: payments, processed_events (idempotency by eventId)

## Messaging

Consumes (Kafka, envelope ADR-005, idempotent by eventId):

- order.created
Publishes (Kafka, envelope ADR-005):
- payment.processed
- payment.failed

## Security

- Validates JWT issued by auth-service (OAuth2 Resource Server)
- RBAC via @PreAuthorize (ADMIN for refund)
- Ownership validated separately
- JWT secret via environment variable

## Observability

- Spring Boot Actuator
- health, metrics
- Micrometer Prometheus endpoint

## Maven Dependencies

- Spring Boot Web MVC, Validation, Actuator, DevTools, Dotenv
- SpringDoc OpenAPI 3.2.1
- Data JPA + PostgreSQL driver
- Flyway + Flyway PostgreSQL
- Spring Security
- OAuth2 Resource Server
- Kafka
- Micrometer Prometheus
- Tests: Boot 4 test starters, Testcontainers (core, PostgreSQL, Kafka,
  JUnit Jupiter)
- Build: OWASP Dependency-Check (+ suppression file)
- Note: JJWT not required

## Ports and Profiles

- Internal port 8084
- Profiles: application.yml, application-dev.yml, application-test.yml,
  application-docker.yml

## Definition of Ready

[x] responsibility and bounded context
[x] initial domain and data model
[x] endpoints (/api/v1)
[x] Flyway migrations planned
[x] dependencies and compatible versions
[x] port and database (payment_db)
[x] communication (Kafka consume order.created + publish payment.*)
[x] security (JWT validation, RBAC, ownership)
[x] observability
[x] Docker baseline
[x] test strategy
