import pandas as pd
import numpy as np
from pathlib import Path
import os

folder = "./history_data"
threshold = 5*(10**5)

for filename in os.listdir(folder):
    if not filename.endswith(".csv"):
        continue

    filepath = os.path.join(folder, filename)

    df = pd.read_csv(filepath)

    average_trade_value = df["tradeValue"].mean()

    if average_trade_value < threshold:
        print(f"Deleting {filename} | Average: {average_trade_value:,.2f}")
        os.remove(filepath)

for file in os.listdir(folder):
    filepath = os.path.join(folder, file)
    df = pd.read_csv(filepath)
    df["logReturn"] = np.log(df["Close"] / df["Close"].shift(1))
    df.to_csv(filepath, index=False)