
# Day 10: Pandas CSV Reading and Writing

import pandas as pd

# 1. Create a sample dataset
data = {
    "Name": ["Amit", "Riya", "Rahul", "Sneha", "Neha"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 90, 78, 92, 65],
    "City": ["Pune", "Mumbai", "Pune", "Satara", "Kolhapur"]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 2. Save DataFrame as CSV
df.to_csv("students.csv", index=False)
print("\nStudents CSV file created successfully!")

# 3. Read CSV file
new_df = pd.read_csv("students.csv")

print("\nReading CSV file:")
print(new_df)

# 4. Display first 3 rows
print("\nFirst 3 rows:")
print(new_df.head(3))

# 5. Display last 2 rows
print("\nLast 2 rows:")
print(new_df.tail(2))

# 6. Display dataset information
print("\nDataset Shape:")
print(new_df.shape)

print("\nColumn Names:")
print(new_df.columns)

print("\nDataset Information:")
new_df.info()

# 7. Statistical summary
print("\nStatistical Summary:")
print(new_df.describe())

# 8. Filter students with marks above 80
top_students = new_df[new_df["Marks"] > 80]

print("\nTop Students:")
print(top_students)


# 9. Save filtered data into another CSV
top_students.to_csv("top_students.csv", index=False)

print("\nTop students CSV file created successfully!")
