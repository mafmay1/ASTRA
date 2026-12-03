class MarketState:

    def __init__(self):

        # =====================
        # Trend
        # =====================
        self.trend = "Unknown"

        # =====================
        # Swings
        # =====================
        self.swing_highs = []
        self.swing_lows = []
        self.major_swings = []

        # =====================
        # External Structure
        # =====================
        self.external_high = None
        self.external_low = None

        # =====================
        # Current Candle
        # =====================
        self.last_open = None
        self.last_high = None
        self.last_low = None
        self.last_close = None

        # =====================
        # Price Information
        # =====================
        self.current_price = None
        self.range_high = None
        self.range_low = None
        self.equilibrium = None

        # =====================
        # Structure
        # =====================
        self.bullish_bos = False
        self.bearish_bos = False

        self.bullish_mss = False
        self.bearish_mss = False

        # =====================
        # Liquidity
        # =====================
        self.buy_side_liquidity = []
        self.sell_side_liquidity = []

        self.nearest_buy_side = None
        self.nearest_sell_side = None

        # =====================
        # Premium / Discount
        # =====================
        self.in_premium = False
        self.in_discount = False

        # =====================
        # Supply & Demand
        # =====================
        self.supply_zone = None
        self.demand_zone = None

        # =====================
        # Fair Value Gap
        # =====================
        self.fvg = None

    def summary(self):

        print("\n========== MARKET STATE ==========\n")

        print(f"Trend: {self.trend}")

        print(f"Swing Highs: {self.swing_highs}")
        print(f"Swing Lows : {self.swing_lows}")

        print(f"External High: {self.external_high}")
        print(f"External Low : {self.external_low}")

        print(f"Major Swings: {self.major_swings}")

        print(f"Last Open : {self.last_open}")
        print(f"Last High : {self.last_high}")
        print(f"Last Low  : {self.last_low}")
        print(f"Last Close: {self.last_close}")

        print(f"Current Price: {self.current_price}")

        print(f"Range High : {self.range_high}")
        print(f"Range Low  : {self.range_low}")
        print(f"Equilibrium: {self.equilibrium}")

        print(f"Bullish BOS: {self.bullish_bos}")
        print(f"Bearish BOS: {self.bearish_bos}")

        print(f"Bullish MSS: {self.bullish_mss}")
        print(f"Bearish MSS: {self.bearish_mss}")

        print(f"Buy-side Liquidity : {self.buy_side_liquidity}")
        print(f"Sell-side Liquidity: {self.sell_side_liquidity}")

        print(f"Nearest Buy-side : {self.nearest_buy_side}")
        print(f"Nearest Sell-side: {self.nearest_sell_side}")

        print(f"Premium : {self.in_premium}")
        print(f"Discount: {self.in_discount}")

        print(f"Supply Zone: {self.supply_zone}")
        print(f"Demand Zone: {self.demand_zone}")

        print(f"FVG: {self.fvg}")

        print("\n===============================\n")