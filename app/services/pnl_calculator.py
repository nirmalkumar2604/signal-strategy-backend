class PnLCalculator:
    def __init__(self):
        pass

    def calculate(self, strategy_id: str):
        legs = [
            {
                "symbol": "NIFTY_CE",
                "qty": 50,
                "entry": 100.0,
                "ltp": 101.0,
                "pnl": -50.0,
            },
            {
                "symbol": "NIFTY_PE",
                "qty": 50,
                "entry": 80.0,
                "ltp": 77.0,
                "pnl": 150.0,
            },
        ]

        total = sum(leg["pnl"] for leg in legs)

        return {
            "total": total,
            "legs": legs,
        }