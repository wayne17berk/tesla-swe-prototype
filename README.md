# Tesla SWE Prototype

Real-time vehicle telemetry processing and fleet optimization system.

## Features
- Real-time CAN bus data processing
- Battery state estimation and prediction
- Fleet-wide performance analytics
- Anomaly detection for predictive maintenance

## Tech Stack
- Python 3.11+
- FastAPI for REST endpoints
- Redis for real-time data streaming
- PostgreSQL for telemetry storage
- Docker for containerization

## Quick Start
```bash
docker-compose up -d
python src/main.py
```

## Architecture
- `src/telemetry/` - CAN bus data ingestion
- `src/battery/` - Battery health algorithms
- `src/fleet/` - Fleet optimization engine
- `src/api/` - REST API endpoints
