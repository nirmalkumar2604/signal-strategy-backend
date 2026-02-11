from pydantic import BaseModel
from datetime import datetime


class Fill(BaseModel):
    order_id: str
    symbol: str
    filled_price: float
    filled_qty: int
    filled_at: datetime