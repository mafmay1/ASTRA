class Liquidity:

    def __init__(self, state):
        self.state = state

    def analyse(self):

        print("\n💧 Analysing Liquidity...\n")

        self.state.buy_side_liquidity = []
        self.state.sell_side_liquidity = []

        self.state.nearest_buy_side = None
        self.state.nearest_sell_side = None

        self.state.buy_side_swept = False
        self.state.sell_side_swept = False

        current = self.state.current_price
        last_high = self.state.last_high
        last_low = self.state.last_low

        # --------------------------
        # Buy-side Liquidity
        # --------------------------

        for index, price in self.state.swing_highs:
            self.state.buy_side_liquidity.append({
                "index": index,
                "price": price
            })

        buy_candidates = [
            level
            for level in self.state.buy_side_liquidity
            if level["price"] > current
        ]

        if buy_candidates:
            self.state.nearest_buy_side = min(
                buy_candidates,
                key=lambda x: x["price"]
            )

            if last_high >= self.state.nearest_buy_side["price"]:
                self.state.buy_side_swept = True

        # --------------------------
        # Sell-side Liquidity
        # --------------------------

        for index, price in self.state.swing_lows:
            self.state.sell_side_liquidity.append({
                "index": index,
                "price": price
            })

        sell_candidates = [
            level
            for level in self.state.sell_side_liquidity
            if level["price"] < current
        ]

        if sell_candidates:
            self.state.nearest_sell_side = max(
                sell_candidates,
                key=lambda x: x["price"]
            )

            if last_low <= self.state.nearest_sell_side["price"]:
                self.state.sell_side_swept = True

        print("Buy-side Liquidity :", self.state.buy_side_liquidity)
        print("Sell-side Liquidity:", self.state.sell_side_liquidity)

        print("Nearest Buy-side   :", self.state.nearest_buy_side)
        print("Nearest Sell-side  :", self.state.nearest_sell_side)

        print("Buy-side Swept     :", self.state.buy_side_swept)
        print("Sell-side Swept    :", self.state.sell_side_swept)