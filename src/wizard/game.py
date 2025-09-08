from dataclasses import dataclass
from rich.console import Console
from rich.text import Text
from wizard.cards.card import Card
from wizard.cards.deck import Deck
from wizard.player import Player
from wizard.trick import Trick
from wizard.score_card import ScoreCard
from wizard.constants import MAX_PLAYER_COUNT, DECK_SIZE, NUM_TRUMPS, NUM_LEADS


class MaximumPlayersExceededError(ValueError):
    pass


class InvalidRoundCountError(ValueError):
    pass


@dataclass
class CardSetup:
    deck: Deck
    lead: Card
    trump: Card


class WizardGame:
    def __init__(self, start_round: int = 1):
        GameLogic.validate_round(start_round=start_round)
        self.round = start_round
        self.players: list[Player] = []

    def join(self, name: str) -> None:
        GameLogic.validate_player_count(len(self.players) + 1)
        joining = Player(name, self.players)
        self.players.append(joining)

    def play(self, num_rounds: int = 3) -> None:
        GameLogic.validate_rounds_count(num_rounds, len(self.players))
        console = Console()
        console.print(Text("- Welcome to Wizard -", style="bold blue"))

        # Scorecard can be created since everyone has joined now
        self.score = ScoreCard(self.players)

        for _ in range(num_rounds):
            self._play_round(self.score)

        print("End of game!")

        self.score.print_game_overview()
        print("\nThank you for playing")

    def player_list(self) -> list[str]:
        """A list of player names"""
        return [p.name for p in self.players]

    def _play_round(self, score: ScoreCard) -> None:
        console = Console()
        console.print(Text(f"\nRound {self.round}", style="bold"))
        setup = self._setup_cards()
        lead, trump = setup.lead, setup.trump

        trick_predictions = score.get_trick_predictions()
        tricks_per_round = GameLogic.num_tricks_in_round(self.round)

        for _ in range(tricks_per_round):
            trick = Trick(lead, trump, self.players)
            num_tricks_won_in_round = {p.id: 0 for p in self.players}

            for player in self.players:
                trick.handle_turn(player)

            winner = trick.get_winner()
            if winner:
                num_tricks_won_in_round[winner.id] += 1

        score.score_round(
            self.round,
            trick_predictions,
            num_tricks_won_in_round
        )

        score.print_round_overview(self.round)

        self.round += 1

    def _setup_cards(self) -> CardSetup:
        deck = Deck()
        deck.shuffle()

        self._deal_cards(self.round, deck)
        lead = deck.draw()
        while lead.is_wizard or lead.is_jester:
            deck.place_at_bottom(lead)
            lead = deck.draw()

        trump = deck.draw()
        while trump.is_wizard or trump.is_jester:
            deck.place_at_bottom(trump)
            trump = deck.draw()

        return CardSetup(deck, lead, trump)

    def _deal_cards(self, cards_per_player: int, deck: Deck) -> None:
        for p in self.players:
            to_deal = deck.draw_n(cards_per_player)
            p.hand.extend(to_deal)


class GameLogic:
    @staticmethod
    def validate_round(start_round: int) -> None:
        """Base checks to see if a round could exist"""
        if not isinstance(start_round, int):
            raise InvalidRoundCountError(
                "Starting round number must be an integer"
            )

        if start_round < 1:
            raise InvalidRoundCountError(
                "Starting round number cannot be less then 1"
            )

    @staticmethod
    def validate_player_count(count: int) -> None:
        if count > MAX_PLAYER_COUNT:
            raise MaximumPlayersExceededError

    @staticmethod
    def validate_rounds_count(count: int, player_count: int) -> None:
        """
        Determine if a provided number or rounds is valid given the player
        count
        """
        # If the final round is not valid then it's not a valid number of rounds
        GameLogic.validate_round(count)

        dealable_card_count = DECK_SIZE - NUM_TRUMPS - NUM_LEADS
        max_rounds = dealable_card_count // player_count
        if count > max_rounds:
            raise InvalidRoundCountError(
                f"Cannot play {count} rounds with {player_count} player/s."
                f"Max count count with {player_count} player/s is {max_rounds}"
            )

    @staticmethod
    def num_tricks_in_round(round: int) -> int:
        """Returns the number of tricks in the current round"""
        return round
