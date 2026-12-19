# Infrastructure Contract — OrderFlow

## Services and Ports

| Component             | Internal port | Host port (optional) | Database               |
|-----------------------|:-------------:|:--------------------:|------------------------|
| api-gateway           | 8080          | 18080                | —                      |
| customer-service      | 8081          | not exposed          | customer_db            |
| product-service       | 8082          | not exposed          | product_db             |
| order-service         | 8083          | not exposed          | order_db               |
| payment-service       | 8084          | not exposed          | payment_db             |
| notification-service  | 8085          | not exposed          | notification_db        |
| auth-service          | 8086          | not exposed          | auth_db (+ Redis)      |
| ai-service (Python)   | 8090          | not exposed          | ai_db (pgvector)       |

Only the API Gateway is exposed to the host. Other services communicate inside
the Docker network (`orderflow-net`).

## PostgreSQL

Seven independent PostgreSQL instances. Host ports are high to avoid conflicts:

| Service              | Host port | Container port | Database        |
|----------------------|:---------:|:--------------:|-----------------|
| customer-service     | 15432     | 5432           | customer_db     |
| product-service      | 15433     | 5432           | product_db      |
| order-service        | 15434     | 5432           | order_db        |
| payment-service      | 15435     | 5432           | payment_db      |
| notification-service | 15436     | 5432           | notification_db |
| auth-service         | 15437     | 5432           | auth_db         |
| ai-service           | 15438     | 5432           | ai_db (pgvector)|

Credentials come from `.env` (never committed). `.env.example` is versioned.
`ai_db` initializes the `vector` extension (pgvector) on startup.

## Redis

- Used by `auth-service` for refresh tokens and token blacklist/revocation.
- Internal: `redis:6379`
- Host (optional debug): `localhost:16379`
- Volume: `redis-data`

## Kafka

- Internal broker: `kafka:9092` (Docker network).
- External host listener (optional debug): `localhost:19092`.
- Topics:
  - `auth.user.registered`
  - `auth.login.succeeded`
  - `auth.login.failed`
  - `customer.created`
  - `customer.updated`
  - `product.created`
  - `product.updated`
  - `order.created`
  - `order.cancelled`
  - `payment.processed`
  - `payment.failed`
  - `prediction.created`
  - `notification.generated`
  - `security.alert`

## Observability

- Prometheus: host `19090` → container `9090`
- Grafana: host `13000` → container `3000`
- ai-service exposes `/health` and `/metrics` (prometheus_client).

## Docker

- Network: `orderflow-net`
- Named volumes per PostgreSQL instance: `customer-db-data`, `product-db-data`,
  `order-db-data`, `payment-db-data`, `notification-db-data`, `auth-db-data`,
  `ai-db-data`.
- Redis volume: `redis-data`.
- Kafka volume: `kafka-data`.
- Prometheus volume: `prometheus-data`.
- Grafana volume: `grafana-data`.

## Environment Variables (.env.example)

- POSTGRES_USER / POSTGRES_PASSWORD
- Per-service DB URLs (AUTH_DB_URL, CUSTOMER_DB_URL, …, AI_DB_URL)
- REDIS_URL
- KAFKA_BOOTSTRAP_SERVERS
- JWT_SECRET
- LLM_PROVIDER, OPENAI_API_KEY (secret), OLLAMA_URL
- NVD_API_KEY (CI only)

## Healthchecks

- PostgreSQL: `pg_isready`
- Redis: `redis-cli ping`
- Kafka: broker readiness check
- Prometheus: HTTP `/-/healthy`
- Grafana: HTTP `/api/health`
- Services (Java): Actuator `/actuator/health`
- ai-service: HTTP `/health`

## Smoke Test

Manual validation documented in
`docs/testing/manual/infrastructure-smoke-test.md`.
