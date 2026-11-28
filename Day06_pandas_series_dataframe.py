import pandas as pd

# Day 6: Pandas Series and DataFrame Basics

# 1. Create a Series
marks = pd.Series([85, 90, 78, 92, 88])
print("Series:")
print(marks)

# 2. Create a DataFrame
data = {
    "Name": ["Amit", "Riya", "Rahul", "Sneha"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 90, 78, 92]
}

df = pd.DataFrame(data)

print("\nDataFrame:")
print(df)

# 3. Access a single column
print("\nNames:")
print(df["Name"])

print("\nMarks:")
print(df["Marks"])

# 4. Access multiple columns
print("\nName and Marks:")
print(df[["Name", "Marks"]])

# 5. Display first 2 rows
print("\nFirst 2 rows:")
print(df.head(2))

# 6. Display last 2 rows
print("\nLast 2 rows:")
print(df.tail(2))

# 7. DataFrame shape
print("\nShape:")
print(df.shape)

# 8. Column names
print("\nColumns:")
print(df.columns)

# 9. Data types
print("\nData types:")
print(df.dtypes)
