# Data visualization
# 1. Importation of the Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# 2. Load the analysed data
data = pd.read_csv("statistical_analysed_soil_data.csv")

# PLOT 1: TREND ANALYSIS : Show how Nitrogen changes across soil samples.
# X-axis : Sample Number
# Y-axis : Nitrogen (N)

plt.figure(figsize=(10, 6))

plt.plot(
    data.index,
    data["N"],
    color="darkgreen",
    linewidth=1.5,
    label="Nitrogen"
)

plt.title("Trend of Nitrogen Levels Across Soil Samples")
plt.xlabel("Sample Number")
plt.ylabel("Nitrogen (N)")

plt.grid(True)
plt.legend()

plt.savefig("trend_analysis_plot.png")
plt.show()

# PLOT 2: CATEGORICAL COMPARISON : Compare average Potassium among pH Categories.
# Objective:
# Compare average Potassium among soil pH Categories.
# X-axis : pH Category
# Y-axis : Average Potassium (K)

mean_potassium = data.groupby("pH Category")["K"].mean()

plt.figure(figsize=(8, 6))

mean_potassium.plot(
    kind="bar",
    color="purple"
)

plt.title("Average Potassium Level by Soil pH Category")
plt.xlabel("pH Category")
plt.ylabel("Average Potassium (K)")

plt.grid(True, axis="y")
plt.tight_layout()

plt.savefig("categorical_comparison_plot.png")
plt.show()

# PLOT 3: CORRELATION PLOT : Examine relationship between Rainfall and Potassium.
# X-axis : Rainfall (mm)
# Y-axis : Potassium (K)
# Includes:
# - Scatter Plot
# - Regression (Trend) Line

# Calculate linear regression
slope, intercept, r_value, p_value, std_error = stats.linregress(
    data["rainfall"],
    data["K"]
)

# Create regression line values
regression_line = slope * data["rainfall"] + intercept

plt.figure(figsize=(10, 6))

# Scatter points
plt.scatter(
    data["rainfall"],
    data["K"],
    alpha=0.5,
    label="Observed Data"
)

# Trend line
plt.plot(
    data["rainfall"],
    regression_line,
    color="red",
    linewidth=2,
    label=f"Trend Line (R² = {r_value**2:.3f})"
)

plt.title("Relationship Between Rainfall and Soil Potassium")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Potassium (K)")

plt.grid(True)
plt.legend()

plt.savefig("correlation_plot.png")
plt.show()

# PLOT 4: FERTILITY PROFILE : Compare average N, P, K by pH Category.
# X-axis : pH Category
# Y-axis : Average Nutrient Level

nutrient_by_ph = data.groupby("pH Category")[["N", "P", "K"]].mean()

nutrient_by_ph.plot(
    kind="bar",
    figsize=(9, 6)
)

plt.title("Average Soil Nutrients (N, P, K) by pH Category")
plt.xlabel("pH Category")
plt.ylabel("Average Nutrient Level")

plt.grid(True, axis="y")
plt.tight_layout()

plt.savefig("nutrient_profile_plot.png")
plt.show()

# ==========================================================
# SUMMARY
# ==========================================================

print("\nVisualization Completed Successfully!")
print("Files Saved:")
print("1. trend_analysis_plot.png")
print("2. categorical_comparison_plot.png")
print("3. correlation_plot.png")
print("4. nutrient_profile_plot.png")
