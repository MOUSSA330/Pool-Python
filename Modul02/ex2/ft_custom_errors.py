class GardenError(Exception):
    """"Base exception class for all garden-related errors."""
    pass


class PlantError(GardenError):
    """"Exception raised for plant-related issues."""
    pass


class WaterError(GardenError):
    """"Exception raised for water-related issues."""
    pass


def ft_custom_errors():
    """"Demonstrate the use of custom garden exception classes."""

    print("=== Custom Garden Errors Demo ===")
    print()
    print("Testing PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as r:
        print("Caught PlantError:", r)
    print()
    print("Testing WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as e:
        print("Caught WaterError:", e)

    print()
    print("Testing catching all garden errors...")
    try:
        raise PlantError("Caught a garden error: The tomato plant is wilting!")
    except GardenError as e:
        print(e)
    try:
        raise WaterError(
            "Caught a garden error: Not enough water in the tank!")
    except GardenError as e:
        print(e)
    print()
    print("All custom error types work correctly!")


ft_custom_errors()
