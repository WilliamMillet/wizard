from typing import Self
from dataclasses import dataclass

from wizard.cards.card import Card


class Player:
    def __init__(self, name: str, current_players: list[Self]):
        self.name = name
        self.id = self._gen_new_player_id(current_players)
        self.hand: list[Card] = []

    def _gen_new_player_id(self, current_players: list[Self]) -> int:
        return max(p.id for p in current_players) + 1 if current_players else 1


@dataclass
class PlayedCard:
    player: Player
    card: Card
