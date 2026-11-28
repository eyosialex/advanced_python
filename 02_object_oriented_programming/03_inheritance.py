"""Step 2.3: OOP Inheritance — Extending a Base Class with `super()`.

Topics covered:
- Defining a parent/base class (`Animal`)
- Inheriting from a parent class (`Dog(Animal)`)
- Calling `super().__init__(...)` to reuse parent initialization
- Overriding methods (`display`) for specialized behavior
"""


class Animal:
    """Base class representing general animal traits."""

    def __init__(self, movement_type, sound):
        self.movement_type = movement_type
        self.sound = sound

    def display(self):
        print(f"Animal Info - Movement: {self.movement_type}, Sound: {self.sound}")


class Dog(Animal):
    """Subclass of Animal adding breed information."""

    def __init__(self, movement_type, sound, breed):
        # Initialize shared attributes via the parent class constructor
        super().__init__(movement_type, sound)
        self.breed = breed

    def display(self):
        print(
            f"Dog Info - Breed: {self.breed}, "
            f"Movement: {self.movement_type}, Sound: {self.sound}"
        )


if __name__ == "__main__":
    generic_animal = Animal("walk", "grunt")
    generic_animal.display()

    bulldog = Dog("run", "bark", "Bulldog")
    bulldog.display()
