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

        self.current_price = None

        # =====================
        # Range
        # =====================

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

        self.buy_side_swept = False
        self.sell_side_swept = False

        # =====================
        # Premium / Discount
        # =====================

        self.in_premium = False
        self.in_discount = False

        # =====================
        # Supply / Demand
        # =====================

        self.supply_zone = None
        self.demand_zone = None

        # =====================
        # Fair Value Gap
        # =====================

        self.fvg = None
        self.fvg_direction = None

        # =====================
        # Entry
        # =====================

        self.bias = "WAIT"
        self.entry = None
        self.stop_loss = None
        self.take_profit = None
        self.risk_reward = None

    def summary(self):

        print("\n========== MARKET STATE ==========\n")

        print("Trend:", self.trend)

        print("Swing Highs:", self.swing_highs)
        print("Swing Lows :", self.swing_lows)

        print("External High:", self.external_high)
        print("External Low :", self.external_low)

        print("Major Swings:", self.major_swings)

        print("Last Open :", self.last_open)
        print("Last High :", self.last_high)
        print("Last Low  :", self.last_low)
        print("Last Close:", self.last_close)

        print("Current Price:", self.current_price)

        print("Range High :", self.range_high)
        print("Range Low  :", self.range_low)
        print("Equilibrium:", self.equilibrium)

        print("Bullish BOS:", self.bullish_bos)
        print("Bearish BOS:", self.bearish_bos)

        print("Bullish MSS:", self.bullish_mss)
        print("Bearish MSS:", self.bearish_mss)

        print("Buy-side Liquidity :", self.buy_side_liquidity)
        print("Sell-side Liquidity:", self.sell_side_liquidity)

        print("Nearest Buy-side :", self.nearest_buy_side)
        print("Nearest Sell-side:", self.nearest_sell_side)

        print("Buy-side Swept :", self.buy_side_swept)
        print("Sell-side Swept:", self.sell_side_swept)

        print("Premium :", self.in_premium)
        print("Discount:", self.in_discount)

        print("Supply Zone:", self.supply_zone)
        print("Demand Zone:", self.demand_zone)

        print("FVG:", self.fvg)
        print("FVG Direction:", self.fvg_direction)

        print("Bias:", self.bias)
        print("Entry:", self.entry)
        print("Stop:", self.stop_loss)
        print("Target:", self.take_profit)
        print("RR:", self.risk_reward)

        print("\n===============================\n")