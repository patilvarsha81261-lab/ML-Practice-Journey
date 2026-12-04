# Day 12: Matplotlib Bar Charts
import matplotlib.pyplot as plt
students = ["Amit", "Riya", "Rahul", "Sneha", "Neha"]
marks = [85, 90, 78, 92, 65]

# 2. Create vertical bar chart
plt.bar(students, marks, color="skyblue")

# 3. Add title and labels
plt.title("Student Marks Comparison")
plt.xlabel("Students")
plt.ylabel("Marks")

# 4. Add grid
plt.grid(axis="y", linestyle="--", alpha=0.5)

# 5. Display values on top of bars
for i, mark in enumerate(marks):
    plt.text(i, mark + 1, str(mark), ha="center")

    # 6. Display chart
plt.show()

# 7. Create horizontal bar chart
plt.barh(students, marks, color="orange")

plt.title("Horizontal Student Marks Chart")
plt.xlabel("Marks")
plt.ylabel("Students")

plt.show()

