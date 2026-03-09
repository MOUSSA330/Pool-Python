class SecurePlant:
    """Represents a plant with protected attributes and controlled access."""
    def __init__(self, name):
        """Initialize a SecurePlant with default height and age."""
        self.name = name
        self._height = 0
        self._age = 0

    def set_height(self, value):
        """Set the plant's height if the value is valid."""

        if value < 0:
            print(f"Invalid operation attempted: height {value}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self._height = value
            print(f"Height updated: {self._height}cm [OK]")

    def set_age(self, value):
        """Set the plant's age if the value is valid."""

        if value < 0:
            print(f"Invalid operation attempted: age {value} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self._age = value
            print(f"Age updated: {self._age} days [OK]")

    def get_age(self):
        """Return the current age of the plant."""
        return self._age

    def get_height(self):
        """Return the current height of the plant."""
        return self._height


print("=== Garden Security System ===")
p1 = SecurePlant("Rose")
print(f"Plant created: {p1.name}")
p1.set_height(25)
p1.set_age(30)
print()
p1.set_height(-5)
print()
print(f"Current plant: {p1.name} ({p1.get_height()}cm, {p1.get_age()} days)")
