"""Student model demonstrating simple instance attributes and predicate methods."""


class Student:
    """Represent a university student with academic GPA status."""

    def __init__(self, name, age, department, gpa):
        self.name = name
        self.age = age
        self.department = department
        self.gpa = gpa

    def display(self):
        """Print formatted student profile information."""
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")
        print(f"GPA: {self.gpa}")

    def is_honors(self):
        """Return True when student GPA exceeds 3.5."""
        return self.gpa > 3.5

    def ginuen(self):
        """Backward-compatible alias for `is_honors()`."""
        return self.is_honors()
