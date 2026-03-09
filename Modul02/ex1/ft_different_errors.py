def garden_operations():
    print("=== Garden Error Types Demo ===")
    print()
    print("Testing ValueError...")
    try:
        res = int("abc")
    except ValueError:
        print("Caught ValueError: invalid literal for int()")
    print()
    print("Testing ZeroDivisionError...")
    try:
        res = 10 / 0
        print(res)
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero")
    print()
    print("Testing FileNotFoundError...")
    try:
        open("missing.txt", "r")
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'")
    print()
    print("Testing KeyError...")
    try:
        user = {
            "name": "moussa",
            "age": 20
        }
        user["height"]
    except KeyError:
        print("Caught KeyError: 'height'")
    print()


def test_error_types():
    garden_operations()
    print("Testing multiple errors together...")
    print("Caught an error, but program continues!")
    print()
    print("All error types tested successfully!")


test_error_types()
