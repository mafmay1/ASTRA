class ExternalStructure:

    def __init__(self, state):
        self.state = state

    def analyse(self):

        print("\n🌍 Analysing External Structure...\n")

        self.state.external_high = None
        self.state.external_low = None

        # Highest swing high
        if self.state.swing_highs:
            self.state.external_high = max(
                self.state.swing_highs,
                key=lambda swing: swing[1]
            )

        # Lowest swing low
        if self.state.swing_lows:
            self.state.external_low = min(
                self.state.swing_lows,
                key=lambda swing: swing[1]
            )

        print("External High:", self.state.external_high)
        print("External Low :", self.state.external_low)