import csv


class MarketData:

    def __init__(self):
        print("📡 Loading market data...")

    def get_candles(self):

        candles = []

        with open("data/GER40.csv", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                candles.append({
                    "open": float(row["Open"]),
                    "high": float(row["High"]),
                    "low": float(row["Low"]),
                    "close": float(row["Close"])
                })

        return candles