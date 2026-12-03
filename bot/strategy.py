from bot.market_data import MarketData
from bot.market_structure import MarketStructure
from bot.external_structure import ExternalStructure
from bot.swing_ranker import SwingRanker
from bot.supply_demand import SupplyDemand
from bot.liquidity import Liquidity
from bot.state import MarketState


class TradingStrategy:

    def __init__(self):

        print("🚀 ASTRA Starting...\n")

        # Load market data
        data = MarketData()
        candles = data.get_candles()

        # Create market state
        state = MarketState()

        # Analyse market structure
        structure = MarketStructure(candles, state)
        structure.analyse()

        # Analyse external structure
        external = ExternalStructure(state)
        external.analyse()

        # Rank major swings
        swing_ranker = SwingRanker(state)
        swing_ranker.analyse()

        # Analyse supply & demand
        supply_demand = SupplyDemand(candles, state)
        supply_demand.analyse()

        # Analyse liquidity
        liquidity = Liquidity(state)
        liquidity.analyse()

        # Print summary
        state.summary()