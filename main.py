from test_data_collection import DataCollection
from test_data_processing import DataProcess
from test_data_analysis import DataAnalysis
import os
import yaml
import pandas as pd

with open("settings.yaml", 'r') as file:
    settings_data = yaml.safe_load(file)

info_url = settings_data["data"]["info_url"]
quote_asset = settings_data["data"]["quote_asset"]
coins_url = settings_data["data"]["coins_url"]
data_directory = settings_data["data"]["raw_data_directory"]

try:
    os.mkdir(data_directory)
except FileExistsError:
    print("main data folder exists")

intervals = settings_data["data_collection"]["intervals"]
start_time = settings_data["data_collection"]["start_time"]
end_time = settings_data["data_collection"]["end_time"]

collector = DataCollection(data_directory, info_url, quote_asset, coins_url)
collector.start_collection(intervals, start_time, end_time)
# analyzer = DataAnalysis(data_directory, createLogReturn=True, calculateskew=True, calculatekurtosis=True)
# analyzer.startAnalysis()

# required_symbols = collector.get_symbols()
# for symbol in required_symbols:
#     response = collector.gather_data(symbol, intervals, start_date, end_date)
#     print(response)
#     processor.clean_save_data(response, symbol)
#     print("saved: ", symbol)
