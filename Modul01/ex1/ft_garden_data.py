class Plant:
    """Represents a plant with basic attributes."""
    def __init__(self, name, height, age):

        """Initialize a Plant instance."""

        self.name = name
        self.height = height
        self.age = age


print("=== Garden Plant Registry ===")
Rose1 = Plant("Rose", 50, 90)
Rose2 = Plant("Sunflower", 30, 60)
Rose3 = Plant("Cactus", 35, 30)

print(f"{Rose1.name}: {Rose1.height}cm, {Rose1.age} days")
print(f"{Rose2.name}: {Rose2.height}cm, {Rose2.age} days")
print(f"{Rose3.name}: {Rose3.height}cm, {Rose3.age} days")
