# strategies/base.py

from abc import ABC, abstractmethod
from typing import List

from app.schemas.signal import Signal
from app.schemas.strategy_context import StrategyContext


class Strategy(ABC):
    """
    Base class for all strategies.
    """

    @abstractmethod
    def generate_signals(self, context: StrategyContext) -> List[Signal]:
        pass

    @abstractmethod
    def on_start(self, context: StrategyContext):
        pass

    @abstractmethod
    def on_stop(self, context: StrategyContext):
        pass