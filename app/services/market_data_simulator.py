import random
from app.schemas.strategy_context import StrategyContext

class MarketDataSimulator:
    def tick(self, context: StrategyContext):
        context.ce_price = max(0, context.ce_price + random.randint(-5, 5))
        context.pe_price = max(0, context.pe_price + random.randint(-5, 5))
