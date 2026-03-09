import math


def distance_3d(p1, p2):
    """" Calculate the Euclidean distance between two points in 3D space."""
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)


def parse_position(s):
    """" Parse a string of coordinates into a 3D position tuple. """
    try:
        parts = s.split(",")
        x = int(parts[0])
        y = int(parts[1])
        z = int(parts[2])
        return (x, y, z)

    except ValueError as e:
        print("Error parsing coordinates:", e)
        print("Error details - Type:", type(e).__name__ + ",", "Args:", e)


print("=== Game Coordinate System ===")

position = (10, 20, 5)
print("\nPosition created:", position)

origin = (0, 0, 0)
dist = distance_3d(origin, position)
print(f"Distance between {origin} and {position}: {dist:.2f}")

print('\nParsing coordinates: "3,4,0"')
parsed = parse_position("3,4,0")
if parsed:
    print("Parsed position:", parsed)
    print(f"Distance between {origin} and"
          " {parsed}: {distance_3d(origin, parsed)}")

print('\nParsing invalid coordinates: "abc,def,ghi"')
parse_position("abc,def,ghi")

print("\nUnpacking demonstration:")
x, y, z = (3, 4, 0)
print(f"Player at x={x}, y={y}, z={z}")
print(f"Coordinates: X={x}, Y={y}, Z={z}")
