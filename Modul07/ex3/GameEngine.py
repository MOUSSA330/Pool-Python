# from ex3.GameStrategy import GameStrategy
# from ex3.CardFactory import CardFactory


class GameEngine:
    def __init__(self):
        self.factory = None
        self.strategy = None
        self.turns_simulated = 1
        self.total_damage = 8
        self.cards_created = 3

    def configure_engine(self, factory, strategy):
        self.factory = factory
        self.strategy = strategy

        print("Configuring Fantasy Card Game...")
        print(f"Factory: {type(factory).__name__}")
        print(f"Strategy: {strategy.get_strategy_name()}")
        print(f"Available types: {factory.get_supported_types()}")

    def simulate_turn(self):

        print("Simulating aggressive turn...")

        deck = self.factory.create_themed_deck(3)
        hand = deck["hand"]

        hand_display = ", ".join(f"{card.name} ({card.cost})" for card in hand)

        print(f"Hand: [{hand_display}]")

        print("\nTurn execution:")
        print(f"Strategy: {self.strategy.get_strategy_name()}")

        result = self.strategy.execute_turn(hand, [])

        print(f"Actions: {result}")

    def get_engine_status(self) -> dict:
        return {
            "turns_simulated": self.turns_simulated,
            "strategy_used": self.strategy.get_strategy_name(),
            "total_damage": self.total_damage,
            "cards_created": self.cards_created
        }
