from datetime import datetime
from sqlalchemy.orm import Session

from app.db.models import PositionModel
from app.schemas.position import Position, PositionSide
from app.schemas.order import OrderSide


class PositionRepository:

    @staticmethod
    def upsert_from_fill(
        db: Session,
        strategy_id: str,
        symbol: str,
        side: OrderSide,
        fill_price: float,
        fill_qty: int,
    ):
        """
        Insert or update a position based on a fill.
        """

        db_position = (
            db.query(PositionModel)
            .filter(
                PositionModel.strategy_id == strategy_id,
                PositionModel.symbol == symbol,
            )
            .first()
        )

        now = datetime.utcnow()

        # Determine LONG / SHORT
        position_side = (
            PositionSide.LONG.value
            if side == OrderSide.BUY
            else PositionSide.SHORT.value
        )

        if not db_position:
            # Create new position
            db_position = PositionModel(
                strategy_id=strategy_id,
                symbol=symbol,
                side=position_side,
                quantity=fill_qty,
                avg_price=fill_price,
                opened_at=now,
                last_updated_at=now,
            )
            db.add(db_position)
        else:
            # Update existing position (weighted avg)
            total_qty = db_position.quantity + fill_qty
            db_position.avg_price = (
                (db_position.avg_price * db_position.quantity)
                + (fill_price * fill_qty)
            ) / total_qty
            db_position.quantity = total_qty
            db_position.last_updated_at = now

        db.commit()
        db.refresh(db_position)
        return db_position

    @staticmethod
    def list_all(db: Session):
        return db.query(PositionModel).all()

    @staticmethod
    def close_strategy(db: Session, strategy_id: str):
        db.query(PositionModel).filter(
            PositionModel.strategy_id == strategy_id
        ).delete()
        db.commit()