from bot.supply_demand import SupplyDemandfrom bot.market_data import MarketData
from bot.market_structure import MarketStructure
from bot.state import MarketState


class TradingStrategy:

    def __init__(self):

        print("Loading strategy...\n")

        data = MarketData()
        candles = data.get_candles()

        state = MarketState()

        structure = MarketStructure(candles, state)

        structure.analyse()

        state.summary()