"""Step 2.5: OOP Abstraction — Abstract Base Classes (`ABC`) and `@abstractmethod`.

Topics covered:
- Defining an abstract interface with `abc.ABC`
- Enforcing required methods on subclasses using `@abstractmethod`
- Polymorphism: different subclasses (`DogAbstract`, `CatAbstract`) implementing the same interface
"""

from abc import ABC, abstractmethod


class AnimalAbstract(ABC):
    """Abstract base class defining the required interface for all animals."""

    @abstractmethod
    def sound(self):
        """Every concrete subclass must implement `sound()`."""
        pass


class DogAbstract(AnimalAbstract):
    """Concrete implementation of AnimalAbstract for dogs."""

    def sound(self):
        print("Woof woof!")


class CatAbstract(AnimalAbstract):
    """Concrete implementation of AnimalAbstract for cats."""

    def sound(self):
        print("Meow meow!")


if __name__ == "__main__":
    # AnimalAbstract() would raise TypeError because `sound` is abstract
    animals = [DogAbstract(), CatAbstract()]
    for animal in animals:
        animal.sound()
