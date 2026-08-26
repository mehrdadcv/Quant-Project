import pandas as pd
import numpy as np
import os
from scipy.stats import kurtosis, skew

class DataAnalysis:
    def __init__(self, data_folder):
        self.dir = data_folder

    def start_analysis(
                self,
                createLogReturn=False,
                calculateSkew=False,
                calculateKurtosis=False
                ):
        stats_list = []

        for file in os.listdir(self.dir):
            file_location = self.dir + file
            df = pd.read_csv(self.dir + file)

            skew_value = None
            kurtosis_value = None
        
            if createLogReturn:
                DataAnalysis.create_log_return(file_location, df)

            if calculateSkew:
                skew_value = self.calculate_skew(df["logReturn"].dropna())

            if calculateKurtosis:
                kurtosis_value = self.calculate_kurtosis(df["logReturn"].dropna())

            stats_list.append(
                { "file": file, "skewness": skew_value, "kurtosis": kurtosis_value }
            )

        if self.calcskew or self.calckurtosis:
            stats_df = pd.DataFrame(
                stats_list,
                columns=["file", "skewness", "kurtosis"]
                )
            
            stats_df.to_csv("skew_kurtosis_stats.csv", index=False)


    @staticmethod
    def create_log_return(file_name, data_frame):
        data_frame["logReturn"] = np.log(data_frame["Close"] / data_frame["Close"].shift(1))
        data_frame.to_csv(file_name, index = False)
        
    @staticmethod
    def calculate_skew(data_frame):
        return skew(data_frame, bias=False)

    @staticmethod
    def calculate_kurtosis(data_frame):
        return kurtosis(data_frame, fisher=True, bias=False)

