from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical
from ex2.EliteCard import EliteCard


print("=== DataDeck Ability System ===\n")

lst_classes = [Card, Combatable, Magical]

print(f"{EliteCard.__name__} capabilities:")

for a in lst_classes:
    methods = [
        m for m in dir(a) if callable(getattr(a, m)) and not m.startswith("_")
        ]
    print(f"- {a.__name__}: {methods}")

elite_card_1 = EliteCard("Arcane Warrior", 3, "Legendary")
elite_card_2 = EliteCard("Enemy", 3, "Legendary")

print(f"\nPlaying {elite_card_1.name} (Elite Card):\n")

print("Combat phase:")
print(f"Attack result: {elite_card_1.attack(elite_card_2)}")
print(f"Defense result: {elite_card_1.defend(5)}")

print("\nMagic phase:")
mana_result = elite_card_1.channel_mana(3)
spell_result = elite_card_1.cast_spell("Fireball", ["Enemy1", "Enemy2"])
print(f"Spell cast: {spell_result}")

print("Combat phase:")
print(f"Mana channel: {mana_result}\n")
print("Multiple interface implementation successful!")
