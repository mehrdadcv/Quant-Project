import requests
import pandas as pd
import json
from pathlib import Path

# data received from binance are 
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


class DataCollection:
    def __init__(self, save_location, info_url, quote_asset, coins_url):
        self.dir = save_location
        self.info = info_url
        self.quote = quote_asset
        self.url = coins_url

    def start_collection(self, interval, start_time, end_time, delete_symbols_file):

        # first get all the symbols from binance
        raw_symbols = self.get_symbols(self.info, self.quote)
        ok_symbols = []

        with open(delete_symbols_file, 'r') as file:
            symbols_to_delete = json.load(file)

        # delete the symbols that are in symbols_to_delete
        for symbols in raw_symbols:
            if symbols not in symbols_to_delete:
                ok_symbols.append(symbols)

        for symbol in ok_symbols:

            file_path = Path(self.dir) / f"{symbol}.csv"
            if not file_path.exists():
                response = self.gather_data(self.url, symbol, interval, start_time, end_time)
                self.clean_save_data(self.dir, response, symbol)
                print("saved symbol: ", symbol)
            else:
                print("file already exists: ", symbol)
            
    @staticmethod
    def get_symbols(info_url, quote_asset):
        response = requests.get(info_url)
        symbols_json = response.json()
        symbols_json = symbols_json["symbols"]
        filtered_symbols = []

        for data in symbols_json:
            if (data["status"] == "TRADING"
                and data["quoteAsset"] == quote_asset):
              filtered_symbols.append(data["symbol"])

        return filtered_symbols

    @staticmethod
    def gather_data(data_url, symbol, interval, start_time, end_time):
        params = {
            "symbol": symbol,
            "interval": interval,
            "startTime": start_time,
            "endTime": end_time,
            "timeZone": "0",
        }
        response = requests.get(data_url, params)
        print("params sent to site: ", params)

        return response.json()

    @staticmethod
    def clean_save_data(save_directory, json_response, symbol_to_save):
            df = pd.DataFrame(json_response)
            df.rename(columns=rename_columns_map, inplace=True)
    
            df["startTime"] = pd.to_datetime(df["startTime"], unit="ms")
            df["endTime"] = pd.to_datetime(df["endTime"], unit="ms")
            df["Close"] = pd.to_numeric(df["Close"])
            df["Volume"] = pd.to_numeric(df["Volume"])
    
            df["tradeValue"] = df["Close"] * df["Volume"]

            df.to_csv(save_directory + symbol_to_save + ".csv")
