class MarketState:

    def __init__(self):

        self.trend = "Unknown"

        self.swing_highs = []
        self.swing_lows = []

        self.current_price = None
        self.range_high = None
        self.range_low = None
        self.equilibrium = None

        self.bullish_bos = False
        self.bearish_bos = False

        self.bullish_mss = False
        self.bearish_mss = False

        self.buy_side_liquidity = False
        self.sell_side_liquidity = False

        self.in_premium = False
        self.in_discount = False

        self.supply_zone = None
        self.demand_zone = None

        self.fvg = None

    def summary(self):

        print("\n========== MARKET STATE ==========\n")

        print(f"Trend: {self.trend}")

        print(f"Swing Highs: {self.swing_highs}")
        print(f"Swing Lows : {self.swing_lows}")

        print(f"Current Price: {self.current_price}")
        print(f"Range High : {self.range_high}")
        print(f"Range Low  : {self.range_low}")
        print(f"Equilibrium: {self.equilibrium}")

        print(f"Bullish BOS: {self.bullish_bos}")
        print(f"Bearish BOS: {self.bearish_bos}")

        print(f"Bullish MSS: {self.bullish_mss}")
        print(f"Bearish MSS: {self.bearish_mss}")

        print(f"Buy-side Liquidity: {self.buy_side_liquidity}")
        print(f"Sell-side Liquidity: {self.sell_side_liquidity}")

        print(f"Premium: {self.in_premium}")
        print(f"Discount: {self.in_discount}")

        print(f"Supply Zone: {self.supply_zone}")
        print(f"Demand Zone: {self.demand_zone}")

        print(f"FVG: {self.fvg}")

        print("\n===============================\n")