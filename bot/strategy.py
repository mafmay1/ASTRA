from bot.market_data import MarketData
from bot.market_structure import MarketStructure
from bot.external_structure import ExternalStructure
from bot.swing_ranker import SwingRanker
from bot.supply_demand import SupplyDemand
from bot.liquidity import Liquidity
from bot.bos import BOSEngine
from bot.decision import DecisionEngine
from bot.state import MarketState


class TradingStrategy:

    def __init__(self):

        print("🚀 ASTRA Starting...\n")

        # -----------------------------
        # Load Market Data
        # -----------------------------
        data = MarketData()
        candles = data.get_candles()

        # -----------------------------
        # Create Market State
        # -----------------------------
        state = MarketState()

        # -----------------------------
        # Store Latest Candle
        # -----------------------------
        last = candles[-1]

        state.last_open = last["open"]
        state.last_high = last["high"]
        state.last_low = last["low"]
        state.last_close = last["close"]
        state.current_price = last["close"]

        # -----------------------------
        # Market Structure
        # -----------------------------
        structure = MarketStructure(candles, state)
        structure.analyse()

        # -----------------------------
        # External Structure
        # -----------------------------
        external = ExternalStructure(state)
        external.analyse()

        # -----------------------------
        # Rank Major Swings
        # -----------------------------
        swing_ranker = SwingRanker(state)
        swing_ranker.analyse()

        # -----------------------------
        # Supply & Demand
        # -----------------------------
        supply_demand = SupplyDemand(candles, state)
        supply_demand.analyse()

        # -----------------------------
        # Liquidity
        # -----------------------------
        liquidity = Liquidity(state)
        liquidity.analyse()

        # -----------------------------
        # Break Of Structure
        # -----------------------------
        bos = BOSEngine(state)
        bos.analyse()

        # -----------------------------
        # Decision Engine
        # -----------------------------
        decision = DecisionEngine(state)
        decision.analyse()

        # -----------------------------
        # Print Summary
        # -----------------------------
        state.summary()