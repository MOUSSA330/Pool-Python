class Plant:
    """Represents a plant that can grow and age."""
    def __init__(self, name, height, a_age):
        """Initialize a Plant instance."""
        self.name = name
        self.height = height
        self.a_age = a_age

    def display(self):
        """"this method for display info about Plant."""
        print(f"{self.name}: {self.height}cm, {self.a_age} days old")

    def grow(self):
        """Increase the plant height by 1 cm."""
        self.height = self.height + 1

    def age(self):
        """Increase the plant age by 1 day."""
        self.a_age = self.a_age + 1


Rose1 = Plant("Rose", 25, 30)
print("=== Day 1 ===")
Rose1.display()

growth = 0
day = 1
while day < 7:
    Rose1.grow()
    Rose1.age()
    day += 1
    growth += 1

print(f"=== Day {day} ===")
Rose1.display()
print(f"Growth this week: +{growth}cm")
