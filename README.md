# AGE219 Capstone Project: Soil pH and Potassium Fertility Analysis

**Author:** Omari Jesca Samweli — IWR/D/2024/0008
**Course:** AGE 219 — Basics of Computer Programming
**Instructor:** Dr. Kadeghe Fue

## Problem Statement
Potassium (K) is essential for crop growth, but its availability in soil is
influenced by pH, humidity, and rainfall. This project investigates whether
Potassium levels differ significantly across soil pH categories (Acidic,
Neutral, Alkaline), and whether Rainfall or Humidity can be used to predict
Potassium availability. The goal is to identify which environmental factors
farmers should monitor to manage soil fertility more effectively.

## Data Source
10 tabular files (`year1.csv` – `year10.csv`), each representing one year of
soil sample readings: Nitrogen (N), Phosphorous (P), Potassium (K),
Temperature, Humidity, pH, and Rainfall.
The data for the project were obtained from Kaggle link.

## Methodology
1. **Merging** (`data_merging_file.py`) — combined all 10 yearly files into
   one Pandas DataFrame using `glob` and `pd.concat()`.
2. **Cleaning** (`data_cleaning_script.py`) — removed duplicate samples,
   filled any missing values with the column mean, corrected data types,
   dropped invalid readings (e.g. pH outside 0–14, negative nutrients), and
   engineered a new **pH Category** column (Acidic / Neutral / Alkaline)
   using `pd.cut()` to enable group comparisons.
3. **Analysis** (`statistical_analysis.py`) — used NumPy to calculate a
   vectorised Soil Fertility Index (N + P + K), and SciPy to calculate
   Pearson correlations (Rainfall vs Potassium, Humidity vs Potassium), a
   linear regression (Rainfall predicting Potassium), and a one-way ANOVA
   (Potassium across pH Categories).
4. **Visualization** (`data_Visualization.py`) — plotted the results with
   Matplotlib.

## Results & Conclusion

**Trend of Nitrogen across soil samples:**
![Trend Analysis](trend_analysis_plot.png)

**Average Potassium by pH Category:**
![Categorical Comparison](categorical_comparison_plot.png)

**Rainfall vs Potassium, with regression line:**
![Correlation Plot](correlation_plot.png)

**Average N, P, K by pH Category:**
![Nutrient Profile](nutrient_profile_plot.png)

Potassium levels differed significantly across pH Categories (ANOVA,
p < 0.001) — Acidic soils held nearly double the average Potassium of
Neutral or Alkaline soils. Humidity showed a small but statistically
significant positive correlation with Potassium (p < 0.001), while Rainfall
showed no significant relationship (p = 0.23, R² ≈ 0.001). This suggests
that soil pH management, rather than rainfall alone, may be the more
important lever for maintaining Potassium availability in these fields.

## How to Run
```bash
pip install pandas numpy scipy matplotlib
python data_merging_file.py
python data_cleaning_script.py
python statistical_analysis.py
python data_Visualization.py
```

---
@kadefue
