from pydantic import BaseModel, Field

class StrategyRequest(BaseModel):
    strategy_id: str = Field(..., description="Unique strategy identifier")
    ce_price: float = Field(..., ge=0)
    pe_price: float = Field(..., ge=0)
