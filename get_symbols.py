import requests
import json
url = "https://api.binance.com/api/v3/exchangeInfo"
r = requests.get(url)
in_json = r.json()
symbol_list = []
iterator = in_json["symbols"]

for data in iterator:
    if data['status'] == "TRADING" and data['quoteAsset'] == "USDT":
        symbol_list.append(data["symbol"])
with open("usdt_symbols.json", "w") as file:
    json.dump(symbol_list, file, indent=0)
        

