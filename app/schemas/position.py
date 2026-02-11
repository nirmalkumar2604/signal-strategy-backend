from pydantic import BaseModel
from datetime import datetime
from enum import Enum


class PositionSide(str, Enum):
    LONG = "LONG"
    SHORT = "SHORT"


class Position(BaseModel):
    strategy_id: str
    symbol: str
    side: PositionSide
    quantity: int
    avg_price: float
    opened_at: datetime
    last_updated_at: datetime