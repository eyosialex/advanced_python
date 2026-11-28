"""Step 2.4: OOP Composition — Building Complex Objects ("Has-A" Relationship).

Topics covered:
- Composition vs. inheritance ("Car has-a Engine" rather than "Car is-a Engine")
- Passing component objects (`Engine`) into a composite object (`Car`)
- Accessing component attributes cleanly through the composite class
"""


class Engine:
    """Component class representing a vehicle engine."""

    def __init__(self, name, engine_type):
        self.name = name
        self.engine_type = engine_type


class Car:
    """Composite class that owns an Engine instance and a driver name."""

    def __init__(self, engine, driver):
        self.engine = engine
        self.driver = driver

    def display(self):
        print("Car Info:")
        print(f"  Engine: {self.engine.name} ({self.engine.engine_type})")
        print(f"  Driver: {self.driver}")


if __name__ == "__main__":
    v8_engine = Engine("V8", "Gasoline")
    car = Car(v8_engine, "Eyosi")
    car.display()
