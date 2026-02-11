# app/core/strategy_base.py

from abc import ABC, abstractmethod


class StrategyImplementation(ABC):
    @abstractmethod
    def run_strategy(self, context):
        pass

    @abstractmethod
    def check(self, context):
        pass

    @abstractmethod
    def exit_strategy(self, context):
        pass
