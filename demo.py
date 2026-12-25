"""Run python demo.py to try the saved AQI model."""
from pathlib import Path
import json
import pandas as pd
import joblib

folder = Path(__file__).resolve().parent / "results"
model = joblib.load(folder / "aqi_model.joblib")
sample = json.loads((folder / "summary.json").read_text())["example"]
names = list(model.feature_names_in_)[:5]

def estimate(values):
    row = pd.DataFrame([values], columns=names)
    row["Peak"] = max(values[:3])
    return float(model.predict(row)[0])

if __name__ == "__main__":
    print("AQI class demo | Enter accepts the example value.")
    print("Use pollutant index scores, not concentrations. No future forecasts.")
    values = []
    for name in names:
        default = sample[name]
        limit = {"lat": (-90, 90), "lng": (-180, 180)}.get(name, (0, 500))
        while True:
            try:
                value = float(input(f"{name} [{default:g}]: ").strip() or default)
                if limit[0] <= value <= limit[1]:
                    values.append(value)
                    break
            except ValueError:
                pass
            print(f"Enter a number from {limit[0]} to {limit[1]}.")
    print(f"Estimated AQI: {estimate(values):.1f}")
    if values == [sample[n] for n in names]:
        print(f"Recorded AQI: {sample['AQI Value']:g}")
    print("For classroom use only.")

