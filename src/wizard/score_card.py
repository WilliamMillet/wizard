from itertools import zip_longest
from collections import defaultdict
from dataclasses import dataclass
from rich.console import Console
from rich.table import Table
from wizard.player import Player
from wizard.constants import (
    CORRECT_PREDICTION_BONUS,
    TRICK_VALUE,
    WRONG_PREDICTION_PENALTY
)
from wizard.utils.io_utils import IOUtils
from wizard.utils.color_utils import ColorUtils


@dataclass
class PlayerRoundStat:
    prediction: int
    tricks: int
    score: int


class MissingPredictionError(Exception):
    pass


class MissingTricksError(Exception):
    pass


class DuplicateScoreError(Exception):
    pass

# To do - possibly allow for custom rules


class ScoreCard:
    def __init__(self, players: list[Player]) -> None:
        self.totals: dict[int, int] = {p.id: 0 for p in players}
        # Inner dictionary maps playerIDs to stats
        self.round_scores: dict[int,
                                dict[int, PlayerRoundStat]] = defaultdict(dict)
        self.players = players

    def get_trick_predictions(self) -> dict[int, int]:
        trick_predictions = {}
        for player in self.players:
            pred = IOUtils.get_integer_input(
                prompt=f"Player '{player.name}': Guess the number of tricks you will take: ",
                err_txt="Error: Prediction must be a positive integer",
                require_positive=True
            )
            trick_predictions[player.id] = pred
        return trick_predictions

    def score_round(
        self,
        round_num: int,
        prediction_map: dict[int, int],
        tricks_map: dict[int, int],
    ) -> None:
        if round_num in self.round_scores:
            raise DuplicateScoreError(
                f"Scores for round {round_num} already exist")

        for p in self.players:
            if p.id not in prediction_map:
                raise MissingPredictionError(
                    f"{p.id} {(p.name)} does not exist in prediction list"
                )
            if p.id not in tricks_map:
                raise MissingTricksError(
                    f"{p.id} {(p.name)} does not exist in trick list"
                )

            score = self._get_round_score(
                prediction_map[p.id],
                tricks_map[p.id]
            )
            stats = PlayerRoundStat(
                prediction_map[p.id],
                tricks_map[p.id],
                score
            )
            self.round_scores[round_num][p.id] = stats
            self.totals[p.id] += score

    def _get_round_score(self, prediction, tricks) -> int:
        score = 0
        if prediction == tricks:
            score += CORRECT_PREDICTION_BONUS
            score += TRICK_VALUE * prediction
        else:
            score += abs(prediction - tricks) * WRONG_PREDICTION_PENALTY
        return score

    def print_round_overview(self, round_num: int) -> None:
        print("")

        console = Console()

        table = Table(title="Round summary")

        table.add_column("Player")
        table.add_column("Prediction")
        table.add_column("Tricks ")
        table.add_column("Points gained/lost")

        ids = [p.id for p in self.players]
        names = [p.name for p in self.players]

        round_stats = self.round_scores[round_num]

        predictions = [str(round_stats[id].prediction) for id in ids]
        tricks = [str(round_stats[id].tricks) for id in ids]
        colored_points = ColorUtils.int_list_to_gradient_str_list(
            [round_stats[id].score for id in ids]
        )
        int_points = [str(round_stats[id].score) for id in ids]

        transposed = list(zip_longest(
            names,
            predictions,
            tricks,
            colored_points,
            int_points,
            fillvalue=""
        ))
        POINTS_IDX = -1

        transposed.sort(key=lambda x: int(str(x[POINTS_IDX])), reverse=True)

        for name, pred, trick, point, _ in transposed:
            table.add_row(name, pred, trick, point)

        console.print(table)

    def print_game_overview(self) -> None:
        print("")

        console = Console()

        table = Table(title="Final scores")

        table.add_column("Player")
        table.add_column("Place")
        table.add_column("Score")

        names = [p.name for p in self.players]
        ranks = [str(i + 1) for i in range(len(self.players))]
        colored_points = ColorUtils.int_list_to_gradient_str_list(
            [self.totals[p.id] for p in self.players]
        )
        int_points = [str(self.totals[p.id]) for p in self.players]

        transposed = list(zip_longest(
            names, ranks, colored_points, int_points))
        POINTS_IDX = -1

        transposed.sort(key=lambda x: int(str(x[POINTS_IDX])), reverse=True)

        for name, rank, score, _ in transposed:
            table.add_row(name, rank, score)

        console.print(table)
