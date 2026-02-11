# app/schemas/signal.py

from pydantic import BaseModel


class Signal(BaseModel):
    symbol: str
    side: str
    quantity: int
    price: float
    strategy_id: str
