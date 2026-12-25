"""Recompute the error analysis used in the paper from the notebook outputs."""
from pathlib import Path
import numpy as np
import pandas as pd

folder = Path(__file__).resolve().parent / "results"
rows = pd.read_csv(folder / "predictions.csv")
scores = pd.read_csv(folder / "scores.csv", index_col=0)
actual = rows["AQI Value"]
residual = actual - rows["Estimate"]
error = residual.abs()
assert len(rows) == 3369
np.testing.assert_allclose(error, rows["Absolute error"], atol=1e-9)
np.testing.assert_allclose(error.mean(), scores.loc["Random forest", "Test MAE"])
np.testing.assert_allclose(np.sqrt((error ** 2).mean()), scores.loc["Random forest", "Test RMSE"])
print("Median and 90th percentile", error.quantile([.5,.9]).round(3))
print("Closer than the median rule", (error < (actual - 52).abs()).sum())
print("Within 10 points", (error <= 10).sum())
print("Mean residual", round(residual.mean(),3))
band = pd.cut(actual, [-1,50,100,150,200,np.inf],labels=["0–50","51–100","101–150","151–200","201+"])
summary = pd.DataFrame({"error": error, "residual": residual}).groupby(band,observed=True).agg(
    rows=("error","size"), MAE=("error","mean"), mean_residual=("residual","mean"))
print(summary.round(2))
print("Two largest misses")
print(rows.nlargest(2, "Absolute error").round(3).to_string(index=False))
