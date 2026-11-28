"""Step 2.1: OOP Classes and Objects — Class Attributes vs. Instance Attributes.

Topics covered:
- Defining a class with `__init__` constructor
- Class attributes (`kind`, shared across all instances)
- Instance attributes (`name`, `age`, `tricks`, unique per object)
- Instance methods (`bark`, `add_trick`)
"""


class Dog:
    """Represent a dog with a shared species attribute and per-instance state."""

    # Class attribute: shared by every Dog instance
    kind = "canine"

    def __init__(self, name, age):
        # Instance attributes: stored separately on each Dog object
        self.name = name
        self.age = age
        self.tricks = []  # Create mutable list inside __init__ so instances don't share it

    def bark(self):
        print(f"{self.name} ({self.kind}, age {self.age}) says Woof!")

    def add_trick(self, trick):
        self.tricks.append(trick)


if __name__ == "__main__":
    dog1 = Dog("Fido", 3)
    dog2 = Dog("Buddy", 5)

    dog1.bark()
    dog2.bark()

    dog1.add_trick("roll over")
    dog2.add_trick("play dead")

    print(f"{dog1.name}'s tricks:", dog1.tricks)
    print(f"{dog2.name}'s tricks:", dog2.tricks)
