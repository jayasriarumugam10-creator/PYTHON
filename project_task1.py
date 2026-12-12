import pandas as pd

# 1. DATA create panrom
data = {
    'StudentID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
    'Name': ['Arun', 'Priya', 'Kavin', 'Divya', 'Suresh', 'Meena', 'Rahul', 'Anu', 'Vijay', 'Sneha', 'Karthik', 'Lakshmi'],
    'Age': [18, 19, 18, 20, 19, 18, 21, 19, 20, 18, 19, 20],
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female'],
    'Math_Score': [85, 92, 78, 88, None, 95, 72, 89, 81, 94, 76, 90],
    'English_Score': [80, 88, 75, 90, 82, 91, 70, 85, 78, 92, 74, 89],
    'Science_Score': [82, 90, 77, 85, 79, 93, 71, 88, 80, 91, 75, 87],
    'Attendance_Percent': [92, 95, 88, 94, 90, 98, 85, 93, 89, 96, 87, 95],
    'Study_Hours': [4, 6, 3, 5, 4, 7, 2, 5, 4, 6, 3, 5]
}

# 2. DATAFRAME create panrom
df = pd.DataFrame(data)

print("CREATE A DATA & DATA FRAME")

# 3. INSPECT THE DATA - Task 1
print("\n1. First 5 Rows:")
print(df.head())

print("\n2. Shape (Rows, Columns):", df.shape)

print("\n3. Column Names:")
print(df.columns.tolist())

print("\n4. Data Types & Non-Null Counts:")
print(df.info())

print("\n5. Missing Values:")
print(df.isnull().sum())
print("Total Missing:", df.isnull().sum().sum())

print("\n6. Duplicate Rows:", df.duplicated().sum())

print("\n7. Descriptive Statistics:")
print(df.describe())

print("\n8. Unique Values:")
print(df.nunique())