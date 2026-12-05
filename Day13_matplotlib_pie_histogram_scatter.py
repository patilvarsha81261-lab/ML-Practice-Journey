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
