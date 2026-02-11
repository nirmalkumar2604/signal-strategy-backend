from app.core.strategy_registry import StrategyRegistry
from app.services.position_service import PositionService
from app.services.signal_service import SignalService
from app.utils.metrics import (
    STRATEGY_START_COUNT,
    STRATEGY_STOP_COUNT,
)

# ✅ SINGLETONS (Application scope)
strategy_registry = StrategyRegistry()
position_service = PositionService()

default_signal_service = SignalService(
    registry=strategy_registry,
    position_service=position_service,
)


class StrategyService:
    """
    Facade used by API layer.
    """

    def __init__(self, signal_service: SignalService = default_signal_service):
        self.signal_service = signal_service

    def run(self, strategy_name, request, db):
        STRATEGY_START_COUNT.labels(
            strategy_name=strategy_name
        ).inc()

        return self.signal_service.start(strategy_name, request, db)

    def stop(self, strategy_id):
        STRATEGY_STOP_COUNT.labels(
            strategy_id=strategy_id
        ).inc()

        return self.signal_service.stop(strategy_id)

    def status(self, strategy_id=None):
        return self.signal_service.status(strategy_id)