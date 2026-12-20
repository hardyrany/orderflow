# Technical Contract — auth-service

## Responsibility

Owns authentication and authorization. Registers credentials, authenticates
users (BCrypt), issues JWTs, manages refresh tokens and token revocation via
Redis, and enforces RBAC roles. Publishes auth.* events. First service in the
construction order.

## Bounded Context

- Credentials and identities
- Authentication (BCrypt) and JWT issuance
- Refresh tokens and revocation (Redis)
- Roles (RBAC) and admin bootstrap

## Domain Scope (initial)

- AuthUser: id (UUID), email, passwordHash, roles, mustChangePassword,
  createdAt, updatedAt
- RefreshToken / revocation state in Redis
- Roles: CUSTOMER, ADMIN

## API Scope (/api/v1)

- POST /auth/register
- POST /auth/login — BCrypt verify + JWT (+ refresh)
- POST /auth/refresh
- POST /auth/logout — revoke refresh/token (Redis blacklist)
- GET /auth/me
- POST /auth/change-password — always targets token user
- Admin bootstrap (ADMIN_EMAIL / ADMIN_PASSWORD via env vars,
  mustChangePassword=true)

## Persistence

- Database: auth_db (PostgreSQL, host port 15437)
- Flyway migrations
- Tables: auth_users, auth_user_roles (or roles column)
- Redis (redis:6379, host 16379): refresh tokens, blacklist/revocation,
  rate limiting

## Messaging

Publishes (Kafka, envelope ADR-005):

- auth.user.registered
- auth.login.succeeded
- auth.login.failed
Kafka dependencies included in the baseline POM.

## Security

- Issues JWT: sub=userId/customerId, roles, iss=orderflow, iat, exp
- Password hashing with BCrypt
- Refresh tokens stored/rotated in Redis; logout revokes
- RBAC via @PreAuthorize
- JWT secret via environment variable
- Other services validate the JWT (OAuth2 Resource Server)

## Observability

- Spring Boot Actuator
- health, metrics
- Micrometer Prometheus endpoint

## Maven Dependencies

- Spring Boot Web MVC
- Validation
- Actuator
- DevTools (runtime, optional)
- Spring Dotenv
- SpringDoc OpenAPI
- Data JPA + PostgreSQL driver
- Flyway + Flyway PostgreSQL
- Spring Security
- JJWT (api, impl, jackson)
- Spring Data Redis
- Kafka (spring-boot-starter-kafka)
- Micrometer Prometheus
- Tests: Boot test starters (actuator, data-jpa, flyway, validation, webmvc,
  kafka, redis if available), Testcontainers (PostgreSQL, Kafka, JUnit Jupiter)
- Build: OWASP Dependency-Check (+ suppression file)

## Ports and Profiles

- Internal port 8086
- Profiles: application.yml, application-dev.yml, application-test.yml,
  application-docker.yml

## Definition of Ready

[x] responsibility and bounded context
[x] initial domain and data model
[x] endpoints (/api/v1)
[x] Flyway migrations planned
[x] dependencies and compatible versions
[x] port and database (auth_db) + Redis
[x] communication (HTTP + Kafka auth.*)
[x] security (JWT issuer, RBAC, refresh/revocation)
[x] observability
[x] Docker baseline
[x] test strategy
