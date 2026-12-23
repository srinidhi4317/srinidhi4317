"""
Beginner plotting examples for my ML learning journey.

Install Matplotlib if needed:
    python -m pip install matplotlib

Run:
    python plot_examples.py
"""

import matplotlib.pyplot as plt

# Example data (plain Python lists)
students = ["A", "B", "C", "D", "E"]
marks = [65, 78, 82, 90, 72]
study_hours = [1, 2, 3, 4, 5]
scores = [55, 63, 70, 85, 92]

# 1. Bar chart: compare values across categories
plt.figure()
plt.bar(students, marks)
plt.title("Marks by Student")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()

# 2. Histogram: see the distribution of numerical values
plt.figure()
plt.hist(marks, bins=5, edgecolor="black")
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# 3. Scatter plot: inspect the relationship between two variables
plt.figure()
plt.scatter(study_hours, scores)
plt.title("Study Hours vs Scores")
plt.xlabel("Study Hours")
plt.ylabel("Scores")
plt.tight_layout()
plt.show()

# 4. Line plot: show change across an ordered sequence
plt.figure()
plt.plot(study_hours, scores, marker="o")
plt.title("Scores Across Study Hours")
plt.xlabel("Study Hours")
plt.ylabel("Scores")
plt.tight_layout()
plt.show()

# 5. Box plot: inspect spread and possible outliers
plt.figure()
plt.boxplot(marks)
plt.title("Spread of Marks")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()
