from enum import Enum
from pydantic import BaseModel
from datetime import datetime


class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderStatus(str, Enum):
    NEW = "NEW"
    FILLED = "FILLED"
    REJECTED = "REJECTED"


class Order(BaseModel):
    order_id: str
    strategy_id: str
    symbol: str
    side: OrderSide
    price: float
    quantity: int
    status: OrderStatus
    created_at: datetime