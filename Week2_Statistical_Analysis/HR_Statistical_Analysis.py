
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import os

# Create output folders
os.makedirs("graphs", exist_ok=True)
os.makedirs("output", exist_ok=True)

# Load cleaned HR dataset
# Get current Python file location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Locate CSV file
file_path = os.path.join(
    BASE_DIR,
    "Dataset",
    "HR_Employee_Cleaned_Data.csv"
)

# Load dataset
df = pd.read_csv(file_path)
print("HR STATISTICAL ANALYSIS")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDataset Information:")
df.info()

# =====================================
# STEP 6: DESCRIPTIVE STATISTICAL ANALYSIS
# =====================================

# Select numerical columns
numeric_columns = [
    "Age",
    "Salary",
    "Performance_Rating",
    "Experience_Years",
    "Attendance_Percentage"
]

# Calculate descriptive statistics
descriptive_stats = df[numeric_columns].describe()

# Calculate additional statistical measures
descriptive_stats.loc["Median"] = df[numeric_columns].median()

descriptive_stats.loc["Mode"] = (
    df[numeric_columns].mode().iloc[0]
)

descriptive_stats.loc["Variance"] = (
    df[numeric_columns].var()
)

descriptive_stats.loc["Skewness"] = (
    df[numeric_columns].skew()
)

# Display results
print("\n================================")
print("DESCRIPTIVE STATISTICAL ANALYSIS")
print("================================")

print(descriptive_stats)

# Create output folder
output_folder = os.path.join(BASE_DIR, "Output")
os.makedirs(output_folder, exist_ok=True)

# Export results to CSV
descriptive_stats.to_csv(
    os.path.join(output_folder, "descriptive_statistics.csv")
)

print("\nDescriptive statistics saved successfully!")

# =====================================
# STEP 7.1: SALARY DISTRIBUTION HISTOGRAM
# =====================================

os.makedirs(
    os.path.join(BASE_DIR, "Graphs"),
    exist_ok=True
)

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="Salary",
    kde=True,
    bins=10
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Graphs", "salary_histogram.png")
)

plt.show()
plt.close()

print("Salary Histogram Created Successfully!")

# =====================================
# STEP 7.2: EXPERIENCE BOX PLOT
# =====================================

plt.figure(figsize=(8, 5))

sns.boxplot(
    x=df["Experience_Years"]
)

plt.title("Employee Experience Distribution")
plt.xlabel("Experience (Years)")

plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "Graphs", "experience_boxplot.png")
)

plt.show()
plt.close()

print("Experience Box Plot Created Successfully!")

# =====================================
# STEP 7.3: ATTENDANCE VS PERFORMANCE
# =====================================

plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Attendance_Percentage",
    y="Performance_Rating"
)

plt.title("Attendance vs Performance")
plt.xlabel("Attendance Percentage")
plt.ylabel("Performance Rating")

plt.tight_layout()

plt.savefig(
    os.path.join(
        BASE_DIR,
        "Graphs",
        "attendance_performance_scatter.png"
    )
)

plt.show()
plt.close()

print("Attendance Scatter Plot Created Successfully!")

# =====================================
# STEP 7.4: CORRELATION HEATMAP
# =====================================

plt.figure(figsize=(10, 7))

correlation = df[numeric_columns].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("HR Metrics Correlation Heatmap")

plt.tight_layout()

plt.savefig(
    os.path.join(
        BASE_DIR,
        "Graphs",
        "correlation_heatmap.png"
    )
)

plt.show()
plt.close()

print("Correlation Heatmap Created Successfully!")

# =====================================
# STEP 8: CORRELATION ANALYSIS
# =====================================

print("\n================================")
print("CORRELATION ANALYSIS")
print("================================")

correlation_pairs = [
    ("Attendance_Percentage", "Performance_Rating"),
    ("Experience_Years", "Performance_Rating"),
    ("Salary", "Performance_Rating"),
    ("Age", "Experience_Years")
]

correlation_results = []

for col1, col2 in correlation_pairs:

    # Pearson correlation
    pearson_r, pearson_p = stats.pearsonr(
        df[col1], df[col2]
    )

    # Spearman correlation
    spearman_r, spearman_p = stats.spearmanr(
        df[col1], df[col2]
    )

    correlation_results.append({
        "Variable_1": col1,
        "Variable_2": col2,
        "Pearson_Correlation": pearson_r,
        "Pearson_P_Value": pearson_p,
        "Spearman_Correlation": spearman_r,
        "Spearman_P_Value": spearman_p
    })

    print(f"\n{col1} vs {col2}")
    print("Pearson Correlation:", round(pearson_r, 4))
    print("Pearson P-value:", round(pearson_p, 4))
    print("Spearman Correlation:", round(spearman_r, 4))
    print("Spearman P-value:", round(spearman_p, 4))

# Convert results into DataFrame
correlation_df = pd.DataFrame(correlation_results)

# Save results
correlation_df.to_csv(
    os.path.join(
        BASE_DIR,
        "Output",
        "correlation_analysis.csv"
    ),
    index=False
)

print("\nCorrelation analysis saved successfully!")

# =====================================
# STEP 9: HYPOTHESIS TESTING
# =====================================

print("\n================================")
print("HYPOTHESIS TESTING")
print("================================")

# Define variables
attendance = df["Attendance_Percentage"]
performance = df["Performance_Rating"]

# Spearman correlation test
correlation, p_value = stats.spearmanr(
    attendance,
    performance
)

# Significance level
alpha = 0.05

print("\nHypothesis:")
print("H0: No significant relationship exists.")
print("H1: A significant relationship exists.")

print("\nSpearman Correlation:", round(correlation, 4))
print("P-value:", round(p_value, 4))

if p_value < alpha:
    print("\nResult: Reject the Null Hypothesis.")
    print("There is a statistically significant relationship.")
else:
    print("\nResult: Fail to reject the Null Hypothesis.")
    print("There is insufficient evidence of a significant relationship.")

# Save hypothesis test results
hypothesis_results = pd.DataFrame({
    "Test": ["Spearman Correlation"],
    "Correlation": [correlation],
    "P_Value": [p_value],
    "Significance_Level": [alpha],
    "Conclusion": [
        "Significant relationship"
        if p_value < alpha
        else "No statistically significant relationship"
    ]
})

hypothesis_results.to_csv(
    os.path.join(
        BASE_DIR,
        "Output",
        "hypothesis_test_results.csv"
    ),
    index=False
)

print("\nHypothesis test results saved successfully!")
