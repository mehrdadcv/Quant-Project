import pandas as pd
import os

rename_columns_map = {
    0: "startTime",
    1: "Open",
    2: "High",
    3: "Low",
    4: "Close",
    5: "Volume",
    6: "endTime",
    7: "quote_assetVol",
    8: "NumTrades",
    9: "buy_base_assetVol",
    10: "buy_quote_assetVol",
    11: "ignore"
}


class DataProcess:
    def __init__(self, save_location):
        self.save_loc = save_location

    def clean_save_data(self, json_response, symbol_to_save):
        df = pd.DataFrame(json_response)
        df.rename(columns=rename_columns_map, inplace=True)

        df["startTime"] = pd.to_datetime(df["startTime"], unit="ms")
        df["endTime"] = pd.to_datetime(df["endTime"], unit="ms")

        df["Close"] = pd.to_numeric(df["Close"])
        df["Volume"] = pd.to_numeric(df["Volume"])

        df["tradeValue"] = df["Close"] * df["Volume"]
        df.to_csv(self.save_loc + symbol_to_save + ".csv")