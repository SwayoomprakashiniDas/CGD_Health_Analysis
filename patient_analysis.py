
import pandas as pd

# Step 1: Read the CSV file
data = pd.read_csv("SIBO-OBESITY-Analysis.csv")

# Step 2: Display dataset information
print("DATASET INFORMATION")
print("-------------------")

# Number of rows and columns
print("Dataset shape:", data.shape)

# Column names
print("\nColumn names:")
print(data.columns.tolist())

# Data types
print("\nColumn data types:")
print(data.dtypes)

# Missing values in each column
print("\nMissing values:")
print(data.isnull().sum())
print("\nUNIQUE VALUES")

for column in data.columns:
    print(column, ":", data[column].nunique())

# --------------------------------
# PATIENT STATISTICS
# --------------------------------

# Total number of patient records
total_patients = len(data)

print("\nPATIENT STATISTICS")
print("------------------")

print("Total patients:", total_patients)
# --------------------------------
# GENDER DISTRIBUTION
# --------------------------------

print("\nGENDER DISTRIBUTION")
print("-------------------")

print(data.iloc[:, 1].value_counts(dropna=False))
# --------------------------------
# AVERAGE PATIENT AGE
# --------------------------------

age = pd.to_numeric(data.iloc[:, 0], errors="coerce")

average_age = age.mean()

print("\nAVERAGE PATIENT AGE")
print("-------------------")

print("Average age:", round(average_age, 2))
print("\nColumn names:")
print(data.columns.tolist())
# --------------------------------
# SIBO PATIENT COUNT
# --------------------------------

print("\nSIBO DISTRIBUTION")
print("-----------------")

print(data.iloc[:, 3].value_counts(dropna=False))
# --------------------------------
# Check BMI column
print("\nBMI COLUMN CHECK")
print(data.columns.tolist())
# --------------------------------
# BMI CLASSIFICATION
# --------------------------------

bmi = pd.to_numeric(data["BMI"], errors="coerce")

bmi_groups = pd.cut(
    bmi,
    bins=[-float("inf"), 18.5, 25, 30, float("inf")],
    labels=["Underweight", "Normal", "Overweight", "Obese"],
    right=False
)

print("\nBMI CLASSIFICATION")
print("------------------")

print(bmi_groups.value_counts(sort=False))
