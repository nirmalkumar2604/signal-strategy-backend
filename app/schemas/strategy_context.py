from pydantic import BaseModel, Field


class StrategyContext(BaseModel):
    strategy_id: str = Field(..., description="Unique strategy identifier")

    # Live prices
    ce_price: float = Field(..., ge=0)
    pe_price: float = Field(..., ge=0)

    # Quantities
    ce_qty: int = 50
    pe_qty: int = 50

    # Entry snapshot (engine sets)
    ce_entry_price: float | None = None
    pe_entry_price: float | None = None

    # Runtime values
    pnl: float = 0.0

    # Risk controls
    stop_loss: float = -1000.0
    target: float = 2000.0