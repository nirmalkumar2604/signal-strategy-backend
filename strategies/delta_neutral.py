from strategies.base import Strategy
from app.schemas.signal import Signal
from app.schemas.strategy_context import StrategyContext


class DeltaNeutralStrategy(Strategy):
    def __init__(self):
        self.active = True

    def generate_signals(self, context: StrategyContext):
        return [
            Signal(
                strategy_id=context.strategy_id,
                symbol="NIFTY_CE",
                side="BUY",
                quantity=context.ce_qty,
                price=context.ce_price,
            ),
            Signal(
                strategy_id=context.strategy_id,
                symbol="NIFTY_PE",
                side="BUY",
                quantity=context.pe_qty,
                price=context.pe_price,
            ),
        ]

    def check(self, context: StrategyContext):
        # ✅ SL / TARGET EXIT
        if context.pnl >= context.target:
            self.active = False

        if context.pnl <= context.stop_loss:
            self.active = False

    def on_start(self, context: StrategyContext):
        pass

    def on_stop(self, context: StrategyContext):
        self.active = False