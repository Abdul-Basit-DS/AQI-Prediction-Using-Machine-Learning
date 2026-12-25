# AQI Prediction Using Machine Learning

Can three pollutant indices and coordinates estimate an unavailable overall AQI? We evaluate a same-record regression task using complete records with held-out targets. There are no dates for forecasting. This classroom project cannot replace monitoring or issue alerts.

## Data

Use [World Air Quality Index by City and Coordinates on Kaggle](https://www.kaggle.com/datasets/adityaramachandran27/world-air-quality-index-by-city-and-coordinates). The local project ZIP includes the supplied six-column CSV. If starting from GitHub, download and extract the Kaggle CSV first. Preserve the original order. The analysis used 16,695 records and these columns in order: AQI Value, CO AQI Value, Ozone AQI Value, NO2 AQI Value, lat, lng. The model excludes the first column. It calculates Peak from the other three index scores.

## Run on Windows

Use Python 3.10. Open PowerShell in the project directory. The external data preparation command is needed only if the six-column CSV is missing.

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe -m ipykernel install --user --name aqi-study --display-name "AQI Study"

Only for a Kaggle download, replace the quoted path with your extracted CSV.

    .\.venv\Scripts\python.exe prepare_data.py "C:\path\to\download.csv"

Open AQI_Prediction.ipynb in VS Code with the Jupyter extension, choose AQI Study and run all cells in order, or run this command.

    .\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=aqi-study --ExecutePreprocessor.timeout=600 AQI_Prediction.ipynb

Then check the errors and run the console demo.

    .\.venv\Scripts\python.exe audit.py
    .\.venv\Scripts\python.exe demo.py

Press Enter five times to reproduce the first held-out example. The estimate is 40.9 and the recorded value is 51. For other records supply pollutant index scores in the order requested, then latitude and longitude. Load only trusted model files.

## Experiment

1. Check blanks, duplicates, score signs and coordinates. Keep all observations.
2. Assign 2° grid cells to train, validation and test with seed 42. This gives 10,163 / 3,163 / 3,369 records.
3. Explore training distributions and correlations. Compute Peak, then apply StandardScaler inside linear regression only.
4. Compare the median, linear regression, decision tree and random forest by validation MAE. Refit on the combined development records.
5. Evaluate on reserved cells. Inspect individual errors and the performance of each AQI range.

## Results

| Method | Validation MAE | Test MAE | Test RMSE | Test R² |
|---|---:|---:|---:|---:|
| Median | 26.088 | 23.801 | 40.251 | -0.052 |
| Linear regression | 20.925 | 17.905 | 27.458 | 0.510 |
| Decision tree | 15.721 | 13.590 | 21.811 | 0.691 |
| Random forest | 12.800 | 11.042 | 18.794 | 0.771 |

The forest reduced test MAE by 53.6% compared with the median. Only 36 test records exceeded 200. Their average absolute error was 38.74 points. The data omit PM2.5, dates and weather. Adjacent grid cells can still contain nearby locations.

![Error by recorded range](results/05_errors.png)

The notebook saves plots, scores.csv, predictions.csv, error_by_range.csv, summary.json and aqi_model.joblib in results/. The GitHub version excludes raw data, predictions, model binaries and documents containing student IDs. Re-run the notebook to generate any missing outputs.
