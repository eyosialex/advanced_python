"""Step 2.2: OOP Encapsulation & Private Variables (`_name` vs. `__name`).

Topics covered:
- `_name`: single-underscore convention signaling "internal use"
- `__name`: double-underscore triggering Python name mangling (`_ClassName__name`)
- Accessing private state safely via public getter/setter or display methods
"""


class Person:
    """Demonstrate single-underscore vs. double-underscore attributes."""

    def __init__(self, name, age):
        # Non-public by convention (still directly accessible, but discouraged externally)
        self._name = name

        # Name-mangled private attribute (internally stored as `_Person__age`)
        self.__age = age

    def get_age(self):
        """Public accessor for the private age attribute."""
        return self.__age

    def show_info(self):
        print(f"Name: {self._name}")
        print(f"Age: {self.__age}")


if __name__ == "__main__":
    person = Person("Alex", 20)
    person.show_info()

    # `_name` can be accessed, though the underscore warns it is internal
    print("Accessing _name directly:", person._name)

    # `person.__age` would raise AttributeError because Python mangles it
    # Using the public getter is the clean OOP way:
    print("Accessing via get_age():", person.get_age())

    # Internally, Python stores `__age` as `_Person__age` to prevent accidental subclass clashes
    print("Name-mangled attribute (_Person__age):", person._Person__age)
