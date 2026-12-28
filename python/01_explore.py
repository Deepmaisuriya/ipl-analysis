import pandas as pd

# Load the raw data
df = pd.read_csv("data/deliveries.csv")

# Number of rows and columns
print("Shape:", df.shape)

# Missing values in each column
print(df.isna().sum())

# Fully repeated rows
print("Duplicates:", df.duplicated().sum())

# All team names
print(sorted(df["batting_team"].unique()))