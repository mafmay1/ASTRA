class DecisionEngine:

    def __init__(self, state):
        self.state = state

    def analyse(self):

        print("\n🧠 Decision Engine...\n")

        print(f"Trend: {self.state.trend}")

        if self.state.demand_zone:
            print("Location : Demand Zone")
        elif self.state.supply_zone:
            print("Location : Supply Zone")
        else:
            print("Location : None")

        print("Liquidity : Pending")
        print("BOS       : Pending")
        print("MSS       : Pending")
        print("FVG       : Pending")

        print("\nDecision:")
        print("⏳ WAIT")