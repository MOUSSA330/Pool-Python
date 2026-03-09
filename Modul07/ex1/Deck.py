from ex0.Card import Card
from random import shuffle
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard


class Deck:
    def __init__(self):
        self.cards = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        for a in self.cards:
            if a.name == card_name:
                self.cards.remove(a)

    def shuffle(self) -> None:
        shuffle(self.cards)

    def draw_card(self) -> Card:
        return self.cards.pop()

    def get_deck_stats(self) -> dict:
        return {
            "total_cards": len(self.cards),
            "creatures": len(
                [1 for a in self.cards if isinstance(a, CreatureCard)]
            ),
            "spells": len(
                [1 for a in self.cards if isinstance(a, SpellCard)]
            ),
            "artifacts": len(
                [1 for a in self.cards if isinstance(a, ArtifactCard)]
            ),
            "avg_cost": (
                round(
                    sum([a.cost for a in self.cards]) / len(self.cards), 1
                )
                if len((self.cards)) > 0
                else 0
            ),
        }
