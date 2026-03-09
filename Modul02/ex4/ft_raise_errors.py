def check_plant_health(plant_name, water_level, sunlight_hours):
    """"Checks whether a plant is healthy based on given parameters."""
    if plant_name == "":
        raise ValueError("Error: Plant name cannot be empty!")
    if water_level < 1:
        raise ValueError(
            f"Error: Water level {water_level} is too low (min 1)")
    if water_level > 10:
        raise ValueError(
            f"Error: Water level {water_level} is too high (max 10)")
    if sunlight_hours < 2:
        raise ValueError(
            f"Error: Sunlight hours {sunlight_hours} is too low (min 2)")
    if sunlight_hours > 12:
        raise ValueError(
            f"Error: Sunlight hours {sunlight_hours} is too high (max 12)")
    print(f"Plant '{plant_name}' is healthy!")


def test_plant_checks():
    """"Tests the check_plant_health function with different scenarios."""
    print("=== Garden Plant Health Checker ===")
    print("\nTesting good values...")
    try:
        check_plant_health("tomato", 4, 8)
    except ValueError as e:
        print(e)

    print("\nTesting empty plant name...")
    try:
        check_plant_health("", 5, 6)
    except ValueError as e:
        print(e)

    print("\nTesting bad water level...")
    try:
        check_plant_health("tomato", 30, 4)
    except ValueError as e:
        print(e)

    print("\nTesting bad sunlight hours...")
    try:
        check_plant_health("tomato", 0, 5)
    except ValueError as e:
        print(e)
    print("\nAll error raising tests completed!")


test_plant_checks()
