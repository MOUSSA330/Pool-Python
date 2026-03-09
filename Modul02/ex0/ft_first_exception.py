def check_temperature(temp_str):
    """"Validate a temperature value provided as a string."""
    try:
        number = int(temp_str)
    except ValueError:
        raise ValueError(f"Error: '{temp_str}' is not a valid number")
    if number < 0:
        raise ValueError(
            f"Error: {temp_str}°C is too cold for plants (min 0°C)")
    elif number > 40:
        raise ValueError(
            f"Error: {temp_str}°C is too hot for plants (max 40°C)")
    else:
        print(f"Temperature {temp_str}°C is perfect for plants!")


def test_temperature_input():
    """" Test the check_temperature function with various inputs"""
    print("=== Garden Temperature Checker ===")
    print()
    print("Testing temperature: 25")
    try:
        check_temperature("25")
        print()
    except ValueError as e:
        print(e)
    print("Testing temperature: abc")
    try:
        check_temperature("abc")
        print("")
    except ValueError as e:
        print(e)
    print()
    print("Testing temperature: 100")
    try:
        check_temperature("100")
        print()
    except ValueError as e:
        print(e)
    print()
    print("Testing temperature: -50")
    try:
        check_temperature("-50")
        print()
    except ValueError as e:
        print(e)
    print()
    print("All tests completed - program didn't crash!")


test_temperature_input()
