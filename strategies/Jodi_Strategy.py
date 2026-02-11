from strategies.base import Strategy
from app.schemas.signal import Signal
from app.schemas.strategy_context import StrategyContext


class JodiStrategy(Strategy):
    def __init__(self):
        self.active = True

    def generate_signals(self, context: StrategyContext):
        return [
            Signal(
                strategy_id=context.strategy_id,   # ✅ REQUIRED
                symbol="NIFTY_CE",
                side="BUY",
                price=context.ce_price,
                quantity=50,
            )
        ]

    def check(self, context: StrategyContext):
        # add exit condition later if needed
        pass

    def on_start(self, context: StrategyContext):
        pass

    def on_stop(self, context: StrategyContext):
        self.active = False