import random

from wizard.types import Face, Suit
from wizard.cards.card import Card
from wizard.constants import WIZARD_COUNT, JESTER_COUNT


class Deck:
    """A standard deck of 52 cards + wizards and jesters"""

    def __init__(self) -> None:
        self.deck = self._create_deck()

    def _create_deck(self) -> list[Card]:
        """Create an ordered deck of cards"""
        # Deque here would be faster for some things but is much slower
        # for getting the top n which will be done frequently when
        # dealing
        deck = []
        for suit in Suit:
            for face in Face:
                deck.append(Card(face, suit))

        for _ in range(WIZARD_COUNT):
            deck.append(Card(is_wizard=True))

        for _ in range(JESTER_COUNT):
            deck.append(Card(is_jester=True))

        return deck

    def shuffle(self) -> None:
        random.shuffle(self.deck)

    def draw_n(self, n: int) -> list[Card]:
        last_n = self.deck[-n:]
        self.deck = self.deck[0:-n]
        return last_n

    def draw(self) -> Card:
        return self.deck.pop()

    def place_at_bottom(self, card: Card) -> None:
        self.deck.insert(0, card)

    def __len__(self) -> int:
        return len(self.deck)

    def __getitem__(self, idx: int) -> Card:
        return self.deck[idx]
