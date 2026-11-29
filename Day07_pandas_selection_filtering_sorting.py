import pandas as pd

# Day 7: Pandas Data Selection, Filtering and Sorting

# 1. Create DataFrame
data = {
    "Name": ["Amit", "Riya", "Rahul", "Sneha", "Neha"],
    "Age": [20, 21, 19, 22, 20],
    "Marks": [85, 90, 78, 92, 65]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 2. Select a single column
print("\nNames:")
print(df["Name"])

# 3. Select multiple columns
print("\nName and Marks:")
print(df[["Name", "Marks"]])


# 4. Select rows using loc
print("\nRow using loc:")
print(df.loc[0])

print("\nRows using loc:")
print(df.loc[0:2])

# 5. Select rows using iloc
print("\nRow using iloc:")
print(df.iloc[0])

print("\nFirst 2 rows using iloc:")
print(df.iloc[0:2])

# 6. Filter marks greater than 80
print("\nStudents with marks above 80:")
print(df[df["Marks"] > 80])

# 7. Filter using multiple conditions (AND)
print("\nStudents with marks >= 80 and age >= 20:")
print(df[(df["Marks"] >= 80) & (df["Age"] >= 20)])

# 8. Filter using OR
print("\nStudents with marks > 90 or age < 20:")
print(df[(df["Marks"] > 90) | (df["Age"] < 20)])

# 9. Sort marks ascending
print("\nMarks sorted from low to high:")
print(df.sort_values(by="Marks"))

# 10. Sort marks descending
print("\nMarks sorted from high to low:")
print(df.sort_values(by="Marks", ascending=False))
