"""Reusable CLI input and formatting helpers for the Library Management System."""


def print_section(title: str) -> None:
    """Print a clean section header banner."""
    print(f"\n=== {title} ===")


def prompt_positive_int(prompt_text: str) -> int:
    """Prompt the user repeatedly until a valid positive integer is entered."""
    while True:
        raw_value = input(prompt_text).strip()
        try:
            value = int(raw_value)
            if value > 0:
                return value
            print("Please enter a number greater than 0.")
        except ValueError:
            print(f"Invalid integer '{raw_value}'. Please try again.")
