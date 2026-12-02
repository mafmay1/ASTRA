from bot.market_structure import MarketStructure


class TradingStrategy:

    def __init__(self):

        print("Loading strategy...")

        highs = [100, 103, 105, 108]
        lows = [95, 98, 101, 104]

        market = MarketStructure()

        trend = market.get_trend(highs, lows)

        print(f"Current Trend: {trend}")