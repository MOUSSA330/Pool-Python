from ex4.TournamentPlatform import TournamentPlatform
from ex4.TournamentCard import TournamentCard


def main():

    print("=== DataDeck Tournament Platform ===\n")
    print("Registering Tournament Cards...\n")

    platform = TournamentPlatform()

    dragon = TournamentCard("Fire Dragon", 5, "Legendary", 7, 5)
    wizard = TournamentCard("Ice Wizard", 4, "Rare", 5, 4)

    dragon_id = platform.register_card(dragon)
    wizard_id = platform.register_card(wizard)

    i = 0
    for card, card_id in [(dragon, dragon_id), (wizard, wizard_id)]:

        print(f"{card.name} (ID: {card_id}):")
        print(f"- Interfaces: {card.get_interfaces()}")
        if i == 1:
            card.rating = card.rating - 50
        print(f"- Rating: {card.calculate_rating()}")
        rank = card.get_rank_info()
        print(f"- Record: {rank['wins']}-{rank['losses']}\n")
        i = i + 1

    print("Creating tournament match...")
    result = platform.create_match(dragon_id, wizard_id)
    print(f"Match result: {result}\n")

    print("Tournament Leaderboard:")
    leaderboard = platform.get_leaderboard()

    for index, card in enumerate(leaderboard, start=1):
        print(f"{index}. {card.name} - Rating: {card.calculate_rating()} "
              f"({card.wins}-{card.losses})")

    print("\nPlatform Report:")
    report = platform.generate_tournament_report()
    print(report)

    print("\n=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    main()
