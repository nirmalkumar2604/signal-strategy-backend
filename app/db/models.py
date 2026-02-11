# app/db/models.py

from datetime import datetime
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Enum,
)

from app.db.base import Base


# -----------------------------
# Order Model
# -----------------------------
class OrderModel(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(String, unique=True, nullable=False)
    strategy_id = Column(String, index=True, nullable=False)
    symbol = Column(String, nullable=False)
    side = Column(Enum("BUY", "SELL", name="order_side"), nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)
    status = Column(
        Enum("NEW", "FILLED", "REJECTED", name="order_status"),
        nullable=False,
    )
    created_at = Column(DateTime, default=datetime.utcnow)


# -----------------------------
# Fill Model
# -----------------------------
class FillModel(Base):
    __tablename__ = "fills"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(String, index=True, nullable=False)
    symbol = Column(String, nullable=False)
    filled_price = Column(Float, nullable=False)
    filled_qty = Column(Integer, nullable=False)
    filled_at = Column(DateTime, default=datetime.utcnow)


# -----------------------------
# Position Model
# -----------------------------
class PositionModel(Base):
    __tablename__ = "positions"

    id = Column(Integer, primary_key=True, index=True)
    strategy_id = Column(String, index=True, nullable=False)
    symbol = Column(String, nullable=False)
    side = Column(Enum("LONG", "SHORT", name="position_side"), nullable=False)
    quantity = Column(Integer, nullable=False)
    avg_price = Column(Float, nullable=False)
    opened_at = Column(DateTime, default=datetime.utcnow)
    last_updated_at = Column(DateTime, default=datetime.utcnow)