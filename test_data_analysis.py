import pandas as pd
import numpy as np
import os
from scipy.stats import kurtosis, skew

class DataAnalysis:
    def __init__(self,
                data_folder,
                createLogReturn=False,
                calculateSkew=False,
                calculateKurtosis=False
                ):
        self.dir = data_folder
        self.calcLogReturn = createLogReturn
        self.calcskew = calculateSkew
        self.calckurtosis = calculateKurtosis

    def startAnalysis(self):
        stats_list = []

        for file in os.listdir(self.dir):
            file_location = self.dir + file
            df = pd.read_csv(self.dir + file)
            
            if self.calcLogReturn:
                DataAnalysis.CreatelogReturn(file_location, df)

            if self.calcskew:
                skew_value = self.calculate_skew(df["logReturn"].dropna())

            if self.calckurtosis:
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
    def CreatelogReturn(file_name, data_frame):
        data_frame["logReturn"] = np.log(data_frame["Close"] / data_frame["Close"].shift(1))
        data_frame.to_csv(file_name, index = False)
        
    @staticmethod
    def calculate_skew(data_frame):
        return skew(data_frame, bias=False)

    @staticmethod
    def calculate_kurtosis(data_frame):
        return kurtosis(data_frame, fisher=True, bias=False)

