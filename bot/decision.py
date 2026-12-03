class DecisionEngine:

    def __init__(self, state):
        self.state = state

    def analyse(self):

        print("\n========== ASTRA DECISION ==========\n")

        print(f"Trend: {self.state.trend}")

        # -------------------------
        # Location
        # -------------------------

        if self.state.in_discount:
            print("Location : Discount")
        elif self.state.in_premium:
            print("Location : Premium")
        else:
            print("Location : Equilibrium")

        print()

        # -------------------------
        # Bias
        # -------------------------

        print(f"Bias      : {self.state.bias}")

        # -------------------------
        # Trade Ready
        # -------------------------

        if self.state.bias == "BUY":

            print("\n🚀 BUY SETUP READY\n")

            print(f"Entry  : {self.state.entry}")
            print(f"Stop   : {self.state.stop_loss}")
            print(f"Target : {self.state.take_profit}")
            print(f"RR     : {self.state.risk_reward}")

            return

        if self.state.bias == "SELL":

            print("\n🔻 SELL SETUP READY\n")

            print(f"Entry  : {self.state.entry}")
            print(f"Stop   : {self.state.stop_loss}")
            print(f"Target : {self.state.take_profit}")
            print(f"RR     : {self.state.risk_reward}")

            return

        # -------------------------
        # Waiting
        # -------------------------

        print("Status    : WAIT")

        print("\nWaiting for confirmation...")

        if self.state.trend == "Bullish":

            if not self.state.bullish_bos:
                print("• Bullish BOS missing")

            if not self.state.fvg:
                print("• Bullish FVG missing")

        elif self.state.trend == "Bearish":

            if not self.state.bearish_bos:
                print("• Bearish BOS missing")

            if not self.state.fvg:
                print("• Bearish FVG missing")

        print("\n⏳ NO TRADE")