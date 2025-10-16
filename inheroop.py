# Object-Oriented Programming (OOP) Principles:

class Vehicle:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.__year = year     # Private
        self._speed = 0        # Protected

    def start_engine(self):
        print(f"{self.make} {self.model} engine started.")

    def accelerate(self, amount):
        self._speed += amount
        print(f"{self.make} {self.model} speed: {self._speed} km/h")

    def get_year(self):
        return self.__year


class Car(Vehicle):
    def __init__(self, make, model, year, doors):
        super().__init__(make, model, year)
        self.doors = doors

    def honk(self):
        print(f"{self.make} {self.model} goes 'Beep Beep!'")

    def accelerate(self, amount):  # Polymorphism
        self._speed += amount * 1.2
        print(f"Car {self.make} {self.model} speed: {self._speed} km/h")


class Motorcycle(Vehicle):
    def __init__(self, make, model, year, style):
        super().__init__(make, model, year)
        self.style = style

    def wheelie(self):
        print(f"{self.make} {self.model} pops a wheelie!")

    def accelerate(self, amount):  # Polymorphism
        self._speed += amount * 1.5
        print(f"Motorcycle {self.make} {self.model} speed: {self._speed} km/h")


def demonstrate_acceleration(vehicle, amount):
    vehicle.accelerate(amount)


if __name__ == "__main__":
    # Create objects
    v = Vehicle("Generic", "Model X", 2020)
    c = Car("Toyota", "Camry", 2022, 4)
    m = Motorcycle("Harley-Davidson", "Fat Boy", 2021, "Cruiser")

    # Encapsulation
    print(f"Vehicle year: {v.get_year()}")
    print(f"Car year: {c.get_year()}")

    # Inheritance
    v.start_engine()
    c.start_engine()
    m.start_engine()

    # Subclass behavior
    c.honk()
    m.wheelie()

    # Polymorphism
    print("\n--- Demonstrating Polymorphism ---")
    for vehicle in [v, c, m]:
        demonstrate_acceleration(vehicle, 20)
