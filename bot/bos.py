class BOSEngine:

    def __init__(self, state):
        self.state = state

    def analyse(self):

        self.state.bullish_bos = False
        self.state.bearish_bos = False

        if len(self.state.swing_highs) >= 2:

            previous_high = self.state.swing_highs[-2][1]

            if self.state.last_close > previous_high:
                self.state.bullish_bos = True

        if len(self.state.swing_lows) >= 2:

            previous_low = self.state.swing_lows[-2][1]

            if self.state.last_close < previous_low:
                self.state.bearish_bos = True