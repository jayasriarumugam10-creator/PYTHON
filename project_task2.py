import pandas as pd
import matplotlib.pyplot as plt

# 1. DATA - Intha description ku naaney create pannen
data = {
    'StudentID': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
    'Name': ['Arun', 'Priya', 'Kavin', 'Divya', 'Suresh', 'Meena', 'Rahul', 'Anu', 'Vijay', 'Sneha', 'Karthik', 'Lakshmi', 'Manoj', 'Deepa', 'Arjun'],
    'Department': ['CSE', 'ECE', 'CSE', 'EEE', 'ECE', 'CSE', 'EEE', 'ECE', 'CSE', 'EEE', 'CSE', 'ECE', 'EEE', 'CSE', 'ECE'],
    'Marks': [85, 92, 78, 88, 75, 95, 72, 89, 81, 94, 76, 90, 83, 87, 79],
    'StudyHours': [4, 6, 3, 5, 4, 7, 2, 5, 4, 6, 3, 5, 4, 5, 3]
}

# 2. DATAFRAME create panrom
df = pd.DataFrame(data)

print("CREATE A DATA & DATA FRAME")
print(df.head())
print("\nShape:", df.shape)
print("\nColumns:", df.columns.tolist())

# 3. HISTOGRAM of Marks
plt.figure(figsize=(7, 4))
plt.hist(df['Marks'], bins=5, color='skyblue', edgecolor='black')
plt.title('Histogram - Distribution of Student Marks')
plt.xlabel('Marks')
plt.ylabel('Number of Students')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# 4. BAR CHART - Average Marks by Department
avg_marks = df.groupby('Department')['Marks'].mean()
print("\nAverage Marks by Department:")
print(avg_marks)

plt.figure(figsize=(7, 4))
plt.bar(avg_marks.index, avg_marks.values, color=['skyblue', 'lightgreen', 'orange'], edgecolor='black')
plt.title('Bar Chart - Average Marks by Department')
plt.xlabel('Department')
plt.ylabel('Average Marks')
plt.ylim(0, 100)
plt.tight_layout()
plt.show()

# 5. SCATTER PLOT - StudyHours against Marks
plt.figure(figsize=(7, 4))
plt.scatter(df['StudyHours'], df['Marks'], color='red', s=80)
plt.title('Scatter Plot - Study Hours vs Marks')
plt.xlabel('Study Hours')
plt.ylabel('Marks')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# 6. BOX PLOT - Marks to inspect spread and outliers
plt.figure(figsize=(7, 4))
plt.boxplot(df['Marks'], patch_artist=True)
plt.title('Box Plot - Marks Spread and Outliers')
plt.ylabel('Marks')
plt.tight_layout()
plt.show()