#========DATA CLEANING SCRIPT===========
# 1. Loading of the Pandas Library
import pandas as pd

# 2. Loading the merged file
data = pd.read_csv("general_soil_data.csv")

# 3. Assessing the data information
print(data.head())
print(data.info())
print("Missing values per column:")
print(data.isnull().sum())
print("Duplicate rows found:", data.duplicated(subset=[c for c in data.columns if c != "Sample Year"]).sum())

# 4. Removing duplicate soil samples
# (ignoring "Sample Year" so a repeated reading isn't kept twice just
# because it was logged in two different yearly files)
record_columns = [c for c in data.columns if c != "Sample Year"]
data = data.drop_duplicates(subset=record_columns)

# 5. Filling any missing numeric readings with the column mean
numeric_columns = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]

for column in numeric_columns:
    data[column] = data[column].fillna(data[column].mean())

# 6. Correction of the data types
data[numeric_columns] = data[numeric_columns].astype(float)

# 7. Dropping invalid outliers
# pH is measured on a 0-14 scale
data = data[(data["ph"] >= 0) & (data["ph"] <= 14)]

# Nutrient levels, humidity and rainfall cannot be negative
data = data[(data["N"] >= 0) & (data["P"] >= 0) & (data["K"] >= 0)]
data = data[(data["humidity"] >= 0) & (data["humidity"] <= 100)]
data = data[data["rainfall"] >= 0]

# 8. Creating a Soil pH Category column (Acidic / Neutral / Alkaline)
# This is needed later to compare groups of soil samples with each other.
data["pH Category"] = pd.cut(
    data["ph"],
    bins=[0, 6.5, 7.5, 14],
    labels=["Acidic", "Neutral", "Alkaline"]
)

# 9. Creating the file to store the cleaned data
data.to_csv("cleaned_soil_data.csv", index=False)

# 10. Printing the message which will show if the data was cleaned and stored in the required file
print("Rows remaining after cleaning:", len(data))
print("The data was cleaned successfully and stored in the file: cleaned_soil_data.csv")
