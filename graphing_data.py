import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

folder = Path("./history_data")

file_means = []

for file in folder.glob("*.csv"):
    df = pd.read_csv(file)

    file_mean = df["tradeValue"].mean()
    file_means.append(file_mean)


mean_of_averages = np.mean(file_means)
std_of_averages = np.std(file_means)

print("Mean of file averages:", mean_of_averages)
print("Standard deviation:", std_of_averages)


bins = np.logspace(
    np.log10(min(file_means)),
    np.log10(max(file_means)),
    20
)

plt.hist(file_means, bins=bins)

plt.xscale("log")

plt.xlabel("Average Trade Value (USDT, log scale)")
plt.ylabel("Number of Symbols")
plt.title("Distribution of Average Trade Value by Symbol")

plt.show()