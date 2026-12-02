
# ============================================================
# HR DATA ANALYST INTERNSHIP - WEEK 1
# Task: Data Collection, Cleaning and Validation
# ============================================================

import pandas as pd
import numpy as np
from pathlib import Path

# ------------------------------------------------------------
# 1. Define file paths
# ------------------------------------------------------------

# Automatically use the folder where this Python file is saved
folder_path = Path(__file__).resolve().parent

raw_file = folder_path / "HR_Employee_Raw_Data.csv"
cleaned_csv_file = folder_path / "HR_Employee_Cleaned_Data.csv"
cleaned_excel_file = folder_path / "HR_Employee_Cleaned_Data.xlsx"

# ------------------------------------------------------------
# 2. Load the raw HR dataset
# ------------------------------------------------------------

df = pd.read_csv(raw_file)

print("=" * 60)
print("HR DATA CLEANING - WEEK 1")
print("=" * 60)

print("\nFirst 5 Records:")
print(df.head())

print("\nOriginal Dataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nOriginal Data Types:")
print(df.dtypes)

print("\nOriginal Missing Values:")
print(df.isnull().sum())

# ------------------------------------------------------------
# 3. Clean text columns
# ------------------------------------------------------------

text_columns = [
    "Employee_ID",
    "Name",
    "Gender",
    "Department",
    "Job_Role"
]

for column in text_columns:
    df[column] = (
        df[column]
        .astype("string")
        .str.strip()
    )

# Convert empty strings into missing values
df[text_columns] = df[text_columns].replace(
    r"^\s*$",
    pd.NA,
    regex=True
)

# ------------------------------------------------------------
# 4. Remove duplicate records
# ------------------------------------------------------------

original_rows = len(df)

# Remove exact duplicate rows
df = df.drop_duplicates()

# Remove duplicate Employee IDs
df = df.drop_duplicates(
    subset=["Employee_ID"],
    keep="first"
)

print("\nDuplicate Records Removed:")
print(original_rows - len(df))

# ------------------------------------------------------------
# 5. Convert numeric columns
# ------------------------------------------------------------

numeric_columns = [
    "Age",
    "Salary",
    "Performance_Rating",
    "Experience_Years",
    "Attendance_Percentage"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

# ------------------------------------------------------------
# 6. Handle invalid numeric values
# ------------------------------------------------------------

# Age should be between 18 and 65
df.loc[
    (df["Age"] < 18) | (df["Age"] > 65),
    "Age"
] = np.nan

# Salary should be positive
df.loc[
    df["Salary"] <= 0,
    "Salary"
] = np.nan

# Performance rating should be between 1 and 5
df.loc[
    (df["Performance_Rating"] < 1) |
    (df["Performance_Rating"] > 5),
    "Performance_Rating"
] = np.nan

# Experience should not be negative
df.loc[
    df["Experience_Years"] < 0,
    "Experience_Years"
] = np.nan

# Attendance should be between 0 and 100
df.loc[
    (df["Attendance_Percentage"] < 0) |
    (df["Attendance_Percentage"] > 100),
    "Attendance_Percentage"
] = np.nan

# ------------------------------------------------------------
# 7. Handle missing numeric values
# ------------------------------------------------------------

# Fill missing numeric values using median
for column in numeric_columns:
    median_value = df[column].median()

    df[column] = df[column].fillna(
        median_value
    )

# ------------------------------------------------------------
# 8. Handle missing Department values
# ------------------------------------------------------------

# Fill missing departments using the most frequent department
department_mode = df["Department"].mode()

if not department_mode.empty:
    df["Department"] = df["Department"].fillna(
        department_mode[0]
    )

# ------------------------------------------------------------
# 9. Convert Joining_Date correctly
# ------------------------------------------------------------

# Dates in the raw dataset are in DD-MM-YYYY format
df["Joining_Date"] = pd.to_datetime(
    df["Joining_Date"],
    format="%d-%m-%Y",
    errors="coerce"
)

# Genuine missing dates are retained as NaT
# No artificial joining dates are created

# ------------------------------------------------------------
# 10. Display cleaned dataset information
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("CLEANED DATASET INFORMATION")
print("=" * 60)

print("\nFirst 5 Cleaned Records:")
print(df.head())

print("\nCleaned Dataset Shape:")
print(df.shape)

print("\nFinal Data Types:")
print(df.dtypes)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# ------------------------------------------------------------
# 11. Validate the cleaned dataset
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("DATA VALIDATION")
print("=" * 60)

# Check duplicate Employee IDs
duplicate_ids = df["Employee_ID"].duplicated().sum()

print("\nDuplicate Employee IDs:")
print(duplicate_ids)

# Check attendance range
attendance_valid = df[
    "Attendance_Percentage"
].between(0, 100).all()

print("\nAttendance Valid (0-100):")
print(attendance_valid)

# Check age range
age_valid = df["Age"].between(18, 65).all()

print("\nAge Valid (18-65):")
print(age_valid)

# Check salary
salary_valid = (df["Salary"] > 0).all()

print("\nSalary Valid:")
print(salary_valid)

# Check performance rating
rating_valid = df[
    "Performance_Rating"
].between(1, 5).all()

print("\nPerformance Rating Valid (1-5):")
print(rating_valid)

# Check experience
experience_valid = (
    df["Experience_Years"] >= 0
).all()

print("\nExperience Valid:")
print(experience_valid)

# Check missing values in important columns
important_columns = [
    "Employee_ID",
    "Name",
    "Age",
    "Department",
    "Salary",
    "Performance_Rating",
    "Experience_Years",
    "Attendance_Percentage"
]

important_missing = df[
    important_columns
].isnull().sum().sum()

print("\nMissing Values in Important Columns:")
print(important_missing)

# ------------------------------------------------------------
# 12. Export cleaned dataset
# ------------------------------------------------------------

df.to_csv(
    cleaned_csv_file,
    index=False
)

df.to_excel(
    cleaned_excel_file,
    index=False
)

print("\n" + "=" * 60)
print("DATA CLEANING COMPLETED")
print("=" * 60)

print("\nFinal Number of Records:", len(df))
print("Final Number of Columns:", len(df.columns))

print("\nCSV File Saved:")
print(cleaned_csv_file)

print("\nExcel File Saved:")
print(cleaned_excel_file)

print("\nCleaned dataset exported successfully!")
