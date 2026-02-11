import threading
import time

from app.services.pnl_calculator import PnLCalculator


class StrategyEngine:
    def __init__(self, strategy, position_service, registry, strategy_id):
        self.strategy = strategy
        self.position_service = position_service
        self.registry = registry
        self.strategy_id = strategy_id

        self._running = False
        self.state = "CREATED"

        # PnL calculator
        self.pnl_calc = PnLCalculator()

    def start(self, context, db):
        if self._running:
            return

        self._running = True
        self.state = "RUNNING"

        # register engine
        self.registry.register(self.strategy_id, self)

        threading.Thread(
            target=self._scheduler_loop,
            args=(context,),
            daemon=True,
        ).start()

    def _scheduler_loop(self, context):
        while self._running and self.strategy.active:
            time.sleep(2)

            pnl_snapshot = self.pnl_calc.calculate(self.strategy_id)
            context.pnl = pnl_snapshot["total"]

            print(
                f"[PNL] {self.strategy_id} | "
                f"Total={pnl_snapshot['total']} | "
                f"Legs={pnl_snapshot['legs']}"
            )

            self.strategy.check(context)

            if not self.strategy.active:
                self.exit()

    def exit(self):
        if not self._running:
            return

        self._running = False
        self.state = "EXITED"

        # ✅ IMPORTANT — required for unit + integration tests
        if hasattr(self.registry, "unregister"):
            self.registry.unregister(self.strategy_id)