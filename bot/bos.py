class BOSEngine:

    def __init__(self, state):
        self.state = state

    def analyse(self):

        print("\n📈 Analysing Market Structure...\n")

        # Reset
        self.state.bullish_bos = False
        self.state.bearish_bos = False
        self.state.bullish_mss = False
        self.state.bearish_mss = False

        if len(self.state.swing_highs) < 2:
            print("Not enough swing highs.")
            return

        if len(self.state.swing_lows) < 2:
            print("Not enough swing lows.")
            return

        previous_high = self.state.swing_highs[-2][1]
        latest_high = self.state.swing_highs[-1][1]

        previous_low = self.state.swing_lows[-2][1]
        latest_low = self.state.swing_lows[-1][1]

        close = self.state.last_close

        # -------------------------
        # Bullish BOS
        # -------------------------

        if close > previous_high:

            self.state.bullish_bos = True

            print("✅ Bullish BOS")
            print(f"Close: {close}")
            print(f"Previous High: {previous_high}")

        # -------------------------
        # Bearish BOS
        # -------------------------

        if close < previous_low:

            self.state.bearish_bos = True

            print("✅ Bearish BOS")
            print(f"Close: {close}")
            print(f"Previous Low: {previous_low}")

        # -------------------------
        # Bullish MSS
        # -------------------------

        if (
            self.state.sell_side_swept
            and latest_high > previous_high
        ):

            self.state.bullish_mss = True

            print("✅ Bullish MSS")

        # -------------------------
        # Bearish MSS
        # -------------------------

        if (
            self.state.buy_side_swept
            and latest_low < previous_low
        ):

            self.state.bearish_mss = True

            print("✅ Bearish MSS")

        print("\nStructure Summary")

        print("Bullish BOS :", self.state.bullish_bos)
        print("Bearish BOS :", self.state.bearish_bos)

        print("Bullish MSS :", self.state.bullish_mss)
        print("Bearish MSS :", self.state.bearish_mss)