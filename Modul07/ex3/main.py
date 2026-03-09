from ex3.GameEngine import GameEngine
from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy


def main():
    print("=== DataDeck Game Engine ===\n")

    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()

    engine = GameEngine()

    engine.configure_engine(factory, strategy)
    print()

    engine.simulate_turn()
    print()

    report = engine.get_engine_status()
    print("Game Report:")
    print(report)

    print("\nAbstract Factory + Strategy Pattern: Maximum"
          "flexibility achieved!")


if __name__ == "__main__":
    main()
