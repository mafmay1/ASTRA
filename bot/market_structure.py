class MarketStructure:

    def __init__(self, candles, state):
        self.candles = candles
        self.state = state

    def analyse(self):

        print("📈 Analysing market structure...")

        highs = [c["high"] for c in self.candles]
        lows = [c["low"] for c in self.candles]

        self.state.swing_highs = []
        self.state.swing_lows = []

        # Find swing highs and lows
        for i in range(1, len(highs) - 1):

            if highs[i] > highs[i - 1] and highs[i] > highs[i + 1]:
                self.state.swing_highs.append((i, highs[i]))

            if lows[i] < lows[i - 1] and lows[i] < lows[i + 1]:
                self.state.swing_lows.append((i, lows[i]))

        # Determine trend
        if len(self.state.swing_highs) >= 2 and len(self.state.swing_lows) >= 2:

            last_high = self.state.swing_highs[-1][1]
            previous_high = self.state.swing_highs[-2][1]

            last_low = self.state.swing_lows[-1][1]
            previous_low = self.state.swing_lows[-2][1]

            if last_high > previous_high and last_low > previous_low:
                self.state.trend = "Bullish"

            elif last_high < previous_high and last_low < previous_low:
                self.state.trend = "Bearish"

            else:
                self.state.trend = "Range"

        # Premium / Discount
        if self.state.swing_highs and self.state.swing_lows:

            self.state.range_high = self.state.swing_highs[-1][1]
            self.state.range_low = self.state.swing_lows[-1][1]

            self.state.current_price = self.candles[-1]["close"]

            self.state.equilibrium = (
                self.state.range_high + self.state.range_low
            ) / 2

            if self.state.current_price > self.state.equilibrium:
                self.state.in_premium = True
                self.state.in_discount = False
            else:
                self.state.in_discount = True
                self.state.in_premium = False