from ex0.Card import Card


class SpellCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        super().__init__(name, cost, rarity)
        self.effect_type = effect_type

    def resolve_effect(self, targets: list) -> dict:
        return {
            "result": f"Dealt {len(targets)} damage to target"
        }

    def play(self, game_state: dict) -> dict:
        if self.is_playable(game_state["mana"]):
            game_state["mana"] = game_state["mana"] - self.cost
            return {
                "card_palyer": self.name,
                "mana_used": self.cost,
                "effect": self.resolve_effect(["a", "b", "c"])
            }
        else:
            return {
                "card_played": self.name,
                "error": "Not enough mana",
                "playable": False
            }
