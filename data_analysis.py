import pandas as pd
import numpy
import json
import os
import shutil

with open("usdt_symbols.json", 'r') as file:
    symbols = json.load(file)
source_file = "./history_data"
filter_folder = "./filter_1"
os.makedirs(filter_folder, exist_ok=True)

all_sum_vol = []

for name in symbols: 
    excel_file = pd.read_excel("./history_data/" + name + ".xlsx")
    sum_vol = excel_file["Volume"] * excel_file["Close"]

    all_sum_vol.extend(sum_vol)

total_average = sum(all_sum_vol) / len(all_sum_vol)

for name in symbols:
    file_path = source_file + "/" + name + ".xlsx"

    df = pd.read_excel(file_path)

    sum_vol = df["Close"] * df["Volume"]

    file_mean = sum_vol.mean()

    print(name, ":", file_mean)

    # If this file's mean is below the overall mean
    if file_mean < total_average:
        shutil.move(
            file_path,
            filter_folder + "/" + name + ".xlsx"
        )

        print("  -> Moved to filter_1")