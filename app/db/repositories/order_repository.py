from sqlalchemy.orm import Session
from app.db.models import OrderModel
from app.schemas.order import Order


class OrderRepository:

    @staticmethod
    def save(db: Session, order: Order):
        db_order = OrderModel(
            order_id=order.order_id,
            strategy_id=order.strategy_id,
            symbol=order.symbol,
            side=order.side.value,
            price=order.price,
            quantity=order.quantity,
            status=order.status.value,
            created_at=order.created_at,
        )
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        return db_order