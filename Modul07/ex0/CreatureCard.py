from .Card import Card


class CreatureCard(Card):
    def __init__(self,
                 name: str,
                 cost: int,  # chhal dail ta9a bach na9der nkharej card
                 rarity: str,  # l  (Common or Legendary)
                 attack: int,  # mli kadir attack chhak dail darar kidir
                 health: int,  # chhal dail ta9a 3andi (dem)
                 ):
        super().__init__(name, cost, rarity)
        if not isinstance(attack, int) or attack <= 0:
            raise ValueError("Attack must be a non-negative integer")
        if not isinstance(health, int) or health <= 0:
            raise ValueError("healt must be a non-negative integer")

        self.attack = attack
        self.health = health

    def play(self, game_state: dict) -> dict:
        if self.is_playable(game_state["mana"]):
            game_state["mana"] = game_state["mana"] - self.cost
            return {
                "card_played": self.name,
                "mana_used": self.cost,
                "effect": "Creature summoned to battlefield",
            }
        else:
            return {
                "card_played": self.name,
                "error": "Not enough mana",
                "playable": False
            }

    def attack_target(self, target: "CreatureCard") -> dict:
        if not isinstance(target, CreatureCard):
            raise ValueError(f"{target} must be from 'CreatureCard'")

        target.health = target.health - self.attack
        self.health = self.health - target.attack

        if target.health < 0:
            target.health = 0
        if self.health < 0:
            self.health = 0
        return {
            "attacker": self.name,
            "target": target.name,
            "damage_dealt": self.attack,
            "combat_resolved": True,
        }

    def get_card_info(self) -> dict:
        info = super().get_card_info()

        info.update({
            "type": "Creature",
            "attack": self.attack,
            "healt": self.health,
        })
        return info
