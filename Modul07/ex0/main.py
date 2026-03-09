from ex0.CreatureCard import CreatureCard

print("=== DataDeck Card Foundation ===\n")
print("Testing Abstract Base Class Design:\n")
try:
    Dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)

    print("CreatureCard Info:")
    print(f"{Dragon.get_card_info()}\n")

    game_state = {"mana": 6}
    print(f"playinf {Dragon.name} with {game_state['mana']} mana available:")

    print(f"playable: {Dragon.is_playable(game_state['mana'])}")
    print(f"Play result: {Dragon.play(game_state)}\n")

    Goblin = CreatureCard("Goblin Warrior", 5, "Legendary", 7, 5)
    print(f"{Dragon.name} attacks {Goblin.name}")
    print(f"Attack result: {Dragon.attack_target(Goblin)}\n")

    print("Testing insufficient mana (3 available):")
    print(f"Playable: {Dragon.is_playable(3)}\n")

    print("Abstract pattern successfully demonstrated!")
except ValueError as e:
    print(e)
