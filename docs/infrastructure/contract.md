# Infrastructure Contract — OrderFlow

## Services and Ports

| Component            | Internal port | Host port (optional) | Database          |
|----------------------|:-------------:|:--------------------:|-------------------|
| api-gateway          | 8080          | 18080                | —                 |
| customer-service     | 8081          | not exposed          | customer_db       |
| product-service      | 8082          | not exposed          | product_db        |
| order-service        | 8083          | not exposed          | order_db          |
| payment-service      | 8084          | not exposed          | payment_db        |
| notification-service | 8085          | not exposed          | notification_db   |

Only the API Gateway is exposed to the host. Other services are reachable
only inside the Docker network (`orderflow-net`).

## PostgreSQL

Five independent PostgreSQL instances. Host ports are high to avoid conflicts:

| Service              | Host port | Container port | Database        |
|----------------------|:---------:|:--------------:|-----------------|
| customer-service     | 15432     | 5432           | customer_db     |
| product-service      | 15433     | 5432           | product_db      |
| order-service        | 15434     | 5432           | order_db        |
| payment-service      | 15435     | 5432           | payment_db      |
| notification-service | 15436     | 5432           | notification_db |

Credentials come from `.env` (never committed). `.env.example` is versioned.

## Kafka

- Internal broker: `kafka:9092` (Docker network).
- External host listener (optional debug): `localhost:19092`.
- Topics:
  - `order.created`
  - `payment.processed`

## Observability

- Prometheus: host `19090` → container `9090`
- Grafana: host `13000` → container `3000`

## Docker

- Network: `orderflow-net`
- Named volumes per PostgreSQL instance: `customer-db-data`, `product-db-data`,
  `order-db-data`, `payment-db-data`, `notification-db-data`.
- Kafka volume: `kafka-data`.
- Prometheus volume: `prometheus-data`.
- Grafana volume: `grafana-data`.

## Environment Variables (.env.example)

- POSTGRES_USER / POSTGRES_PASSWORD
- Per-service DB URLs
- KAFKA_BOOTSTRAP_SERVERS
- JWT_SECRET
- NVD_API_KEY (CI only)

## Healthchecks

- PostgreSQL: `pg_isready`
- Kafka: broker readiness check
- Prometheus: HTTP `/-/healthy`
- Grafana: HTTP `/api/health`
- Services: Actuator `/actuator/health`

## Smoke Test

Manual validation documented in
`docs/testing/manual/infrastructure-smoke-test.md`.
