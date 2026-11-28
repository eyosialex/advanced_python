"""Step 1.3: Python Dictionaries — Nested Key-Value Data and Iteration.

Topics covered:
- Storing structured records in nested dictionaries (`dict` of `dict`s)
- Iterating over `.items()` to access both keys and values
- Using conditional filtering (`if` + `continue`) during iteration
"""

# 1. Nested dictionary mapping student IDs to student detail dictionaries
students = {
    "s1": {"name": "Eyosi", "age": 22, "salary": 500},
    "s2": {"name": "Efrem", "age": 23, "salary": 9000},
    "s3": {"name": "Esru", "age": 13, "salary": 900},
}

print(f"Type of students variable: {type(students)}")

# 2. Loop through each student record and skip low-salary entries with `continue`
for student_id, details in students.items():
    if details["salary"] <= 500:
        print(f"{student_id}: Your salary ({details['salary']}) is 500 or less (skipped).")
        continue

    print(f"ID: {student_id}")
    print(f"  Info: {details}")
