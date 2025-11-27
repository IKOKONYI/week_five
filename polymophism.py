class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement move()")

class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing ⛵"

# Polymorphism in action
def demonstrate_movement(vehicles):
    for v in vehicles:
        print(f"{v.__class__.__name__}: {v.move()}")

if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat()]
    demonstrate_movement(vehicles)
    # Expected output:
    # Car: Driving 🚗
    # Plane: Flying ✈️
    # Boat: Sailing ⛵
