HEAD
# atlas-shop-data-platform
A practice project to simulate building a real-world data engineering platform for an e-commerce company, **Atlas Shop**.

# Atlas Shop — Data Platform

This repo simulates building a production-like data platform for an e-commerce company, **Atlas Shop**.

## Tracks
1) Batch ETL (CSV → Parquet)  
2) Warehouse & Modeling (staging → facts/dims → marts)  
3) Streaming (events to bronze/silver, sessionization)  
4) Orchestration & Observability (Airflow, gates, alerts)  
5) Serving APIs (FastAPI)  
6) Reporting & Dashboards (SQL, Streamlit, scheduled exports)

## Week 1 — Tickets
- **CSV → Parquet ETL (Level 1)**  
  Input: `data/raw/orders_YYYY-MM-DD.csv`  
  Output: `data/bronze/orders/dt=YYYY-MM-DD/part-000.parquet`  
  Requirements: idempotent overwrite of the partition, typed columns, JSON logs of row counts.

- **ETL Test (Level 1)**  
  Assert the partition exists, required columns present, row count > 0.

## Dataset
Place provided files:
- `data/reference/customers.csv`, `products.csv`  
- Daily orders in `data/raw/` (start with `orders_2025-10-03.csv`)

## Quickstart
```bash
# create venv
python3 -m venv .venv && . .venv/bin/activate
pip install pandas pyarrow

# run your ETL (you implement it in ingest/)
python ingest/day1_csv_to_parquet.py 2025-10-03

# run your tests (you implement them in tests/)
pytest -q
459dd35 (scaffold Atlas Shop data platform and place dataset)
