class Plant:
    """Represents a plant with initial properties."""
    def __init__(self, name, height, age):
        """Initialize a Plant instance with starting values."""
        self.name = name
        self.height = height
        self.age = age

    def display(self):
        """Display the plant's creation information."""
        print(f"Created: {self.name} ({self.height}cm, {self.age} days)")


plants = [
    Plant("Rose", 25, 30),
    Plant("Oak", 200, 365),
    Plant("Cactus", 5, 90),
    Plant("fern", 15, 120),
    Plant("Sunflower", 12, 201),
]

count = 0
while count < 5:
    plants[count].display()
    count += 1

print()
print(f"Total plants created: {count}")
