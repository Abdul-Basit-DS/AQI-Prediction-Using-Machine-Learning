"""Extract the six study columns from the public Kaggle CSV without changing row order."""
from pathlib import Path
import sys
import pandas as pd

if len(sys.argv)!=2:
    raise SystemExit('Usage: python prepare_data.py "path-to-download.csv"')
cols=["AQI Value","CO AQI Value","Ozone AQI Value","NO2 AQI Value","lat","lng"]
data=pd.read_csv(sys.argv[1], encoding_errors="replace")
data.columns=data.columns.str.strip()
data=data[cols].apply(pd.to_numeric)
if len(data)!=16695 or data.isna().any().any():
    raise SystemExit("The dataset differs from the 16,695 complete study rows. Check the Kaggle version.")
path=Path(__file__).with_name("AQI-and-Lat-Long-of-Countries.csv")
if path.exists():
    raise SystemExit("The project CSV already exists. It has not been changed.")
data.to_csv(path,index=False)
print("Saved",path.name)
