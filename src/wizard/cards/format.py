
from rich.text import Text
from wizard.cards.card import Card
from wizard.player import PlayedCard


class CardFormatter:
    @staticmethod
    def format_hand(hand: list[Card]) -> list[Text | str]:
        """
        Create a formatted hand to display in a table. Includes
        card indices to allow for selection in the CLI
        """
        if hand:
            return [
                Text(f"{i}: ") + card.rich_textify()
                for i, card in enumerate(hand)
            ]
        else:
            return ["Empty"]

    @staticmethod
    def format_cards_played(played: list[PlayedCard]) -> list[Text | str]:
        """
        Create a formatted list of cards played to display in a table.
        """
        if played:
            return [
                Text(f"{play_inf.player.name}: ") +
                play_inf.card.rich_textify()
                for play_inf in played
            ]
        else:
            return ["No cards played"]
