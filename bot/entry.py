class EntryEngine:

    def __init__(self, state):
        self.state = state

    def analyse(self):

        # Reset
        self.state.bias = "WAIT"
        self.state.entry = None
        self.state.stop_loss = None
        self.state.take_profit = None
        self.state.risk_reward = None

        # -------------------------
        # BUY CONDITIONS
        # -------------------------

        if (
            self.state.trend == "Bullish"
            and self.state.in_discount
            and self.state.demand_zone
            and self.state.bullish_bos
            and self.state.fvg
        ):

            self.state.bias = "BUY"

            self.state.entry = self.state.current_price
            self.state.stop_loss = self.state.last_low

            if self.state.nearest_buy_side:
                self.state.take_profit = self.state.nearest_buy_side["price"]

            if self.state.take_profit:

                risk = self.state.entry - self.state.stop_loss
                reward = self.state.take_profit - self.state.entry

                if risk > 0:
                    self.state.risk_reward = round(reward / risk, 2)

            return

        # -------------------------
        # SELL CONDITIONS
        # -------------------------

        if (
            self.state.trend == "Bearish"
            and self.state.in_premium
            and self.state.supply_zone
            and self.state.bearish_bos
            and self.state.fvg
        ):

            self.state.bias = "SELL"

            self.state.entry = self.state.current_price
            self.state.stop_loss = self.state.last_high

            if self.state.nearest_sell_side:
                self.state.take_profit = self.state.nearest_sell_side["price"]

            if self.state.take_profit:

                risk = self.state.stop_loss - self.state.entry
                reward = self.state.entry - self.state.take_profit

                if risk > 0:
                    self.state.risk_reward = round(reward / risk, 2)