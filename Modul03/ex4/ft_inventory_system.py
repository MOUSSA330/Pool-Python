alice = {
    "sword": {
        "type": "weapon",
        "rarity": "rare",
        "quantity": 1,
        "value": 500,
    },
    "potion": {
        "type": "consumable",
        "rarity": "common",
        "quantity": 5,
        "value": 50,
    },
    "shield": {
        "type": "armor",
        "rarity": "uncommon",
        "quantity": 1,
        "value": 200,
    }
}

print("=== Player Inventory System ===")

for a, b in alice.items():
    total = b['quantity'] * b['value']
    print(f"{a} ({b['type']}, {b['rarity']}): {b['quantity']}x @ {b['value']}"
          f" = {total} gold")
print()
inventory_value = 0
item_count = 0

for k in alice.values():
    inventory_value = inventory_value + (k["value"] * k["quantity"])
    item_count = item_count + k["quantity"]

print(f"Inventory value: {inventory_value} gold")
print(f"Item count: {item_count} items")


categories = {}

for i in alice.values():
    t = i["type"]
    categories[t] = categories.get(t, 0) + i["quantity"]

flag = True
print("Categories: ", end="")
for a, b in categories.items():
    if not flag:
        print(", ", end="")
    print(f"{a}({b})", end="")
    flag = False
print()
print()


print("=== Transaction: Alice gives Bob 2 potions ==")

bob = {
    "potion": {
        "type": "consumable",
        "rarity": "common",
        "quantity": 0,
        "value": 50,
    },
    "magic_ring": {
        "type": "weapon",
        "rarity": "rare",
        "quantity": 1,
        "value": 500,
    },
}

if alice["potion"]["quantity"] >= 2:
    alice["potion"]["quantity"] = alice["potion"]["quantity"] - 2
    bob["potion"]["quantity"] = bob["potion"]["quantity"] + 2
    print("Transaction successful!")
else:
    print("Transaction failed!")

print("\n=== Updated Inventories ===")
print(f"Alice potions: {alice['potion']['quantity']}")
print(f"Alice potions: {bob['potion']['quantity']}")


print("\n=== Inventory Analytics ===")

total_alice = 0
total_bob = 0

for f in bob.values():
    total_bob = total_bob + (f["value"] * f["quantity"])

for k in alice.values():
    total_alice = total_alice + (k["value"] * k["quantity"])

if total_alice > total_bob:
    print(f"Most valuable player: Alice ({total_alice} gold )")
else:
    print(f"Most valuable player: Bob ({total_bob} gold )")

item_alice = 0
item_bob = 0

for t in alice.values():
    item_alice += t["quantity"]

for t in bob.values():
    item_bob += t["quantity"]

if item_alice > item_bob:
    print(f"Most items: Alice ({item_alice} items)")
else:
    print(f"Most items: Bob ({item_bob} items) ")

arr = []
for item_name, item_data in alice.items():
    if item_data["rarity"] == "rare":
        arr.append(item_name)

for item_name, item_data in bob.items():
    if item_data["rarity"] == "rare":
        arr.append(item_name)

print("Rarest items:", ", ".join(arr))
