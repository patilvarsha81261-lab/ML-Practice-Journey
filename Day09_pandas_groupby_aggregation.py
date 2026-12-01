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
