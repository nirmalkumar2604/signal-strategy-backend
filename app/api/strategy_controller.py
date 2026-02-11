from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.services.strategy_service import StrategyService
from app.schemas.strategy_request import StrategyRequest
from app.db.session import get_db

router = APIRouter(prefix="/strategy", tags=["Strategy"])

service = StrategyService()


@router.post("/run/{strategy_name}")
def run_strategy(
    strategy_name: str,
    request: StrategyRequest,
    db: Session = Depends(get_db),
):
    return service.run(strategy_name, request, db)


@router.post("/stop/{strategy_id}")
def stop_strategy(strategy_id: str):
    return service.stop(strategy_id)


@router.get("/status")
def strategy_status(strategy_id: str | None = None):
    return service.status(strategy_id)