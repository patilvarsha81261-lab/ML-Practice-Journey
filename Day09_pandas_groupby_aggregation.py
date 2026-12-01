import pandas as pd

# Day 9: Pandas GroupBy and Aggregation

# 1. Create DataFrame
data = {
    "Name": ["Amit", "Riya", "Rahul", "Sneha", "Neha", "Raj"],
    "City": ["Pune", "Mumbai", "Pune", "Mumbai", "Satara", "Pune"],
    "Marks": [85, 90, 78, 92, 65, 88],
    "Age": [20, 21, 19, 22, 20, 21]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 2. Group by city and calculate average marks
print("\nAverage marks by city:")
print(df.groupby("City")["Marks"].mean())

# 3. Calculate basic statistics
print("\nOverall Statistics:")
print("Average:", df["Marks"].mean())
print("Total:", df["Marks"].sum())
print("Highest:", df["Marks"].max())
print("Lowest:", df["Marks"].min())
print("Median:", df["Marks"].median())
print("Count:", df["Marks"].count())


# 4. Multiple aggregation functions
print("\nStatistics by city:")
print(df.groupby("City")["Marks"].agg(["mean", "max", "min", "count"]))


# 5. Count students in each city
print("\nStudents in each city:")
print(df.groupby("City")["Name"].count())

# 6. Group by city and calculate average age
print("\nAverage age by city:")
print(df.groupby("City")["Age"].mean())
