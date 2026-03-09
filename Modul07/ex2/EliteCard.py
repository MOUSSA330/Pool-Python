from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical
import random


class EliteCard(Card, Combatable, Magical):
    def __init__(self, name, cost, rarity):
        super().__init__(name, cost, rarity)
        self.attack_power = 5
        self.defense = 3
        self.HP = 10
        self.combat_type = "melee"
        self.mana = 4
        self.spell_power = 4

    # card class katakhed ghir Play
    def play(self, game_state: dict) -> dict:
        pass

    # Combatable class
    def attack(self, target) -> dict:
        base_damage = self.attack_power

        bonus_damage = random.randint(0, 3)
        damage = base_damage + bonus_damage
        return {
            "attacker": self.name,
            "target": target.name,
            "damage": damage,
            "combat_type": self.combat_type
        }

    def defend(self, incoming_damage: int) -> dict:
        stats = self.get_combat_stats()
        damage_blocked = min(stats["defense"], incoming_damage)
        damage_taken = incoming_damage - damage_blocked
        stats["HP"] = stats["HP"] - damage_taken
        if stats["HP"] > 0:
            still_alive = True
        else:
            still_alive = False

        return {
            "defender": self.name,
            "damage_taken": damage_taken,
            "damage_blocked": damage_blocked,
            "still_alive": still_alive
        }

    def get_combat_stats(self) -> dict:
        return {
            "attack_power": self.attack_power,
            "defense": self.defense,
            "HP": self.HP,
            "combat_type": self.combat_type
        }

    # mgical class
    def get_magic_stats(self) -> dict:
        return {
            "mana": self.mana,
            "spell_power": self.spell_power
        }

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        powe_mana = self.get_magic_stats()
        mana_used = powe_mana["spell_power"]
        self.mana -= mana_used
        return {
            "caster": self.name,
            "spell": spell_name,
            "targets": targets,
            "mana_used": mana_used
        }

    def channel_mana(self, amount: int) -> dict:
        self.mana += amount
        return {
            "channeled": amount,
            "total_mana": self.mana
        }
