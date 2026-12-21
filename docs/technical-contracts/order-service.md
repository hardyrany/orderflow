# Technical Contract — order-service

## Responsibility

Owns orders. Validates JWT issued by auth-service. Consumes product stock via
HTTP (ProductClient). Enforces ownership. Publishes order.* events and
manages order lifecycle (including delivery). Does NOT issue JWT or manage
credentials/Redis.

## Bounded Context

- Order lifecycle
- Ownership checks
- Order events

## Domain Scope (initial)

- Order: id (UUID), customerId, items (OrderItem[]), total, status, createdAt,
  updatedAt
- OrderItem: productId, quantity, unitPrice
- OrderStatus: PENDING, PAID, SHIPPED, DELIVERED, CANCELLED

## API Scope (/api/v1)

- POST   /orders                  — create order (JWT; ProductClient stock check)
- GET    /orders                  — list (ownership)
- GET    /orders/{id}             — detail (ownership)
- PATCH  /orders/{id}/cancel      — cancel (business rule; PENDING only)
- PATCH  /orders/{id}/status      — update status (ADMIN/service)
- PATCH  /orders/{id}/deliver     — mark as DELIVERED (ADMIN/service)

Status transitions:

- PENDING → PAID (after payment.processed)
- PENDING → CANCELLED
- PAID → SHIPPED
- SHIPPED → DELIVERED
- CANCELLED and DELIVERED are terminal

## Persistence

- Database: order_db (PostgreSQL, host port 15434)
- Flyway migrations
- Tables: orders, order_items

## Messaging

Publishes (Kafka, envelope ADR-005):

- order.created
- order.cancelled
- order.status.changed
Consumes (optional, later):
- payment.processed (to move PENDING → PAID)
- prediction.created (from ai-service)

## Security

- Validates JWT issued by auth-service (OAuth2 Resource Server)
- RBAC via @PreAuthorize (ADMIN/service for status/deliver)
- Ownership validated separately (customer only sees own orders)
- JWT secret via environment variable

## HTTP Client

- ProductClient → GET /api/v1/products/{id}/stock (product-service)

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

- Internal port 8083
- Profiles: application.yml, application-dev.yml, application-test.yml,
  application-docker.yml

## Definition of Ready

[x] responsibility and bounded context
[x] initial domain and data model
[x] endpoints (/api/v1) including status and deliver
[x] Flyway migrations planned
[x] dependencies and compatible versions
[x] port and database (order_db)
[x] communication (HTTP ProductClient + Kafka order.*)
[x] security (JWT validation, RBAC, ownership)
[x] observability
[x] Docker baseline
[x] test strategy
