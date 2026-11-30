# Day 8: Pandas Missing Values and Data Cleaning
import pandas as pd
# 1. Create a dataset with missing values

data = {
    "Name": ["Amit", "Riya", "Rahul", "Sneha", "Neha"],
    "Age": [20, 21, None, 22, 19],
    "Marks": [85, None, 78, 92, 65],
    "City": ["Pune", "Mumbai", None, "Satara", "Kolhapur"]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 2. Check missing values
print("\nMissing values:")
print(df.isnull())

# 3. Count missing values
print("\nMissing value count:")
print(df.isnull().sum())

# 4. Remove rows with missing values
cleaned_df = df.dropna()

print("\nDataFrame after dropna:")
print(cleaned_df)

# 5. Fill missing marks with 0
df["Marks"] = df["Marks"].fillna(0)

print("\nMarks after filling missing values with 0:")
print(df)

# 6. Fill missing age with mean
df["Age"] = df["Age"].fillna(df["Age"].mean())

print("\nAge after filling missing values with mean:")
print(df)

# 7. Check missing values again
print("\nFinal missing value count:")
print(df.isnull().sum())
