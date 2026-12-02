class SupplyDemand:

    def __init__(self, candles, state):
        self.candles = candles
        self.state = state

    def analyse(self):

        print("\n📦 Analysing Supply & Demand...\n")

        self.state.supply_zone = None
        self.state.demand_zone = None

        # -----------------------------
        # DEMAND
        # -----------------------------
        if self.state.swing_lows:

            index = self.state.swing_lows[-1][0]

            if index > 0:

                candle = self.candles[index - 1]

                self.state.demand_zone = {
                    "high": candle["high"],
                    "low": candle["low"]
                }

        # -----------------------------
        # SUPPLY
        # -----------------------------
        if self.state.swing_highs:

            index = self.state.swing_highs[-1][0]

            if index > 0:

                candle = self.candles[index - 1]

                self.state.supply_zone = {
                    "high": candle["high"],
                    "low": candle["low"]
                }

        print("Supply Zone :", self.state.supply_zone)
        print("Demand Zone :", self.state.demand_zone)