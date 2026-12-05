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

# 3. SCATTER PLOT

study_hours = [1, 2, 3, 4, 5, 6, 7, 8]
student_scores = [35, 40, 50, 55, 65, 70, 80, 90]

plt.figure(figsize=(7, 5))

plt.scatter(
    study_hours,
    student_scores,
    color="green",
    marker="o"
)

plt.title("Study Hours vs Student Scores")
plt.xlabel("Study Hours")
plt.ylabel("Student Scores")
plt.grid(True)

plt.show()


# 4. SCATTER PLOT WITH DIFFERENT COLOR

plt.figure(figsize=(7, 5))

plt.scatter(
    study_hours,
    student_scores,
    color="red",
    s=100,
    alpha=0.7
)

plt.title("Relationship Between Study Hours and Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")

plt.show()

