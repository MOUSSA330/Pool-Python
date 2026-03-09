class TournamentPlatform:

    def __init__(self):
        self.cards = {}
        self.counter = 1
        self.matches_played = 0

    def register_card(self, card) -> str:

        card_id = f"{card.name.lower().replace(' ', '_')}_{self.counter:03d}"
        self.cards[card_id] = card
        self.counter += 1

        return card_id

    def create_match(self, card1_id: str, card2_id: str) -> dict:

        card1 = self.cards[card1_id]
        card2 = self.cards[card2_id]
        self.matches_played += 1

        if card1.attack > card2.attack:
            winner = card1
            loser = card2
            winner_id = card1_id
            loser_id = card2_id
        else:
            winner = card2
            loser = card1
            winner_id = card2_id
            loser_id = card1_id

        winner.update_wins(1)
        loser.update_losses(1)

        winner.rating += 16
        loser.rating -= 16

        return {
            "winner": winner_id,
            "loser": loser_id,
            "winner_rating": winner.calculate_rating(),
            "loser_rating": loser.calculate_rating()
        }

    def get_leaderboard(self) -> list:

        all_cards = list(self.cards.values())
        sorted_cards = sorted(
            all_cards,
            key=lambda card: card.calculate_rating(),
            reverse=True)

        return sorted_cards

    def generate_tournament_report(self) -> dict:

        total_cards = len(self.cards)

        if total_cards > 0:
            total_rating = sum(
                card.calculate_rating() for card in self.cards.values())
            avg_rating = total_rating // total_cards
        else:
            avg_rating = 0
        if total_cards > 0:
            platform_status = "active"
        else:
            total_cards = "inactive"

        return {
            "total_cards": total_cards,
            "matches_played": self.matches_played,
            "avg_rating": avg_rating,
            "platform_status": platform_status
        }
