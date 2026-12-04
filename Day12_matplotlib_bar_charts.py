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

# 8. Compare two subjects
maths = [80, 90, 75, 85, 70]
science = [85, 88, 80, 90, 75]

x = range(len(students))
width = 0.35

plt.bar(x, maths, width=width, label="Maths", color="blue")
plt.bar(
    [i + width for i in x],
    science,
    width=width,
    label="Science",
    color="green"
)

plt.title("Maths vs Science Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.xticks([i + width / 2 for i in x], students)
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.show()

