# customer-service

OrderFlow Customer Service (Java 21 / Spring Boot).

## Responsibility

Owns customer profile and personal data. Validates JWT issued by auth-service.
Enforces ownership and publishes customer.* events.

## Ports

- Internal: 8081
- Database: customer_db (host 15432)

## API (/api/v1)

- GET  /customers/me
- PUT  /customers/me
- GET  /customers/{id} (ADMIN)
- DELETE /customers/me

## Events (Kafka)

- Publishes: customer.created, customer.updated

## Run

./mvnw spring-boot:run -Dspring-boot.run.profiles=dev

## Tests

./mvnw test -Dspring.profiles.active=test

## Docker

docker build -t orderflow/customer-service .
