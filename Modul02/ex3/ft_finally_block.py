def water_plants(plant_list):
    """" Simulates a garden watering system."""

    print('Opening watering system')
    try:
        for i in plant_list:
            if type(i) is not str:
                raise TypeError(f"Error: Cannot water {i} - invalid plant!")
            else:
                print(f"Watering {i}")
    except TypeError as e:
        print(e)

    finally:
        print("Closing watering system (cleanup)")
    print("Watering completed successfully!")


print("=== Garden Watering System ===")
print("\nTesting normal watering...")
water_plants(["tomato", "lettuce", "carrots"])
print("\nTesting with error...")
water_plants(["tomato", None, "lettuce", "carrots"])
print("\nCleanup always happens, even with errors!")
