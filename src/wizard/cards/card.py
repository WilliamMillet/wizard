from dataclasses import dataclass
from rich.text import Text

from wizard.types import Face, Suit

FACE_STR_MAP: dict[Face, str] = {
    Face.JACK: "Jack",
    Face.QUEEN: "Queen",
    Face.KING: "King",
    Face.ACE: "Ace"
}

SUIT_SYMBOL_MAP: dict[Suit, str] = {
    Suit.CLUBS: "♣",
    Suit.DIAMONDS: "♦",
    Suit.SPADES: "♠",
    Suit.HEARTS: "♥"
}


@dataclass(frozen=True)
class Card:
    face: Face | None = None
    suit: Suit | None = None
    is_wizard: bool = False
    is_jester: bool = False

    def __str__(self) -> str:
        if self.is_wizard:
            return "[Wizard]"
        elif self.is_jester:
            return "[Jester]"
        elif self.face and self.suit:
            if self.face in FACE_STR_MAP and self.suit in SUIT_SYMBOL_MAP:
                formatted_face = FACE_STR_MAP[self.face]
            else:
                formatted_face = str(self.face.value)
            formatted_card = f"{SUIT_SYMBOL_MAP[self.suit]} {formatted_face}"
            return f"[{formatted_card}]"
        else:
            return "[Unknown Card]"

    def rich_textify(self) -> Text:
        """Stringify the card so it displays properly in the rich library"""
        return Text(str(self), style=self.style)

    @property
    def style(self) -> str:
        """Gets a color string to be used which the rich library"""
        if self.is_wizard or self.is_jester:
            return "blue"
        if self.suit in (Suit.HEARTS, Suit.DIAMONDS):
            return "red"
        else:
            return "default"
