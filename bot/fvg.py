class FVGEngine:

    def __init__(self, candles, state):

        self.candles = candles
        self.state = state

    def analyse(self):

        print("\n🟨 Analysing Fair Value Gaps...\n")

        self.state.fvg = None
        self.state.fvg_direction = None

        if len(self.candles) < 3:
            print("Not enough candles.")
            return

        # Work backwards from the newest candles
        for i in range(len(self.candles) - 3, -1, -1):

            c1 = self.candles[i]
            c2 = self.candles[i + 1]
            c3 = self.candles[i + 2]

            high1 = c1["high"]
            low1 = c1["low"]

            high3 = c3["high"]
            low3 = c3["low"]

            # -----------------------------
            # Bullish Fair Value Gap
            # -----------------------------
            if high1 < low3:

                self.state.fvg = {
                    "low": high1,
                    "high": low3
                }

                self.state.fvg_direction = "Bullish"

                print("✅ Bullish FVG Found")
                print(self.state.fvg)

                return

            # -----------------------------
            # Bearish Fair Value Gap
            # -----------------------------
            if low1 > high3:

                self.state.fvg = {
                    "low": high3,
                    "high": low1
                }

                self.state.fvg_direction = "Bearish"

                print("✅ Bearish FVG Found")
                print(self.state.fvg)

                return

        print("❌ No Fair Value Gap Found")