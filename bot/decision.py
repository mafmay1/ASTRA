class DecisionEngine:

    def __init__(self, state):
        self.state = state

    def analyse(self):

        print("\n========== ASTRA DECISION ==========\n")

        print(f"Trend: {self.state.trend}")

        # Location
        if self.state.in_discount:
            print("Location : Discount")
        elif self.state.in_premium:
            print("Location : Premium")
        else:
            print("Location : Equilibrium")

        print()

        # ==========================
        # LONG SETUP
        # ==========================

        if (
            self.state.trend == "Bullish"
            and self.state.in_discount
            and self.state.demand_zone
        ):

            print("Bias      : BUY")

            if self.state.bullish_bos:
                print("Structure : Bullish BOS ✅")
            else:
                print("Structure : Waiting")

            if self.state.fvg:
                print("FVG       : Present ✅")
            else:
                print("FVG       : None")

            if self.state.bullish_bos and self.state.fvg:
                print("\n🚀 LONG SETUP READY")
            else:
                print("\n⏳ WAIT")

            return

        # ==========================
        # SHORT SETUP
        # ==========================

        if (
            self.state.trend == "Bearish"
            and self.state.in_premium
            and self.state.supply_zone
        ):

            print("Bias      : SELL")

            if self.state.bearish_bos:
                print("Structure : Bearish BOS ✅")
            else:
                print("Structure : Waiting")

            if self.state.fvg:
                print("FVG       : Present ✅")
            else:
                print("FVG       : None")

            if self.state.bearish_bos and self.state.fvg:
                print("\n🔻 SHORT SETUP READY")
            else:
                print("\n⏳ WAIT")

            return

        # ==========================
        # NO TRADE
        # ==========================

        print("⏳ NO HIGH PROBABILITY SETUP")