import requests
import json
import pandas as pd

# startTime و endTime بصورت یونیکس هستند (Unix)
# برای تبدیل زمان و گرفتن زمان‌های مختلف: https://www.unixtimestamp.com/

url = 'https://api.binance.com/api/v3/klines'

params = {"symbol": "ETHUSDT",
          "interval": "1d",
          "startTime": "1783755436000",
          "endTime": "1786433836000", 
          "timeZone": "0",
          "limit": "10" # جمع‌اوری حداکثر تعداد معاملات از تاریخ شروع
          }

r = requests.get(url, params=params)
response_in_json = r.json()

df = pd.DataFrame(response_in_json)
print(df)



