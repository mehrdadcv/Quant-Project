from test_data_collection import DataCollection
from test_data_processing import DataProcess
from test_data_analysis import DataAnalysis
from test_data_filtering import DataFiltering
import os
import yaml
import pandas as pd

with open("settings.yaml", 'r') as file:
    settings_data = yaml.safe_load(file)

info_url = settings_data["data"]["info_url"]
quote_asset = settings_data["data"]["quote_asset"]
coins_url = settings_data["data"]["coins_url"]
data_directory = settings_data["data"]["data_directory"]
symbols_to_delete = settings_data["filters"]["symbols_deletion_list"]

try:
    os.mkdir(data_directory)
except FileExistsError:
    print("main data folder exists")

intervals = settings_data["data_collection"]["intervals"]
start_time = settings_data["data_collection"]["start_time"]
end_time = settings_data["data_collection"]["end_time"]

# collector = DataCollection(data_directory, info_url, quote_asset, coins_url)

# collector.start_collection(intervals, start_time, end_time, symbols_to_delete)
# print("finished data collection")

analyzer = DataAnalysis(data_directory, createLogReturn=True)
analyzer.startAnalysis()
print("finished analysis")

filter = DataFiltering(data_directory)
min_AvgTradeValue = settings_data["filters"]["min_AvgTradeValue"]
min_skew = settings_data["filters"]["min_skew"]
min_sharpe = settings_data["filters"]["min_sharpe"]
filter.start_filter(min_sharpe=min_sharpe)