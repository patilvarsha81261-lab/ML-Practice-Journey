# Day 13: Pie Charts, Histograms and Scatter Plots

# 1. PIE CHART

subjects = ["Maths", "Science", "English", "Computer"]
marks = [90, 85, 75, 95]

plt.figure(figsize=(6, 6))

plt.pie(
    marks,
    labels=subjects,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Subject Marks Distribution")
plt.show()


# 2. HISTOGRAM

student_marks = [45, 50, 55, 60, 65, 70, 70, 75, 80, 85, 90, 95]

plt.figure(figsize=(7, 5))

plt.hist(
    student_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"
)

plt.title("Distribution of Student Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.grid(axis="y", alpha=0.5)

plt.show()
