from typing import Dict
from app.core.strategy_state import StrategyState


class StrategyRegistry:
    def __init__(self):
        self._strategies: Dict[str, dict] = {}

    def register(self, strategy_id: str, engine):
        if strategy_id in self._strategies:
            raise RuntimeError(f"Strategy {strategy_id} already running")

        self._strategies[strategy_id] = {
            "engine": engine,
            "state": StrategyState.RUNNING,
        }

    def get(self, strategy_id: str):
        return self._strategies.get(strategy_id)

    def stop(self, strategy_id: str) -> bool:
        record = self._strategies.get(strategy_id)
        if not record:
            return False

        engine = record["engine"]
        engine.exit()  # ✅ correct call
        record["state"] = StrategyState.EXITED
        return True

    def stop_all(self):
           # iterate over a COPY (safe)
         for record in list(self._strategies.values()):
             engine = record["engine"]
             engine.exit()
             record["state"] = StrategyState.EXITED

    def list_all(self):
         return {
             sid: rec["state"]
             for sid, rec in self._strategies.items()
         }


# ✅ SINGLE SHARED INSTANCE (CRITICAL)
strategy_registry = StrategyRegistry()
