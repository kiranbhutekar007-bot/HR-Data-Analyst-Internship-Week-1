# HR Data Analyst Internship – Week 1

## Project Title
HR Employee Data Cleaning and Preparation

## Objective
The objective of this project is to collect, clean, prepare and validate an HR employee dataset using Python and Pandas.

## Tools and Technologies
- Python
- Pandas
- NumPy
- Microsoft Excel
- Visual Studio Code
- GitHub

## Dataset
The dataset contains employee information such as Employee ID, Name, Age, Gender, Department, Job Role, Joining Date, Salary, Performance Rating, Experience and Attendance Percentage.

## Data Cleaning Activities
- Inspected the raw HR dataset.
- Identified missing values.
- Removed duplicate records.
- Converted columns into appropriate data types.
- Handled invalid age, salary, performance rating, experience and attendance values.
- Imputed missing numeric values using median.
- Filled missing department values using mode.
- Converted joining dates into datetime format.
- Validated the cleaned dataset.

## Results
The original dataset contained 156 records and 11 columns. After removing 6 duplicate records, the cleaned dataset contained 150 records and 11 columns.

The cleaned dataset was validated for duplicate Employee IDs, attendance range, age range, salary, performance rating and experience.

Six joining dates were genuinely missing in the raw dataset and were retained as missing values.

## Project Files
- HR_Data_Cleaning.py
- HR_Employee_Raw_Data.csv
- HR_Employee_Cleaned_Data.csv
- HR_Employee_Cleaned_Data.xlsx

## Conclusion
The HR employee dataset was successfully cleaned and validated using Python. The cleaned data was exported into CSV and Excel formats for further HR data analysis.
