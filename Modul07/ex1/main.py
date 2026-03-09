from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck


print("=== DataDeck Deck Builder ===\n")
print("Building deck with different card types...")

spell = SpellCard("Lightning Bolt", 3, "Common", "damage")
artifact = ArtifactCard("Mana Crystal", 2, "Legendary", 6, "+1 mana per turn")
creature = CreatureCard("Fire Dragon", 5, "Legendary", 3, 6)

deck = Deck()

deck.add_card(spell)
deck.add_card(artifact)
deck.add_card(creature)


print(deck.get_deck_stats())

print("\nDrawing and playing cards:\n")
game_state = {"mana": 20}
typs = ["Spell", "Artifact", "Creature"]
i = 0

for a in deck.cards:
    print(f"Drew: {a.name} ({typs[i]})")
    print(f"Play result: {a.play(game_state)}\n")
    i = i + 1

print("Polymorphism in action: Same interface, different card behaviors!")
