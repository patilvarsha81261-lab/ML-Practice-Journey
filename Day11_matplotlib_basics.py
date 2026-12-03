# Day 11: Matplotlib Basics

import matplotlib.pyplot as plt

# 1. Create data
days = [1, 2, 3, 4, 5]
marks = [45, 55, 65, 75, 90]

# 2. Create line graph
plt.plot(days, marks, color="blue", marker="o", linestyle="-")

# 3. Add title
plt.title("Student Performance")

# 4. Add axis labels
plt.xlabel("Days")
plt.ylabel("Marks")

# 5. Add grid
plt.grid(True)

# 6. Add legend
plt.legend(["Student Marks"])

# 7. Display graph
plt.show()
