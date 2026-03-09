from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: list) -> list:
        return ["Enemy Player"]

    def execute_turn(self, hand: list, battlefield: list) -> dict:

        available_mana = 5
        cards_played = []
        total_damage = 0

        sorted_hand = sorted(hand, key=lambda card: card.cost)

        for card in sorted_hand:
            if card.cost <= available_mana:
                cards_played.append(card.name)
                available_mana -= card.cost

                if hasattr(card, "attack"):
                    total_damage += card.attack
                else:
                    total_damage += 4

        return {
            "cards_played": cards_played,
            "mana_used": 5 - available_mana,
            "targets_attacked": ["Enemy Player"],
            "damage_dealt": total_damage
        }
