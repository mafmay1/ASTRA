class SupplyDemand:

    def __init__(self, candles, state):
        self.candles = candles
        self.state = state

    def analyse(self):

        print("\n📦 Analysing Supply & Demand...")

        self.state.supply_zone = None
        self.state.demand_zone = None

        # ---------- Demand ----------
        if self.state.swing_lows:

            swing_index = self.state.swing_lows[-1][0]

            if swing_index > 0:

                candle = self.candles[swing_index - 1]

                self.state.demand_zone = {
                    "high": candle["high"],
                    "low": candle["low"]
                }

        # ---------- Supply ----------
        if self.state.swing_highs:

            swing_index = self.state.swing_highs[-1][0]

            if swing_index > 0:

                candle = self.candles[swing_index - 1]

                self.state.supply_zone = {
                    "high": candle["high"],
                    "low": candle["low"]
                }

        print("Supply Zone:", self.state.supply_zone)
        print("Demand Zone:", self.state.demand_zone)