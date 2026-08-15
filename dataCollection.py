import requests
import json
import pandas as pd
from datetime import datetime
from pathlib import Path

# startTime و endTime بصورت یونیکس هستند (Unix)
# برای تبدیل زمان و گرفتن زمان‌های مختلف: https://www.unixtimestamp.com/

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

selected_cols = ["startTime", "Open", 
                 "High", "Low", 
                 "Close", "Volume", 
                 "endTime", "quote_assetVol", 
                 "NumTrades", "buy_base_assetVol", 
                 "buy_quote_assetVol", "tradeValue"]

url = 'https://api.binance.com/api/v3/klines'

def getHistory(symbol):
    params = {"symbol": symbol,
            "interval": "1d",
            "startTime": "1778664976000",
            "endTime": "1786625515000", 
            "timeZone": "0",
            # "limit": "10" # جمع‌اوری حداکثر تعداد معاملات از تاریخ شروع
                            # با خالی گذاشتن این قسمت تمامی معاملات در بازه زمانی جمع‌اوری میشن
          }
    r = requests.get(url, params=params)
    print(params)
    return r.json()

with open("usdt_symbols.json", 'r') as file:
    symbol_data = json.load(file)

count = 0
for data in symbol_data:

    file_path = Path("./history_data") / f"{data}.csv"
    if not file_path.exists():

        response = getHistory(data)
        df = pd.DataFrame(response)
        df.rename(columns=rename_columns_map, inplace=True)
        df["startTime"] = pd.to_datetime(df["startTime"], unit="ms")
        df["endTime"] = pd.to_datetime(df["endTime"], unit="ms")

        df["Close"] = pd.to_numeric(df["Close"])
        df["Volume"] = pd.to_numeric(df["Volume"])

        df["tradeValue"] = df["Close"] * df["Volume"]

        df = df[selected_cols]
        df.to_csv("./history_data/" + data + ".csv")
        count += 1
        print("files downloaded: ", count)

    else:
        print("skipping symbol:", data)