from scipy.stats import kurtosis, skew
import pandas as pd
import numpy as np
import os

class DataFiltering:
    def __init__(self, save_location):
        self.dir = save_location

    def start_filter(
                self,
                min_AvgTradeValue=None,
                min_skew=None,
                # min_kurtosis=None,
                min_sharpe=None,
                # min_correlation=None,
                min_momentum=None
                ):
        for file in os.listdir(self.dir):
            file_path = os.path.join(self.dir, file)

            df = pd.read_csv(file_path)

            if min_AvgTradeValue is not None:
                if not self.filter_AvgTradeValue(df, min_AvgTradeValue):
                    os.remove(file_path)
                    print(f"deleted for having less than {min_AvgTradeValue} average trade value: ", file)

            if min_skew is not None:
                if not self.filter_skew(df, min_skew):
                    os.remove(file_path)
                    print(f"deleted for having less than {min_skew} skew value: ", file)

            if min_sharpe is not None:
                if not self.filter_sharpe(df, min_sharpe):
                    os.remove(file_path)
                    print(f"deleted for having less than {min_sharpe} sharpe value: ", file)

            if min_momentum is not None:
                if not self.filter_momentum(df, min_momentum):
                    os.remove(file_path)
                    print(f"deleted for having less than {min_momentum} 60 day momentum: ", file)


    @staticmethod
    def filter_AvgTradeValue(data_frame, min_value):
        avg_trade_value = data_frame["tradeValue"].mean()

        return avg_trade_value >= min_value


    @staticmethod
    def filter_skew(data_frame, min_value):
        skew_value = skew(data_frame["logReturn"].dropna(), bias=False)

        return skew_value >= min_value


    # @staticmethod
    # def filter_kurtosis(data_frame, min_value):


    @staticmethod
    def filter_sharpe(data_frame, min_value, risk_free_rate=0.0, periods_per_year=365):

        excess_returns = (
            (data_frame["logReturn"].dropna() - risk_free_rate) 
            / periods_per_year
        )

        volatility = excess_returns.std()

        if volatility == 0:
            return False

        sharpe_value = excess_returns.mean() / volatility * np.sqrt(periods_per_year)
        return sharpe_value >= min_value

    # @staticmethod
    # def filter_correlation(data_frame, btc_data_frame, min_value)

    @staticmethod
    def filter_momentum(data_frame, min_value, periods=60):

        if len(data_frame) <= periods:
            return False

        current_price = data_frame["Close"].iloc[-1]
        past_price = data_frame["Close"].iloc[-(periods + 1)]

        momentum = (current_price / past_price) - 1

        return momentum >= min_value