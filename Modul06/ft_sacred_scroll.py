import alchemy.elements
import alchemy

print("=== Sacred Scroll Mastery ===\n")

print("Testing direct module access:")
print(f"alchemy.elements.create_fire(): {alchemy.elements.create_fire()}")
print(f"alchemy.elements.create_water(): {alchemy.elements.create_water()}")
print(f"alchemy.elements.create_earth(): {alchemy.elements.create_earth()}")
print(f"alchemy.elements.create_air(): {alchemy.elements.create_air()}")

print("\nTesting package-level access (controlled by __init__.py):")

try:
    print(f"alchemy.create_fire(): {alchemy.create_fire()}")
except AttributeError:
    print("AttributeError - not exposed")

# -------------------------
try:
    print(f"alchemy.create_water(): {alchemy.create_water()}")
except AttributeError:
    print("AttributeError - not exposed")

# ---------------------------
try:
    print("alchemy.create_earth(): ", end="")
    print(alchemy.create_earth())
except AttributeError:
    print("AttributeError - not exposed")
# -------------------

try:
    print("alchemy.create_air(): ", end="")
    print(alchemy.create_air())
except AttributeError:
    print("AttributeError - not exposed")

print("\nPackage metadata:")

print(f"Version :{alchemy.__Version__}")
print(f"Author: {alchemy.__Author__}")
