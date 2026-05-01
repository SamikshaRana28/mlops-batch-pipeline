# MLOps Batch Pipeline Task

# Overview
This project implements a minimal MLOps-style batch processing pipeline for trading signal generation.

It demonstrates:
1. Reproducibility using config + seed
2. Observability via structured logging and metrics
3. Deployment readiness using Docker
---

# Functionality

The pipeline:
1. Loads configuration from YAML
2. Reads OHLCV dataset (CSV)
3. Computes rolling mean on `close` price
4. Generates binary trading signal:
   - 1 → close > rolling mean
   - 0 → otherwise
5. Outputs:
   - `metrics.json` (machine-readable)
   - `run.log` (detailed logs)

---

# Project Structure
mlops-task/
│
├── config.yaml
├── data.csv
├── Dockerfile
├── metrics.json
├── README.md
├── requirements.txt
├── run.log
├── run.py

---

# Run Locally
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log

---

# Run with Docker
docker build -t mlops-task .
docker run --rm mlops-task

---

# Sample Output
{
"version": "v1",
"rows_processed": 9996,
"metric": "signal_rate",
"value": 0.4991,
"latency_ms": 127,
"seed": 42,
"status": "success"
}

---

# Logging

Logs include:
- Job start and end  
- Config validation  
- Data loading  
- Processing steps  
- Metrics summary  
- Errors (if any)  

---

# Error Handling

Handled scenarios:
- Missing input file  
- Invalid CSV format  
- Missing `close` column  
- Empty dataset  
- Invalid config  

---

# Tech Stack

- Python  
- Pandas  
- NumPy  
- YAML  
- Docker  