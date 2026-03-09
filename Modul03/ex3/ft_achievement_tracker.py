print("=== Achievement Tracker System ===")

alice = {"first_kill", "level_10", "treasure_hunter", "speed_demon"}
bob = {"first_kill", "level_10", "boss_slayer", "collector"}
charlie = {"level_10", "treasure_hunter", "boss_slayer", "speed_demon",
           "perfectionist"}

print("\nPlayer alice achievements: ", alice)
print("Player bob achievements: ", bob)
print("Player charlie achievements: ", charlie)

print("\n=== Achievement Analytics ===")
all_achievements = alice.union(bob, charlie)
len_a = (len(all_achievements))
commom_all = alice.intersection(bob, charlie)

print("All unique achievements: ", all_achievements)
print("Total unique achievements: ", len_a)

print("\nCommon to all players: ", commom_all)

rare = set()

for i in all_achievements:
    count = 0
    if i in alice:
        count = count + 1
    if i in bob:
        count = count + 1
    if i in charlie:
        count = count + 1

    if count == 1:
        rare.add(i)

print("Rare achievements (1 player): ", rare)

print("\nAlice vs Bob common:", alice.intersection(bob))
print("Alice unique: ", alice.difference(bob))
print("Bob unique: ", bob.difference(alice))
