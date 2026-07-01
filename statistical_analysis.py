# This is our script for the statistical analysis
# 1. Importation of the Modules in the data analysis code
import pandas as pd
import numpy as np
from scipy import stats

# 2. Loading of the cleaned data file
data = pd.read_csv("cleaned_soil_data.csv")

# 3. Using groupby() for data Aggregation
# Average nutrient levels for each soil pH Category
mean_by_ph = data.groupby("pH Category", observed=True)[["N", "P", "K", "rainfall"]].mean()
print("\nAverage nutrient levels per pH Category:")
print(mean_by_ph)

# 4. Using numpy for a vectorised calculation of a Soil Fertility Index
# (a simple combined score of the three key nutrients: N + P + K)
data["Fertility Index"] = np.round(data["N"] + data["P"] + data["K"], 2)

# 5. Scipy statistical analysis

# 5.1. Correlation between Rainfall and Potassium
corr_rain_k, p_rain_k = stats.pearsonr(data["rainfall"], data["K"])
print("\nCorrelation between Rainfall and Potassium")
print("Correlation coefficient =", round(corr_rain_k, 3))
print("P-value =", p_rain_k)

# 5.2. Correlation between Humidity and Potassium
corr_hum_k, p_hum_k = stats.pearsonr(data["humidity"], data["K"])
print("\nCorrelation between Humidity and Potassium")
print("Correlation coefficient =", round(corr_hum_k, 3))
print("P-value =", p_hum_k)

# 5.3. Linear Regression
# "Can Rainfall be used to predict Potassium levels in the soil?"
slope, intercept, r_value, p_value, std_error = stats.linregress(data["rainfall"], data["K"])
print("\nLinear Regression (Rainfall predicting Potassium)")
print("Slope =", slope)
print("Intercept =", intercept)
print("R-squared =", r_value ** 2)
print("P-value =", p_value)

# 5.4. Test whether Potassium levels vary across pH Categories
# 5.4.1 One-way ANOVA

# Create one Potassium group for each pH Category
groups = []

for category in data["pH Category"].dropna().unique():
    groups.append(data[data["pH Category"] == category]["K"])

F_statistic, p_value_anova = stats.f_oneway(*groups)

print("\nANOVA Test (Potassium across pH Categories)")
print("F-statistic =", F_statistic)
print("P-value =", p_value_anova)

# 5.5. Interpretation

print("\nINTERPRETATION")

if p_value_anova < 0.05:
    print("There is a statistically significant difference")
    print("in Potassium levels among different pH Categories.")
else:
    print("There is NO statistically significant difference")
    print("in Potassium levels among different pH Categories.")

if p_rain_k < 0.05:
    print("\nRainfall is significantly related to Potassium.")
else:
    print("\nRainfall is NOT significantly related to Potassium.")

if p_hum_k < 0.05:
    print("Humidity is significantly related to Potassium.")
else:
    print("Humidity is NOT significantly related to Potassium.")

# 6. Save the updated dataset
data.to_csv("statistical_analysed_soil_data.csv", index=False)
print("\nAnalysis Completed Successfully!✅")
