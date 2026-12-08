# Day 14: Matplotlib Subplots, Styles and Saving Graphs

import matplotlib.pyplot as plt

# Day 14: Matplotlib Subplots, Styles and Saving Graphs

# Sample data
days = [1, 2, 3, 4, 5]
marks = [45, 55, 65, 75, 90]

students = ["Amit", "Riya", "Rahul", "Sneha", "Neha"]
scores = [85, 90, 78, 92, 65]

study_hours = [1, 2, 3, 4, 5, 6]
performance = [35, 45, 55, 65, 75, 90]

# 1. Set graph style
plt.style.use("ggplot")

# 2. Create figure with multiple subplots
plt.figure(figsize=(12, 8))


# 3. First subplot: Line graph
plt.subplot(2, 2, 1)

plt.plot(days, marks, marker="o", color="blue")

plt.title("Student Performance")
plt.xlabel("Days")
plt.ylabel("Marks")

# 4. Second subplot: Bar chart
plt.subplot(2, 2, 2)

plt.bar(students, scores, color="orange")

plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Scores")

# 5. Third subplot: Scatter plot
plt.subplot(2, 2, 3)

plt.scatter(study_hours, performance, color="green")

plt.title("Study Hours vs Performance")
plt.xlabel("Study Hours")
plt.ylabel("Performance")
# 6. Fourth subplot: Histogram
plt.subplot(2, 2, 4)

plt.hist(scores, bins=5, color="purple", edgecolor="black")

plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")

# 7. Adjust spacing
plt.tight_layout()

# 8. Save graph
plt.savefig("Day14_graphs.png", dpi=300)

# 9. Display all graphs
plt.show()
