# ex4/TournamentCard.py

from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):

    def __init__(self,
                 name: str,
                 cost: int,
                 rarity: str,
                 attack: int,
                 health: int):
        super().__init__(name, cost, rarity)

        self.attack = attack
        self.health = health

        # hado 9iyem iftiradiya ghadi nahtajoha f Tournament
        self.wins = 0
        self.losses = 0
        self.rating = 1200

    def play(self, game_state: dict) -> dict:
        return {"card_played": self.name}

    def attack(self, target) -> dict:
        return {
            "attacker": self.name,
            "target": target,
            "damage": self.attack
        }

    def defend(self, incoming_damage: int) -> dict:
        self.health -= incoming_damage
        return {"remaining_health": self.health}

    def get_combat_stats(self) -> dict:
        return {"attack": self.attack, "health": self.health}

    def calculate_rating(self) -> int:
        return self.rating

    def update_wins(self, wins: int) -> None:
        self.wins += wins

    def update_losses(self, losses: int) -> None:
        self.losses += losses

    def get_rank_info(self) -> dict:
        return {
            "wins": self.wins,
            "losses": self.losses
        }

    def get_interfaces(self) -> list:
        return ["Card", "Combatable", "Rankable"]
