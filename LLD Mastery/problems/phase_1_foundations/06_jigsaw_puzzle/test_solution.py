import unittest

from solution import EdgeKind, JigsawPuzzle, PuzzlePiece


def small_puzzle_pieces() -> list[PuzzlePiece]:
    return [
        PuzzlePiece("NW", (EdgeKind.FLAT, EdgeKind.TAB, EdgeKind.BLANK, EdgeKind.FLAT)),
        PuzzlePiece("NE", (EdgeKind.FLAT, EdgeKind.FLAT, EdgeKind.TAB, EdgeKind.BLANK)),
        PuzzlePiece("SW", (EdgeKind.TAB, EdgeKind.BLANK, EdgeKind.FLAT, EdgeKind.FLAT)),
        PuzzlePiece("SE", (EdgeKind.BLANK, EdgeKind.FLAT, EdgeKind.FLAT, EdgeKind.TAB)),
    ]


class TestJigsawPuzzle(unittest.TestCase):
    def test_valid_placements_complete_board_and_remove_piece(self) -> None:
        puzzle = JigsawPuzzle(2, 2, small_puzzle_pieces())
        placements = (
            ("NW", 0, 0),
            ("NE", 0, 1),
            ("SW", 1, 0),
            ("SE", 1, 1),
        )
        for piece_id, row, column in placements:
            puzzle.place(piece_id, row, column)
        self.assertTrue(puzzle.is_complete)
        self.assertEqual(puzzle.placed_count, 4)
        removed = puzzle.remove(0, 1)
        self.assertEqual(removed.piece_id, "NE")
        self.assertFalse(puzzle.is_complete)
        puzzle.place("NE", 0, 1)
        self.assertTrue(puzzle.is_complete)

    def test_rotation_changes_edge_orientation(self) -> None:
        piece = PuzzlePiece(
            "corner", (EdgeKind.FLAT, EdgeKind.TAB, EdgeKind.BLANK, EdgeKind.FLAT)
        )
        self.assertEqual(
            piece.edges_after_rotation(1),
            (EdgeKind.FLAT, EdgeKind.FLAT, EdgeKind.TAB, EdgeKind.BLANK),
        )
        with self.assertRaises(ValueError):
            piece.edges_after_rotation(4)

    def test_invalid_fit_does_not_consume_piece_or_board_position(self) -> None:
        pieces = small_puzzle_pieces()
        puzzle = JigsawPuzzle(2, 2, pieces)
        with self.assertRaises(ValueError):
            puzzle.place("NW", 0, 1)
        self.assertEqual(puzzle.placed_count, 0)
        self.assertIsNone(puzzle.placement_at(0, 1))
        puzzle.place("NW", 0, 0)
        bad_piece = PuzzlePiece(
            "NE_BAD",
            (EdgeKind.FLAT, EdgeKind.FLAT, EdgeKind.TAB, EdgeKind.TAB),
        )
        puzzle = JigsawPuzzle(2, 2, pieces + [bad_piece])
        puzzle.place("NW", 0, 0)
        with self.assertRaises(ValueError):
            puzzle.place("NE_BAD", 0, 1)
        self.assertEqual(puzzle.placed_count, 1)
        puzzle.place("NE", 0, 1)

    def test_inventory_coordinates_edges_and_occupied_positions(self) -> None:
        with self.assertRaises(ValueError):
            JigsawPuzzle(1, 1, [small_puzzle_pieces()[0], small_puzzle_pieces()[0]])
        with self.assertRaises(ValueError):
            PuzzlePiece("bad", (EdgeKind.FLAT, EdgeKind.TAB))

        puzzle = JigsawPuzzle(2, 2, small_puzzle_pieces())
        for piece_id, row, column in (("missing", 0, 0), ("NW", -1, 0), ("NE", 2, 0)):
            with self.subTest(piece_id=piece_id, row=row, column=column):
                with self.assertRaises(ValueError):
                    puzzle.place(piece_id, row, column)
        puzzle.place("NW", 0, 0)
        with self.assertRaises(ValueError):
            puzzle.place("NW", 1, 0)
        with self.assertRaises(ValueError):
            puzzle.place("NE", 0, 0)


if __name__ == "__main__":
    unittest.main()
