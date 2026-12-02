class MarketStructure:

    def __init__(self):
        print("📈 Analysing market structure...")

    def get_trend(self, highs, lows):

        # Bullish market
        if highs[-1] > highs[-2] and lows[-1] > lows[-2]:
            return "Bullish"

        # Bearish market
        if highs[-1] < highs[-2] and lows[-1] < lows[-2]:
            return "Bearish"

        return "Range"