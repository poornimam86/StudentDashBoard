
import pandas as pd

# Read the CSV dataset
df = pd.read_csv("students.csv")

# Display the dataset
print("STUDENT DATASET")
print(df)

# Identify missing values
print("\nMISSING VALUES IN EACH COLUMN")
print(df.isnull().sum())

# Calculate total missing values
print("\nTOTAL MISSING VALUES")
print(df.isnull().sum().sum())

"""
pd.read_csv()-- Reads CSV dataset
df.isnull()--	Identifies missing values
df.isnull().sum()-- Counts missing values column-wise
df.isnull().sum().sum()-- Counts all missing values
"""