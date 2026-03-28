# MLOps Batch Job

## Description
Simple MLOps-style batch pipeline:
- Config-driven execution
- Rolling mean signal generation
- Structured metrics + logging
- Dockerized for reproducibility

## Local Run
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log

## Docker
docker build -t mlops-task .
docker run --rm mlops-task

## Sample Output
{
  "version": "v1",
  "rows_processed": 10000,
  "metric": "signal_rate",
  "value": 0.4989,
  "latency_ms": 132,
  "seed": 42,
  "status": "success"
}