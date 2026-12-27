
from pydantic import BaseModel
from datetime import datetime


class TelemetryMessage(BaseModel):
    device_id: str
    device_name: str
    ip_address: str
    os: str
    timestamp: datetime
    cpu_percent: float
    ram_percent: float
    net_upload_kbps: float
    net_download_kbps: float
