#========DATA MERGING SCRIPT===========
# This script combines 10 years of soil-sample data (year1.csv - year10.csv)
# collected from farm blocks: Nitrogen, Phosphorous, Potassium, temperature,
# humidity, pH, and rainfall readings.

# 1. Importing the libraries needed
import pandas as pd   # for reading and combining the csv files
import glob            # for finding all files that match a naming pattern

# 2. Finding all the yearly soil sample files in the folder
# (all files are named year1.csv, year2.csv, ... year10.csv)
yearly_files = glob.glob("year*.csv")
print(f"Found {len(yearly_files)} yearly soil sample files to merge.")

# 3. Reading every file into a list of DataFrames
# Each record is tagged with the year file it came from, so the
# sample can still be traced back to its collection year after merging.
list_of_data = []

for file in yearly_files:
    year_df = pd.read_csv(file)
    year_df["Sample Year"] = file
    list_of_data.append(year_df)

# 4. Combining all 10 years of soil samples into one DataFrame
merged_data = pd.concat(list_of_data, ignore_index=True)

# 5. Quick check on the merged data before saving
print("Shape of merged data:", merged_data.shape)
print(merged_data.head())

# 6. Saving the merged data into one file
merged_data.to_csv("general_soil_data.csv", index=False)

print("The 10 yearly soil sample files were merged successfully into: general_soil_data.csv")
