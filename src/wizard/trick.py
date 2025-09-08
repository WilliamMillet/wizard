from dataclasses import dataclass
from rich.console import Console
from rich.table import Table
from itertools import zip_longest
from wizard.player import PlayedCard

from wizard.utils.io_utils import IOUtils
from wizard.cards.card import Card
from wizard.player import Player
from wizard.cards.format import CardFormatter


@dataclass
class PartitionedCards:
    trumps: list[PlayedCard]
    leads: list[PlayedCard]
    jesters: list[PlayedCard]
    wizards: list[PlayedCard]
    other: list[PlayedCard]


class Trick:
    def __init__(self, lead: Card, trump: Card, players: list[Player]) -> None:
        self.lead = lead
        self.trump = trump
        self.players = players
        self.played: list[PlayedCard] = []

    def handle_turn(self, player: Player) -> None:
        self._print_trick_state_table(player)

        playing = self._get_card_to_play(player)
        self._play_card(player, playing)

    def _print_trick_state_table(self, player: Player) -> None:
        print("")

        console = Console()

        table = Table(title=f"Your turn, {player.name}")
        table.add_column("Your hand")
        table.add_column("Cards played")
        table.add_column("Lead suit")
        table.add_column("Trump card")

        transposed = zip_longest(
            CardFormatter.format_hand(player.hand),
            CardFormatter.format_cards_played(self.played),
            [self.lead.rich_textify()],
            [self.trump.rich_textify()],
            fillvalue=""
        )

        for hand, played_str, lead_str, trump_str in transposed:
            table.add_row(hand, played_str, lead_str, trump_str)

        console.print(table)

    def _get_card_to_play(self, player: Player) -> Card:
        # If a leading card exists restrict to those
        has_leading = any(c.suit == self.lead.suit for c in player.hand)

        valid_inputs = {
            i for i, c in enumerate(player.hand)
            if not has_leading or c.suit == self.lead.suit
        }

        prompt = (
            f"Select a "
            f"{'leading ' if has_leading else ''}"
            f"card to play from the options: "
        )

        playing_idx = IOUtils.get_integer_input(
            prompt=prompt,
            err_txt=f"Error: Card index does not exist or is invalid",
            allowed_set=valid_inputs
        )

        chosen_card = player.hand.pop(playing_idx)
        return chosen_card

    def _play_card(self, player: Player, card: Card) -> None:
        played_card = PlayedCard(player, card)
        self.played.append(played_card)

    def get_winner(self) -> Player | None:
        partitioned = self._partition_cards(self.played)
        trumps = partitioned.trumps
        leads = partitioned.leads
        wizards = partitioned.wizards
        other = partitioned.other

        if wizards:
            return wizards[0].player

        if trumps:
            highest = self._highest_card_in_list(trumps)
            return highest.player

        if leads:
            highest = self._highest_card_in_list(leads)
            return highest.player

        if other:
            highest = self._highest_card_in_list(other)
            return highest.player

        return None

    def _partition_cards(self, played: list[PlayedCard]) -> PartitionedCards:
        """Partition cards into their respective groups"""
        trumps: list[PlayedCard] = []
        leads: list[PlayedCard] = []
        jesters: list[PlayedCard] = []
        wizards: list[PlayedCard] = []
        other: list[PlayedCard] = []
        for p in played:
            if p.card.is_wizard:
                wizards.append(p)
            elif p.card.is_jester:
                jesters.append(p)
            elif p.card.suit == self.lead.suit:
                leads.append(p)
            elif p.card.suit == self.trump.suit:
                trumps.append(p)
            else:
                other.append(p)
        return PartitionedCards(trumps, leads, jesters, wizards, other)

    def _highest_card_in_list(self, cards: list[PlayedCard]) -> PlayedCard:
        top_card = max(
            cards,
            key=lambda x: x.card.face.value if x.card.face else -1
        )
        return top_card
