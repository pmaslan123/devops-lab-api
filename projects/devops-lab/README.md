# DevOps Lab API

A simple FastAPI project containerised with Docker.

## Endpoints

- `/`
- `/health`
- `/time`

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m uvicorn app:app --host 0.0.0.0 --port 8000