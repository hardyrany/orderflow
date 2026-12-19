# Technical Contract — customer-service

## Responsibility

Owns customer identity and authentication. Issues JWTs. Manages customer
registration, login, profile and password changes. First service in the
construction order (Phase 8).

## Bounded Context

- Customers and credentials
- Authentication (BCrypt) and JWT issuance
- Roles (RBAC) and customer ownership

## Domain Scope (initial)

- Customer: id (UUID), email, passwordHash, roles, mustChangePassword,
  createdAt, updatedAt
- Role: CUSTOMER, ADMIN

## API Scope (/api/v1)

- POST /auth/register — customer registration
- POST /auth/login — BCrypt verify + JWT
- GET /customers/me — current customer profile
- POST /customers/change-password — always targets token user
- Admin bootstrap (ADMIN_EMAIL / ADMIN_PASSWORD via env vars,
  mustChangePassword=true)

## Persistence

- Database: customer_db (PostgreSQL, host port 15432)
- Flyway migrations
- Tables: customers, customer_roles (or roles column)
- Bootstrap admin seeded via migration/config using env vars

## Messaging

- No Kafka events in the initial scope.
- Kafka dependencies are included in the baseline POM for future event
  publishing/consumption (spring-boot-starter-kafka and its test starter).

## Security

- JWT issued by this service (`iss=orderflow`, sub=customerId, roles, iat, exp)
- Password hashing with BCrypt
- RBAC via @PreAuthorize
- Ownership checks for /customers/me and change-password
- JWT secret via environment variable

## Observability

- Spring Boot Actuator
- health, metrics
- Micrometer Prometheus endpoint

## Maven Dependencies

- Spring Boot Web MVC
- Validation
- Actuator
- DevTools (runtime, optional)
- Spring Dotenv (springboot4-dotenv + spring-dotenv-bom)
- SpringDoc OpenAPI 3.1.1
- Data JPA + PostgreSQL driver
- Flyway + Flyway PostgreSQL
- Spring Security
- OAuth2 Resource Server
- `JJWT` 0.12.6 (api, impl, jackson)
- Kafka (spring-boot-starter-kafka)
- Micrometer Prometheus
- Tests: Boot 4 test starters (actuator, data-jpa, flyway, validation,
  `webmvc`, kafka), spring-boot-testcontainers, testcontainers-postgresql,
  testcontainers-junit-jupiter
- Build: OWASP Dependency-Check 13.0.0 (+ suppression file)

## Ports and Profiles

- Internal port 8081
- Profiles: application.yml, -dev, -test, -docker

## Definition of Ready

- [x] responsibility and bounded context
- [x] initial domain and data model
- [x] endpoints (/api/v1)
- [x] Flyway migrations planned
- [x] Maven dependencies and compatible versions
- [x] port and database
- [x] communication (HTTP only; Kafka dependencies in baseline)
- [x] security (JWT issuer, RBAC, ownership)
- [x] observability
- [x] Docker baseline
- [x] test strategy
