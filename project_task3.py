import pandas as pd

# 1. DATA
data = {
    'StudentID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
    'Name': ['Arun', 'Priya', 'Kavin', 'Divya', 'Suresh', 'Meena', 'Rahul', 'Anu', 'Vijay', 'Sneha', 'Karthik', 'Lakshmi', 'Manoj', 'Deepa', 'Arjun'],
    'Department': ['CSE', 'ECE', 'CSE', 'EEE', 'ECE', 'CSE', 'EEE', 'ECE', 'CSE', 'EEE', 'CSE', 'ECE', 'EEE', 'CSE', 'ECE'],
    'StudyHours': [4, 6, 3, 5, 4, 7, 2, 5, 4, 6, 3, 5, 4, 5, 3],
    'Attendance': [92, 95, 88, 94, 90, 98, 85, 93, 89, 96, 87, 95, 91, 92, 88],
    'AssignmentScore': [82, 90, 75, 88, 79, 93, 70, 86, 80, 91, 74, 89, 81, 85, 77],
    'Marks': [85, 92, 78, 88, 75, 95, 72, 89, 81, 94, 76, 90, 83, 87, 79]
}

# 2. DATAFRAME
df = pd.DataFrame(data)
print(df)

# 3. Correlation Matrix - Photo la irukka code
print("\n1. Correlation Matrix:")
print(df[['StudyHours', 'Attendance', 'AssignmentScore', 'Marks']].corr())

# 4. Compare Average Marks across Departments - Photo la irukka code
print("\n2. Average Marks by Department:")
print(df.groupby('Department')['Marks'].agg(['count', 'mean', 'median']))

# 5. StudyHours and Attendance associated with Marks ah?
print("\n3. Association with Marks:")
print("StudyHours vs Marks:", df['StudyHours'].corr(df['Marks']))
print("Attendance vs Marks:", df['Attendance'].corr(df['Marks']))
print("AssignmentScore vs Marks:", df['AssignmentScore'].corr(df['Marks']))

# 6. Unusual Observations
print("\n4. Unusual Observations:")
print(df.nsmallest(2, 'Marks'))
print(df.nlargest(1, 'Marks'))

# 7. Three Findings + One Limitation
print("\n5. Findings:")
print("Finding 1: StudyHours adhigam na Marks um adhigam - Positive correlation")
print("Finding 2: Attendance adhigam na Marks um adhigam - Positive correlation")
print("Finding 3: AssignmentScore ku Marks kooda romba strong relation irukku")
print("Limitation: Idhu 15 students oda chinna sample dhan, full college ku generalize panna mudiyadhu")