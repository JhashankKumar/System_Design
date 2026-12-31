from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import threading
from collections.abc import Iterable


class EdgeKind(Enum):
    FLAT = "flat"
    TAB = "tab"
    BLANK = "blank"

    def mates(self, other: EdgeKind) -> bool:
        return (self is EdgeKind.TAB and other is EdgeKind.BLANK) or (
            self is EdgeKind.BLANK and other is EdgeKind.TAB
        )


@dataclass(frozen=True)
class PuzzlePiece:
    piece_id: str
    edges: tuple[EdgeKind, EdgeKind, EdgeKind, EdgeKind]

    def __post_init__(self) -> None:
        if not isinstance(self.piece_id, str) or not self.piece_id.strip():
            raise ValueError("Piece ID must be a non-empty string.")
        edges = tuple(self.edges)
        if len(edges) != 4 or any(not isinstance(edge, EdgeKind) for edge in edges):
            raise ValueError("A piece must have four EdgeKind values in N/E/S/W order.")
        object.__setattr__(self, "edges", edges)

    def edges_after_rotation(
        self, clockwise_quarter_turns: int
    ) -> tuple[EdgeKind, EdgeKind, EdgeKind, EdgeKind]:
        if type(clockwise_quarter_turns) is not int or not 0 <= clockwise_quarter_turns <= 3:
            raise ValueError("Rotation must be an integer from 0 to 3.")
        return tuple(
            self.edges[(index - clockwise_quarter_turns) % 4] for index in range(4)
        )  # type: ignore[return-value]


@dataclass(frozen=True)
class Placement:
    piece: PuzzlePiece
    row: int
    column: int
    rotation: int

    @property
    def oriented_edges(self) -> tuple[EdgeKind, EdgeKind, EdgeKind, EdgeKind]:
        return self.piece.edges_after_rotation(self.rotation)


class JigsawPuzzle:
    """Maintain an inventory and enforce local fit rules on a rectangular board."""

    _SIDES = ((-1, 0), (0, 1), (1, 0), (0, -1))

    def __init__(self, rows: int, columns: int, pieces: Iterable[PuzzlePiece]) -> None:
        if type(rows) is not int or rows <= 0 or type(columns) is not int or columns <= 0:
            raise ValueError("Puzzle dimensions must be positive integers.")
        piece_list = list(pieces)
        if any(not isinstance(piece, PuzzlePiece) for piece in piece_list):
            raise ValueError("Inventory must contain PuzzlePiece objects.")
        self._pieces = {piece.piece_id: piece for piece in piece_list}
        if len(self._pieces) != len(piece_list):
            raise ValueError("Piece IDs must be unique.")

        self._rows = rows
        self._columns = columns
        self._board: list[list[Placement | None]] = [
            [None for _ in range(columns)] for _ in range(rows)
        ]
        self._placed: dict[str, Placement] = {}
        self._lock = threading.Lock()

    def place(
        self, piece_id: str, row: int, column: int, rotation: int = 0
    ) -> Placement:
        if type(row) is not int or type(column) is not int:
            raise ValueError("Board coordinates must be integers.")
        if type(rotation) is not int or not 0 <= rotation <= 3:
            raise ValueError("Rotation must be an integer from 0 to 3.")

        with self._lock:
            if not (0 <= row < self._rows and 0 <= column < self._columns):
                raise ValueError("Placement is outside the board.")
            piece = self._pieces.get(piece_id)
            if piece is None:
                raise ValueError(f"Unknown piece ID: {piece_id!r}.")
            if piece_id in self._placed:
                raise ValueError(f"Piece {piece_id!r} is already placed.")
            if self._board[row][column] is not None:
                raise ValueError(f"Board position ({row}, {column}) is occupied.")

            placement = Placement(piece, row, column, rotation)
            self._validate_fit(placement)
            self._board[row][column] = placement
            self._placed[piece_id] = placement
            return placement

    def remove(self, row: int, column: int) -> PuzzlePiece:
        if type(row) is not int or type(column) is not int:
            raise ValueError("Board coordinates must be integers.")
        with self._lock:
            if not (0 <= row < self._rows and 0 <= column < self._columns):
                raise ValueError("Removal is outside the board.")
            placement = self._board[row][column]
            if placement is None:
                raise ValueError(f"Board position ({row}, {column}) is empty.")
            self._board[row][column] = None
            del self._placed[placement.piece.piece_id]
            return placement.piece

    def placement_at(self, row: int, column: int) -> Placement | None:
        if type(row) is not int or type(column) is not int:
            raise ValueError("Board coordinates must be integers.")
        with self._lock:
            if not (0 <= row < self._rows and 0 <= column < self._columns):
                raise ValueError("Board coordinates are outside the puzzle.")
            return self._board[row][column]

    @property
    def placed_count(self) -> int:
        with self._lock:
            return len(self._placed)

    @property
    def is_complete(self) -> bool:
        with self._lock:
            return len(self._placed) == self._rows * self._columns

    def _validate_fit(self, placement: Placement) -> None:
        edges = placement.oriented_edges
        for side, (row_delta, column_delta) in enumerate(self._SIDES):
            neighbor_row = placement.row + row_delta
            neighbor_column = placement.column + column_delta
            on_boundary = (
                neighbor_row < 0
                or neighbor_row >= self._rows
                or neighbor_column < 0
                or neighbor_column >= self._columns
            )
            edge = edges[side]
            if on_boundary:
                if edge is not EdgeKind.FLAT:
                    raise ValueError("Every edge on the board boundary must be flat.")
                continue
            if edge is EdgeKind.FLAT:
                raise ValueError("Flat edges must face the board boundary.")

            neighbor = self._board[neighbor_row][neighbor_column]
            if neighbor is not None and not edge.mates(neighbor.oriented_edges[(side + 2) % 4]):
                raise ValueError("Piece edge does not match its placed neighbor.")


if __name__ == "__main__":
    pieces = [
        PuzzlePiece("NW", (EdgeKind.FLAT, EdgeKind.TAB, EdgeKind.BLANK, EdgeKind.FLAT)),
        PuzzlePiece("NE", (EdgeKind.FLAT, EdgeKind.FLAT, EdgeKind.TAB, EdgeKind.BLANK)),
        PuzzlePiece("SW", (EdgeKind.TAB, EdgeKind.BLANK, EdgeKind.FLAT, EdgeKind.FLAT)),
        PuzzlePiece("SE", (EdgeKind.BLANK, EdgeKind.FLAT, EdgeKind.FLAT, EdgeKind.TAB)),
    ]
    puzzle = JigsawPuzzle(2, 2, pieces)
    for piece_id, row, column in (
        ("NW", 0, 0),
        ("NE", 0, 1),
        ("SW", 1, 0),
        ("SE", 1, 1),
    ):
        puzzle.place(piece_id, row, column)
    print(f"Puzzle complete: {puzzle.is_complete} ({puzzle.placed_count} pieces)")
