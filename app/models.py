from pydantic import BaseModel
from typing import List, Optional


class Meter(BaseModel):
    id: str
    serial_number: Optional[str] = None
    consumer_name: Optional[str] = None
    status: Optional[str] = None
    location: Optional[str] = None


class ConsumptionRecord(BaseModel):
    date: str
    consumption: float


class MeterDetails(Meter):
    consumption_history: List[ConsumptionRecord] = []