
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Query
from datetime import datetime, timezone

from backend.models import TelemetryMessage
from backend.storage import (
    telemetry_data,
    communication_logs,
    save_telemetry,
    save_log
)

app = FastAPI(
    title="NetPulse API",
    description="Network Telemetry and Monitoring System",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://netpulse-signal-scout.lovable.app"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"]
)

# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/api/health")
def health_check():

    return {
        "status": "online",
        "service": "NetPulse API",
        "version": "1.0.0",
        "messages_received": len(telemetry_data)
    }


# ==========================================
# RECEIVE TELEMETRY
# ==========================================

@app.post("/api/telemetry")
def receive_telemetry(message: TelemetryMessage):

    data = message.model_dump(mode="json")

    save_telemetry(data)

    save_log({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "device_id": message.device_id,
        "endpoint": "/api/telemetry",
        "method": "POST",
        "status": 200
    })

    return {
        "status": "success",
        "message": "Telemetry received successfully",
        "device_id": message.device_id
    }


# ==========================================
# LATEST METRICS
# ==========================================

@app.get("/api/metrics/latest")
def latest_metrics():

    if not telemetry_data:
        return {"message": "No telemetry data received yet"}

    return telemetry_data[-1]


# ==========================================
# METRICS HISTORY
# ==========================================

@app.get("/api/metrics/history")
def metrics_history(limit: int = Query(default=100, ge=1, le=1000)):

    return telemetry_data[-limit:]


# ==========================================
# REGISTERED DEVICES
# ==========================================

@app.get("/api/devices")
def get_devices():

    devices = {}

    for item in telemetry_data:

        devices[item["device_id"]] = {
            "device_id": item["device_id"],
            "device_name": item["device_name"],
            "ip_address": item["ip_address"],
            "os": item["os"],
            "last_seen": item["timestamp"]
        }

    return list(devices.values())


# ==========================================
# COMMUNICATION LOGS
# ==========================================

@app.get("/api/logs")
def get_logs(limit: int = Query(default=100, ge=1, le=1000)):

    return communication_logs[-limit:]

