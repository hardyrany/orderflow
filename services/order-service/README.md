# order-service

OrderFlow Order Service (Java 21 / Spring Boot).

## Responsibility

Owns orders and their lifecycle. Validates JWT issued by auth-service.
Checks product stock via HTTP (ProductClient), enforces ownership and
publishes order.* events.

## Ports

- Internal: 8083
- Database: order_db (host 15434)

## API (/api/v1)

- POST   /orders
- GET    /orders
- GET    /orders/{id}
- PATCH  /orders/{id}/cancel
- PATCH  /orders/{id}/status (ADMIN/service)
- PATCH  /orders/{id}/deliver (ADMIN/service)

## Events (Kafka)

- Publishes: order.created, order.cancelled, order.status.changed

## Run

./mvnw spring-boot:run -Dspring-boot.run.profiles=dev

## Tests

./mvnw test -Dspring.profiles.active=test

## Docker

docker build -t orderflow/order-service .
