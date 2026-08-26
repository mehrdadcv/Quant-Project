from test_data_collection import DataCollection
from test_data_processing import DataProcess
from test_data_analysis import DataAnalysis
from test_data_filtering import DataFiltering
import os
import yaml
import pandas as pd

# loading the settings from settings.yaml
with open("settings.yaml", 'r') as file:
    settings_data = yaml.safe_load(file)

# info_url from binance can tell us which coins have quote_asset as their quote asset, \
# and if they are trading or not.
# (we only gather the trading coins)
info_url = settings_data["data"]["info_url"]
quote_asset = settings_data["data"]["quote_asset"]

# coins_url is where we gather OHLCV data of coins, in specified intervals from binance
coins_url = settings_data["data"]["coins_url"]
data_directory = settings_data["data"]["data_directory"]

# we can also add the symbols we don't want to a json file for the program to ignore / not download
symbols_to_delete = settings_data["filters"]["symbols_deletion_list"]

# create a directory (if it doesn't exist yet) to save downloaded data in
try:
    os.mkdir(data_directory)
except FileExistsError:
    print("main data folder exists")

intervals = settings_data["data_collection"]["intervals"]

# start and end times we send to binance are in unix time (miliseconds)
start_time = settings_data["data_collection"]["start_time"]
end_time = settings_data["data_collection"]["end_time"]

collector = DataCollection(data_directory, info_url, quote_asset, coins_url)

# the general process of "collector" is as such:
# 1- get list of symbols from binance
# 2- check settings.yaml for "symbols_deletion_list" file and remove those if present
# 3- hold symbols which are TRADING and have quote_asset as their quote asset
# 4- get the data of remaining symbols from binance and process them
# 5- finally, save the processed data in "data_directory" with its symbol name. example: BTCUSDT.csv 
collector.start_collection(intervals, start_time, end_time, symbols_to_delete)
print("finished data collection")

# "analyzer" can add log return column to each data file, \
# and calculate skew and kurtosis of those files.
# for each analysis we want, we should pass them as True (each analysis is False by default)
# example: analyzer.start_analysis(calculateSkew=True, calculateKurtosis=True)
# 
# "analyzer" saves the skew and kurtosis data in a file called "skew_kurtosis_stats.csv" after calculating them.
# 
# IMPORTANT each file needs to have logReturn column before trying to calculate skew or kurtosis.
# 
# (more detailed explanation in "test_data_analysis.py")
analyzer = DataAnalysis(data_directory)
analyzer.start_analysis(createLogReturn=True)
print("finished analysis")

# after we give the directory of our data to "filter", we can specify what we 
# want to filter our data through.
# there are no filters by default; they can be activated by passing the value \
# by which we want to filter our data with.
# 
# example: passing min_sharpe=example_value, the program calculates sharpe value \
# for each file present in "data_directory", then deletes that file if it has \
# a smaller value than example_value 
# 
# (more detailed explanation in "test_data_filtering.py")
filter = DataFiltering(data_directory)
min_AvgTradeValue = settings_data["filters"]["min_AvgTradeValue"]
min_skew = settings_data["filters"]["min_skew"]
min_sharpe = settings_data["filters"]["min_sharpe"]
min_momentum = settings_data["filter"]["min_momentum"]

filter.start_filter()