class SupplyDemand:

    def __init__(self, candles, state):
        self.candles = candles
        self.state = state

    def analyse(self):

        print("\n📦 Analysing Supply & Demand...\n")

        self.state.supply_zone = None
        self.state.demand_zone = None

        for swing in self.state.major_swings:

            index = swing["index"]

            if index == 0:
                continue

            candle = self.candles[index - 1]

            zone = {
                "high": candle["high"],
                "low": candle["low"]
            }

            if swing["type"] == "HIGH":
                self.state.supply_zone = zone

            elif swing["type"] == "LOW":
                self.state.demand_zone = zone

        print("Supply Zone :", self.state.supply_zone)
        print("Demand Zone :", self.state.demand_zone)