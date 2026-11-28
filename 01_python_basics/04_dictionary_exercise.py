"""Step 1.4: Dictionary Exercise — Student Score Aggregation and Grading.

Topics covered:
- Storing lists of numeric values inside a dictionary
- Computing per-student averages using `sum()` and `len()`
- Assigning letter/descriptive grades with `if / elif / else`
- Accessing the most recent score via negative indexing (`scores[-1]`)
"""

# Dictionary mapping each student name to a list of exam scores
students = {
    "Fahmi": [85, 90, 78],
    "Eyoba": [72, 68, 75],
    "Gech": [45, 52, 48],
    "Deva": [95, 92, 98],
    "Manish": [60, 65, 70],
}

print("Student Data:", students)
print("-" * 55)

# Evaluate every student's average score and grade
for name, scores in students.items():
    average = sum(scores) / len(scores)

    if average >= 90:
        grade = "Very Good"
    elif average >= 80:
        grade = "Good"
    else:
        grade = "Needs Improvement"

    print(f"Name: {name:<8} | Average: {average:6.2f} | Grade: {grade}")
    print(f"  Last Score: {scores[-1]}")
