#Week 1 day 5
#Pandas

#Load the csv
import pandas as pd
# Load the retail sales dataset
df = pd.read_csv("sql-fundamentals-week1/sales.csv")
print("Dataset loaded successfully!")
print("Rows:", len(df))
print("Columns:", len(df.columns))

# Display the first 5 rows
print("\n--- First 5 Rows ---")
print(df.head())

# Display dataset structure and data types
print("\n--- Dataset Information ---")
df.info()

# Generate descriptive statistics for numerical columns
print("\n--- Descriptive Statistics ---")
print(df.describe())

