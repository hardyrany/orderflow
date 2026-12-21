# Technical Contract — product-service

## Responsibility

Owns the product catalog and stock. Validates JWT issued by auth-service.
Exposes product read endpoints and a stock-check endpoint consumed by
order-service. Publishes product.* events. Does NOT issue JWT or manage
credentials/Redis.

## Bounded Context

- Product catalog
- Stock management

## Domain Scope (initial)

- Product: id (UUID), name, description, price, stockQuantity, category,
  createdAt, updatedAt

## API Scope (/api/v1)

- POST   /products                  — create product (ADMIN)
- GET    /products                  — list products (pagination + filters)
- GET    /products/{id}             — product detail
- PUT    /products/{id}             — update product (ADMIN)
- GET    /products/{id}/stock       — stock check (consumed by order-service)
- PATCH  /products/{id}/stock       — adjust stock (ADMIN / service)

## Persistence

- Database: product_db (PostgreSQL, host port 15433)
- Flyway migrations
- Tables: products

## Messaging

Publishes (Kafka, envelope ADR-005):

- product.created
- product.updated

## Security

- Validates JWT issued by auth-service (OAuth2 Resource Server)
- RBAC via @PreAuthorize (ADMIN write; CUSTOMER/ADMIN read)
- Ownership not applicable (catalog is shared)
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
- Note: JJWT not required (token validation delegated to auth-service)

## Ports and Profiles

- Internal port 8082
- Profiles: application.yml, application-dev.yml, application-test.yml,
  application-docker.yml

## Definition of Ready

[x] responsibility and bounded context
[x] initial domain and data model
[x] endpoints (/api/v1)
[x] Flyway migrations planned
[x] dependencies and compatible versions
[x] port and database (product_db)
[x] communication (HTTP + Kafka product.*)
[x] security (JWT validation, RBAC)
[x] observability
[x] Docker baseline
[x] test strategy
