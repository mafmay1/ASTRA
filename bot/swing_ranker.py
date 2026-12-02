class SwingRanker:

    def __init__(self, state):
        self.state = state

    def analyse(self):

        print("\n⭐ Ranking Swings...\n")

        self.state.major_swings = []

        if self.state.external_high:
            self.state.major_swings.append({
                "type": "HIGH",
                "index": self.state.external_high[0],
                "price": self.state.external_high[1]
            })

        if self.state.external_low:
            self.state.major_swings.append({
                "type": "LOW",
                "index": self.state.external_low[0],
                "price": self.state.external_low[1]
            })

        print("Major Swings:")

        for swing in self.state.major_swings:
            print(
                f"{swing['type']}  "
                f"Index: {swing['index']}  "
                f"Price: {swing['price']}"
            )