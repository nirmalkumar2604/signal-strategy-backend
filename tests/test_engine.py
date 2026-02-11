import pytest
from unittest.mock import MagicMock
from app.core.engine import StrategyEngine


class DummyStrategy:
    def __init__(self):
        self.active = True

    def check(self, context):
        self.active = False  # stop after one loop


class DummyRegistry:
    def __init__(self):
        self.store = {}

    def register(self, strategy_id, engine):
        self.store[strategy_id] = engine

    def unregister(self, strategy_id):
        self.store.pop(strategy_id, None)


class DummyPnL:
    def calculate(self, strategy_id):
        return {
            "total": 100,
            "legs": []
        }


def test_engine_start_and_exit(mocker):
    strategy = DummyStrategy()
    registry = DummyRegistry()
    position_service = MagicMock()

    engine = StrategyEngine(
        strategy=strategy,
        position_service=position_service,
        registry=registry,
        strategy_id="st001"
    )

    # Inject mock pnl calculator
    engine.pnl_calc = DummyPnL()

    context = MagicMock()

    engine.start(context, db=None)

    assert engine.state == "RUNNING"
    assert "st001" in registry.store

    engine.exit()

    assert engine.state == "EXITED"
    assert "st001" not in registry.store