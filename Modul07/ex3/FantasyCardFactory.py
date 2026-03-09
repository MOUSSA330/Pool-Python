from ex3.CardFactory import CardFactory
from ex0 import CreatureCard, Card
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard


class FantasyCardFactory(CardFactory):

    def create_creature(self, name_or_power) -> Card:
        return CreatureCard(name_or_power, 5, "Legendary", 3, 5)

    def create_spell(self, name_or_power) -> Card:
        return SpellCard(name_or_power, 3, "Common", "damage")

    def create_artifact(self, name_or_power) -> Card:
        return ArtifactCard(name_or_power, 2, "Legendary", 6, "1 mana per one")

    def create_themed_deck(self, size: int) -> dict:

        cards = []
        cards.append(self.create_creature("Fire Dragon"))
        cards.append(self.create_artifact("Goblin Warrior"))
        cards.append(self.create_spell("Lightning Bolt"))

        return {
            "hand": cards
        }

    def get_supported_types(self) -> dict:
        return {
            "creatures": ["dragon", "goblin"],
            "spells": ["fireball"],
            "artifacts": ["mana_ring"]
        }
