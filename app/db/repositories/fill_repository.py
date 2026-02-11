from sqlalchemy.orm import Session
from app.db.models import FillModel
from app.schemas.fill import Fill


class FillRepository:

    @staticmethod
    def save(db: Session, fill: Fill):
        db_fill = FillModel(
            order_id=fill.order_id,
            symbol=fill.symbol,
            filled_price=fill.filled_price,
            filled_qty=fill.filled_qty,
            filled_at=fill.filled_at,
        )
        db.add(db_fill)
        db.commit()
        db.refresh(db_fill)
        return db_fill