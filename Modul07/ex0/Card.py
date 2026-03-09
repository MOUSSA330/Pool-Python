from abc import ABC, abstractmethod


class Card(ABC):
    def __init__(self, name: str, cost: int, rarity: str):
        if not isinstance(name, str) or name == "":
            raise ValueError("name must be string")
        if not isinstance(rarity, str) or rarity == "":
            raise ValueError("rarity must be string Common or Legendary")
        if not isinstance(cost, int) or cost < 0:
            raise ValueError("cost must be non-negative integer")
        self.name = name
        self.cost = cost
        self.rarity = rarity

    @abstractmethod
    def play(self, game_state: dict) -> dict:
        pass

    def get_card_info(self) -> dict:
        return {
            "name": self.name,
            "cost": self.cost,
            "rarity": self.rarity
        }

    def is_playable(self, available_mana: int) -> bool:
        return available_mana >= self.cost
