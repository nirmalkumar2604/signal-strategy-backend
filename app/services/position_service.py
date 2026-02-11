import uuid
from datetime import datetime
from typing import List, Dict

from sqlalchemy.orm import Session

from app.schemas.signal import Signal
from app.schemas.order import Order, OrderSide, OrderStatus
from app.schemas.fill import Fill
from app.db.repositories.order_repository import OrderRepository
from app.db.repositories.fill_repository import FillRepository
from app.db.repositories.position_repository import PositionRepository


class PositionService:
    """
    Handles order placement, fills, and DB-backed positions.
    """

    def place_orders(
        self,
        signals: List[Signal],
        db: Session,
    ) -> Dict[str, list]:

        orders: List[Order] = []
        fills: List[Fill] = []

        for signal in signals:
            order_id = str(uuid.uuid4())

            # 1️⃣ Create order
            order = Order(
                order_id=order_id,
                strategy_id=signal.strategy_id,
                symbol=signal.symbol,
                side=OrderSide(signal.side),
                price=signal.price,
                quantity=signal.quantity,
                status=OrderStatus.NEW,
                created_at=datetime.utcnow(),
            )

            OrderRepository.save(db, order)

            # 2️⃣ Simulate fill
            fill = Fill(
                order_id=order_id,
                symbol=signal.symbol,
                filled_price=signal.price,
                filled_qty=signal.quantity,
                filled_at=datetime.utcnow(),
            )

            FillRepository.save(db, fill)

            # 3️⃣ Update order status
            order.status = OrderStatus.FILLED

            # 4️⃣ Persist position
            PositionRepository.upsert_from_fill(
                db=db,
                strategy_id=signal.strategy_id,
                symbol=signal.symbol,
                side=order.side,
                fill_price=fill.filled_price,
                fill_qty=fill.filled_qty,
            )

            orders.append(order)
            fills.append(fill)

        return {
            "orders": orders,
            "fills": fills,
        }

    def close_orders(self, strategy_id: str, db: Session):
        PositionRepository.close_strategy(db, strategy_id)
        return {
            "strategy_id": strategy_id,
            "status": "CLOSED",
        }