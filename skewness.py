import os

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import kurtosis, skew


HISTORY_FOLDER = "./history_data"
OUTPUT_FILE = "market_risk_stats.csv"

stats_list = []

print("در حال بررسی فایل‌های CSV و محاسبه شاخص‌های آماری...")

if not os.path.isdir(HISTORY_FOLDER):
    print(f"پوشه {HISTORY_FOLDER} پیدا نشد.")
else:
    csv_files = [
        file_name
        for file_name in os.listdir(HISTORY_FOLDER)
        if file_name.lower().endswith(".csv")
    ]

    print(f"تعداد فایل‌های CSV پیدا‌شده: {len(csv_files)}")

    for file_name in csv_files:
        file_path = os.path.join(HISTORY_FOLDER, file_name)

        try:
            df = pd.read_csv(file_path)

            if "logReturn" not in df.columns:
                print(
                    f"{file_name}: ستون logReturn وجود ندارد؛ "
                    f"ستون‌ها: {df.columns.tolist()}"
                )
                continue

            returns = pd.to_numeric(
                df["logReturn"],
                errors="coerce"
            ).dropna()

            if len(returns) < 3:
                print(
                    f"{file_name}: فقط {len(returns)} بازده معتبر دارد؛ رد شد."
                )
                continue

            symbol = os.path.splitext(file_name)[0]
            skewness_value = skew(returns, bias=False)
            kurtosis_value = kurtosis(
                returns,
                fisher=True,
                bias=False
            )

            stats_list.append(
                {
                    "Symbol": symbol,
                    "Skewness": skewness_value,
                    "Kurtosis": kurtosis_value,
                    "Count": len(returns),
                }
            )

            print(
                f"{symbol}: "
                f"Skewness={skewness_value:.4f}, "
                f"Excess Kurtosis={kurtosis_value:.4f}, "
                f"Count={len(returns)}"
            )

        except Exception as error:
            print(f"خطا در پردازش {file_name}: {error}")

stats_df = pd.DataFrame(
    stats_list,
    columns=["Symbol", "Skewness", "Kurtosis", "Count"]
)

print("\nخلاصه نتایج:")
print(stats_df.head())

print(f"\nتعداد فایل‌های معتبر: {len(stats_df)}")

if stats_df.empty:
    print(
        "هیچ فایل معتبری پیدا نشد. بررسی کن که ستون دقیقاً "
        "logReturn نام داشته باشد."
    )
else:
    stats_df = stats_df.sort_values(
        by="Kurtosis",
        ascending=False
    )

    stats_df.to_csv(OUTPUT_FILE, index=False)

    print(f"\nنتایج در {OUTPUT_FILE} ذخیره شدند.")

    sns.set_theme(style="whitegrid")

    plt.figure(figsize=(12, 8))

    sns.scatterplot(
        data=stats_df,
        x="Skewness",
        y="Kurtosis",
        size="Count",
        sizes=(40, 180),
        alpha=0.75,
        color="royalblue",
        legend=False,
    )

    plt.axvline(
        x=0,
        color="red",
        linestyle="--",
        linewidth=1,
        alpha=0.6,
    )

    plt.axhline(
        y=0,
        color="red",
        linestyle="--",
        linewidth=1,
        alpha=0.6,
    )

    plt.title("Skewness vs Excess Kurtosis of Log Returns")
    plt.xlabel("Skewness")
    plt.ylabel("Excess Kurtosis")

    if len(stats_df) <= 30:
        for _, row in stats_df.iterrows():
            plt.annotate(
                row["Symbol"],
                (row["Skewness"], row["Kurtosis"]),
                xytext=(4, 4),
                textcoords="offset points",
                fontsize=8,
            )

    print("CLOSE GRAPH WINDOW TO DELETE SYMBOLS WITH NEGATIVE SKEW")
    plt.tight_layout()
    plt.show()


symbols_to_delete = stats_df.loc[stats_df["Skewness"] < 0, "Symbol"]

for symbol in symbols_to_delete:
    deleting_file = os.path.join(HISTORY_FOLDER, symbol)
    print(deleting_file)
    os.unlink(deleting_file + ".csv")
    print("deleted: ", deleting_file)
