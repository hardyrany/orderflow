# Technical Contract — api-gateway

## Responsibility

Single entry point for OrderFlow. Routes requests to internal services,
validates JWT issued by auth-service, propagates correlation-id and exposes
aggregated Swagger. Has NO database, NO JPA, NO Flyway and NO Redis.

## Bounded Context

- Edge routing
- Authentication enforcement at the edge
- Correlation-id propagation

## Routing Scope (/api/v1)

- /api/v1/auth/**          → auth-service (8086)
- /api/v1/customers/**     → customer-service (8081)
- /api/v1/products/**      → product-service (8082)
- /api/v1/orders/**        → order-service (8083)
- /api/v1/payments/**      → payment-service (8084)
- /api/v1/notifications/** → notification-service (8085)
- /api/v1/ai/**            → ai-service (8090)

## Security

- Validates JWT issued by auth-service (OAuth2 Resource Server)
- Public routes: /api/v1/auth/register, /api/v1/auth/login
- All other routes require a valid JWT
- RBAC enforced in downstream services; gateway enforces authentication
- JWT secret via environment variable

## Cross-cutting

- Correlation-id generated/forwarded in HTTP header and logs (MDC)
- Aggregated Swagger/OpenAPI at /swagger-ui.html
- Actuator health and Prometheus metrics

## Infrastructure

- Internal port 8080; host port 18080
- No database, no Kafka producer/consumer
- Depends on auth-service for JWKS/secret and on all services for routing

## Maven Dependencies

- Spring Cloud Gateway (compatible with Spring Boot 4.1.4, Spring Cloud 2025.1.3)
- Actuator
- Spring Security
- OAuth2 Resource Server
- Micrometer Prometheus
- Spring Dotenv
- SpringDoc (aggregated UI)
- Tests: Boot 4 webmvc test / gateway test, Testcontainers core, JUnit Jupiter
- Build: OWASP Dependency-Check (+ suppression file)
- Explicitly NOT included: JPA, PostgreSQL, Flyway, Redis, Kafka, Testcontainers PostgreSQL/Kafka

## Ports and Profiles

- Internal port 8080
- Profiles: application.yml, application-dev.yml, application-test.yml,
  application-docker.yml

## Definition of Ready

[x] responsibility and bounded context
[x] routing scope for all services
[x] no database required
[x] dependencies and compatible versions (Spring Cloud 2025.1.3)
[x] port (8080/18080)
[x] security (JWT validation at the edge)
[x] correlation-id propagation
[x] observability
[x] Docker baseline
[x] test strategy
