from datetime import datetime, UTC
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "message": "Hello from your DevOps lab",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {
        "healthy": True
    }

@app.get("/time")
def get_time():
    return {
        "utc_time": datetime.now(UTC).isoformat()
    }