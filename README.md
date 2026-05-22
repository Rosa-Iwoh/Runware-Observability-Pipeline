# Runware Platform Observability Pipeline

A end-to-end data engineering portfolio project simulating the core 
data infrastructure of a high-throughput AI media generation platform.

---

## What This Project Does

This project simulates the data backend of an AI inference platform 
similar to Runware. It generates realistic API request logs, ingests 
them into a high-performance analytical database, and visualizes 
platform health metrics on a live dashboard.

---

## Architecture

---

## Stack

| Tool | Purpose |
|------|---------|
| Python + Faker | Simulate AI platform inference logs |
| ClickHouse | High-performance analytical database |
| clickhouse-connect | Python client for ClickHouse |
| Grafana | Live observability dashboard |
| Docker | Run ClickHouse and Grafana locally |

---

## Schema Design

The core table is `inference_logs` inside the `runware` database.

```sql
CREATE TABLE inference_logs (
    request_id String,
    timestamp DateTime,
    model_id String,
    latency_ms UInt32,
    status_code UInt16,
    error_type Nullable(String),
    gpu_load Float32,
    tokens_in UInt32,
    tokens_out UInt32,
    user_id String
)
ENGINE = MergeTree()
ORDER BY timestamp
```

### Why MergeTree?
MergeTree is ClickHouse's most powerful storage engine. It handles 
high-volume inserts efficiently and organizes data in the background 
for fast reads.

### Why ORDER BY timestamp?
Log analysis queries almost always filter by time range. Ordering by 
timestamp means ClickHouse can skip irrelevant data instantly instead 
of scanning every row.

### Why Nullable(String) for error_type?
Most requests succeed so error_type is empty most of the time. 
Nullable allows the column to store NULL without wasting storage 
or causing insert errors.

---

## Dashboard Panels

| Panel | Query Logic |
|-------|------------|
| Requests Over Time | Count logs grouped by minute |
| Average Latency by Model | avg(latency_ms) grouped by model and minute |
| Error Rate % | countIf(status_code != 200) / count() * 100 |
| GPU Load by Model | avg(gpu_load) grouped by model and minute |

---

## How to Run This Project

### Prerequisites
- Python 3.10+
- Docker Desktop

### Steps

1. Clone the repo and create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
pip install faker fastapi uvicorn clickhouse-connect
```

2. Start ClickHouse and Grafana:
```bash
docker run -d --name clickhouse-server -p 8123:8123 -p 9000:9000 \
  -e CLICKHOUSE_PASSWORD=rosa1234 clickhouse/clickhouse-server

docker run -d --name grafana -p 3000:3000 grafana/grafana
```

3. Create the database and table in ClickHouse:
```bash
docker exec -it clickhouse-server clickhouse-client --password rosa1234
```
Then run the SQL in schema.sql

4. Start the pipeline:
```bash
python pipeline.py
```

5. Open Grafana at http://localhost:3000 and import the dashboard.

---

## Key Decisions & Trade-offs

**Why ClickHouse over PostgreSQL?**
PostgreSQL is a transactional database optimised for row-level 
operations. ClickHouse is a columnar analytical database optimised 
for aggregating millions of rows fast. For log analytics, ClickHouse 
wins by orders of magnitude.

**Why batch inserts in future iterations?**
Currently each log is inserted individually. In production, logs 
would be batched (e.g. every 100 records) to reduce network overhead 
and improve throughput significantly.

**What I would add with more time:**
- Kafka for real streaming ingestion
- dbt for transformation layer
- Partitioning by date for even faster time-range queries
- Alerting rules in Grafana for error rate spikes

---

## What This Demonstrates

- Designing analytical schemas for high-volume time-series data
- Building continuous ingestion pipelines in Python
- Running production-grade tools locally with Docker
- Writing SQL for observability and performance analytics
- Connecting data infrastructure to live visualization tooling