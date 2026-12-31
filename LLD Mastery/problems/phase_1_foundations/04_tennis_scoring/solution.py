from __future__ import annotations

import threading


class TennisGame:
    """Track one advantage-scoring singles game between two players."""

    _POINT_LABELS = ("0", "15", "30", "40")

    def __init__(self, player_one: str, player_two: str) -> None:
        if (
            not isinstance(player_one, str)
            or not player_one.strip()
            or not isinstance(player_two, str)
            or not player_two.strip()
        ):
            raise ValueError("Player names must be non-empty strings.")
        if player_one == player_two:
            raise ValueError("Players must have distinct names.")

        self._players = (player_one, player_two)
        self._points = [0, 0]
        self._winner: str | None = None
        self._lock = threading.Lock()

    def award_point(self, player: str) -> None:
        if player not in self._players:
            raise ValueError(f"Unknown player: {player!r}.")

        with self._lock:
            if self._winner is not None:
                raise ValueError("The game is already complete.")

            player_index = self._players.index(player)
            opponent_index = 1 - player_index
            self._points[player_index] += 1
            if (
                self._points[player_index] >= 4
                and self._points[player_index] - self._points[opponent_index] >= 2
            ):
                self._winner = player

    def score(self) -> str:
        with self._lock:
            if self._winner is not None:
                return f"Game: {self._winner}"

            first, second = self._points
            if first >= 3 and second >= 3:
                if first == second:
                    return "Deuce"
                leader = 0 if first > second else 1
                if abs(first - second) == 1:
                    return f"Advantage {self._players[leader]}"

            return f"{self._label(first)} - {self._label(second)}"

    @property
    def winner(self) -> str | None:
        with self._lock:
            return self._winner

    @property
    def is_over(self) -> bool:
        with self._lock:
            return self._winner is not None

    @classmethod
    def _label(cls, points: int) -> str:
        return cls._POINT_LABELS[points] if points < 3 else "40"


if __name__ == "__main__":
    game = TennisGame("Alice", "Bob")
    for player in ("Alice", "Bob", "Alice", "Bob", "Alice", "Bob", "Alice", "Alice"):
        game.award_point(player)
        print(game.score())
