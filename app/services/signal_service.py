# app/services/signal_service.py

from sqlalchemy.orm import Session

from app.core.engine import StrategyEngine
from app.core.strategy_registry import StrategyRegistry
from app.services.position_service import PositionService
from app.schemas.strategy_context import StrategyContext
from app.schemas.strategy_request import StrategyRequest
from app.exceptions.strategy_exception import (
    StrategyAlreadyRunning,
    StrategyNotFound,
)

from strategies.delta_neutral import DeltaNeutralStrategy
from strategies.Jodi_Strategy import JodiStrategy


class SignalService:
    """
    Owns strategy orchestration and lifecycle.
    """

    def __init__(
        self,
        registry: StrategyRegistry,
        position_service: PositionService,
    ):
        self.registry = registry
        self.position_service = position_service

        # ✅ CANONICAL STRATEGY NAMES
        self._strategy_map = {
            "delta-neutral": DeltaNeutralStrategy,
            "jodi-strategy": JodiStrategy,
        }

    def start(
        self,
        strategy_name: str,
        request: StrategyRequest,
        db: Session,
    ):
        strategy_id = request.strategy_id

        # 1️⃣ Prevent duplicate execution
        if self.registry.get(strategy_id):
            raise StrategyAlreadyRunning(strategy_id)

        # 2️⃣ Normalize name (CRITICAL)
        normalized_name = strategy_name.strip().lower()

        strategy_cls = self._strategy_map.get(normalized_name)
        if not strategy_cls:
            raise StrategyNotFound(strategy_name)

        strategy = strategy_cls()

        # 3️⃣ Build context
        context = StrategyContext(
            strategy_id=strategy_id,
            ce_price=request.ce_price,
            pe_price=request.pe_price,
        )

        # 4️⃣ Engine controls lifecycle
        engine = StrategyEngine(
            strategy=strategy,
            position_service=self.position_service,
            registry=self.registry,
            strategy_id=strategy_id,
        )

        signals = engine.start(context, db)

        return {
            "strategy_id": strategy_id,
            "state": engine.state,
            "signals": signals,
        }

    def stop(self, strategy_id: str):
        if not self.registry.stop(strategy_id):
            raise StrategyNotFound(strategy_id)

        return {
            "strategy_id": strategy_id,
            "state": "STOPPED",
        }

    def status(self, strategy_id: str | None = None):
        if strategy_id:
            record = self.registry.get(strategy_id)
            if not record:
                raise StrategyNotFound(strategy_id)

            return {
                "strategy_id": strategy_id,
                "state": record["state"],
            }

        return self.registry.list_all()