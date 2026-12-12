# Intelligent Energy Grid Analytics

DASC 5380 | Clarence D. Dawkins | Texas A&M University–Corpus Christi | December 2026

## Overview
Historical German regional electricity demand, weather and market data (2019) are analyzed using PCA, K-means, SVM, a Markov chain, minimum-cost flow, LP/MILP, custom gradient descent, an MLP and a Transformer. Substation profiles and grid topology are simulated. Forecast-driven routing is a proposed extension, not a completed experiment.

## Analysis sequence

1. [Prepare hourly German electricity and weather data](Energy_Grid_Step1.ipynb)
2. [Explore regional patterns and simulate substation loads](Energy_Grid_Step2.ipynb)
3. [Optimize power flows under capacity and maintenance constraints](Energy_Grid_Step3.ipynb)
4. [Compare 24-hour demand forecasts](Energy_Grid_Step4.ipynb)

## Run locally

From the repository root, use Python 3.11 and an internet connection for package installation and the initial data download.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python run.py --check
python run.py
```

On Windows PowerShell, replace the activation line with `.\.venv\Scripts\Activate.ps1`. The check compiles each Python cell without downloading data or training models. The full run executes notebooks in order and leaves the source files unchanged. For interactive work, launch `jupyter notebook` and run each notebook from top to bottom in sequence.

The pinned versions define a proposed environment for replication. Historical results may vary with hardware, library versions and training randomness. Generated files stay local in `data/` and `results/`. Clear notebook outputs before committing changes.

Compare the generated `forecast_test_metrics.csv` and `optimization_summary.csv` with the reference files in `evidence/`.

## Data sources
- OPSD Time Series: https://doi.org/10.25832/time_series/2020-10-06
- OPSD Weather Data: https://doi.org/10.25832/weather_data/2020-09-16

Raw data are downloaded at runtime; neither raw data nor credentials are bundled. Respect source licensing and attribution.

## Verified results from the original run
- 8,760 observations, 7 variables, no missing values after preprocessing.
- Four PCs retain 94.20% variance; three simulated clusters (silhouette 0.9721).
- SVM held-out balanced accuracy 94.99%; high-demand recall 100%, 101 false positives. Some training CV folds contain one target class.
- 18 nodes, 48 arcs; comparable peak LP/MILP costs $181,929.84; maintenance $191,663.60.
- Transformer test MAE 2,506.87 MW and RMSE 3,375.51 MW; asymmetric regression reduces mean shortfall 26.90% versus symmetric regression.

## Limitations
One year of observations; simulated grid costs/capacities and substation profiles; simplified transportation model, not actual power flow. No forecast-driven dispatch validation. Small tuning budget and a single test period.
