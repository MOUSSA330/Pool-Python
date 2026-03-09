class GardenError(Exception):
    """Base exception for all garden-related errors."""
    pass


class PlantError(GardenError):
    """Raised when there is a plant-related error."""
    pass


class WaterError(PlantError):
    """Raised when there is a water-related error."""
    def __str__(self):
         return "Caught GardenError: Not enough water in tank"


class HealthError(WaterError):
    """Raised when a plant health check fails."""
    pass


class GardenManager:
    """Manages garden plants, watering, and health checks."""

    def __init__(self):
        """Initialize the garden with plants list and water tank."""
        self.plants = []
        self.water_tank = 10

    def add_plant(self, name):
        """Add a new plant to the garden."""
        if name == "":
            raise PlantError("Error adding plant: Plant name cannot be empty!")

        plant = {
            "name": name,
            "water": 0,
            "sun": 8
        }

        self.plants.append(plant)
        print(f"Added {name} successfully")

    def water_plants(self):
        """Water all plants in the garden."""
        if self.water_tank <= 0:
            raise WaterError()
        try:
            for plant in self.plants:
                plant["water"] += 5
                self.water_tank -= 1
                print(f"Watering {plant['name']} - success")

        finally:
            print("Closing watering system (cleanup)")

    def check_health(self):
        """Check the health of each plant."""
        for plant in self.plants:
            water = plant["water"]

        if water < 0:
            raise HealthError(f"Error checking {plant['name']}: "
                              f"Water level {water} is too low (min 0)")
        if water > 10:
            raise HealthError(f"Error checking {plant['name']}: "
                              f"Water level {water} is too high (max 10)")

        print(
            f"{plant['name']}: healthy (water: {water}, sun: {plant['sun']})"
        )


print("=== Garden Management System ===")
print()

manager = GardenManager()

print("Adding plants to garden...")
try:
    manager.add_plant("tomato")
    manager.add_plant("lettuce")
    manager.add_plant("")
except PlantError as e:
    print(e)

print("\nWatering plants...")
print("Opening watering system")
try:
    manager.water_plants()
except WaterError as e:
    print(e)

print("\nChecking plant health...")
try:
    manager.check_health()
    manager.plants[1]["water"] = 15
    manager.check_health()
except HealthError as e:
    print(e)

print("\nTesting error recovery...")
try:
    manager.water_tank = 0
    manager.water_plants()
except GardenError as e:
    print(e)
    print("System recovered and continuing...")

print("\nGarden management system test complete!")
