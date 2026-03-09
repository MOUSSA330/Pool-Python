class Plant:
    """Base class representing a generic plant."""
    def __init__(self, name, height, age):
        """Initialize a Plant instance."""
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    """Represents a flower with a color attribute."""
    def __init__(self, name, height, age, color):
        """Initialize a Flower instance, inheriting from Plant."""
        super().__init__(name, height, age)
        self.color = color

    def bloom(self):
        """Simulate the flower blooming."""
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    """Represents a tree with trunk diameter and shade calculation."""
    def __init__(self, name, height, age, trunk_diameter):
        """Initialize a Tree instance, inheriting from Plant."""
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        """Calculate and display the shade provided by the tree."""
        s = 31.2 * (self.height / 100) * (self.trunk_diameter / 100)
        print(f"{self.name} provides {int(s)} square meters of shade")


class Vegetable(Plant):
    """Calculate and display the shade provided by the tree."""
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


print("=== Garden Plant Types ===")
print()
f1 = Flower("Rose", 25, 30, "red")
print(f"{f1.name} (Flower): {f1.height}, {f1.age} days, {f1.color} color")
f1.bloom()
f2 = Flower("Peony", 15, 45, "green")
print()

t1 = Tree("Oak", 500, 1825, 50)
print(f"{t1.name} (Tree): {t1.height}cm, {t1.age} days, ", end="")
print(f"{t1.trunk_diameter}cm diameter")
t1.produce_shade()
t1 = Tree("Alder", 430, 90, 10)
print()

v1 = Vegetable("Tomato", 80, 90, "summer", "c")
print(f"{v1.name} (Vegetable): {v1.height}cm, {v1.age} days, ", end="")
print(f"{v1.harvest_season} harvest")
print(f"{v1.name} is rich in vitamin {v1.nutritional_value}")
v1 = Vegetable("Broccoli", 30, 30, "Winter", "a")
