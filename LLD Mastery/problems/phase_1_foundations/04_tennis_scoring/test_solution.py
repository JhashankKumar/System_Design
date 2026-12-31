import unittest

from solution import TennisGame


class TestTennisGame(unittest.TestCase):
    def test_ordinary_point_labels_and_game_completion(self) -> None:
        game = TennisGame("Alice", "Bob")
        self.assertEqual(game.score(), "0 - 0")
        for expected in ("15 - 0", "30 - 0", "40 - 0"):
            game.award_point("Alice")
            self.assertEqual(game.score(), expected)
        game.award_point("Alice")
        self.assertEqual(game.score(), "Game: Alice")
        self.assertEqual(game.winner, "Alice")
        self.assertTrue(game.is_over)
        with self.assertRaises(ValueError):
            game.award_point("Bob")

    def test_deuce_advantage_loss_and_advantage_win(self) -> None:
        game = TennisGame("A", "B")
        for player in ("A", "B", "A", "B", "A", "B"):
            game.award_point(player)
        self.assertEqual(game.score(), "Deuce")

        game.award_point("A")
        self.assertEqual(game.score(), "Advantage A")
        game.award_point("B")
        self.assertEqual(game.score(), "Deuce")
        game.award_point("B")
        self.assertEqual(game.score(), "Advantage B")
        game.award_point("B")
        self.assertEqual(game.score(), "Game: B")

    def test_repeated_deuce_cycles_require_two_point_margin(self) -> None:
        game = TennisGame("A", "B")
        for _ in range(3):
            for player in ("A", "B", "A", "B", "A", "B"):
                game.award_point(player)
            self.assertEqual(game.score(), "Deuce")
            game.award_point("A")
            game.award_point("A")
            if game.is_over:
                break
        self.assertEqual(game.winner, "A")

    def test_invalid_players_are_rejected_without_changing_score(self) -> None:
        with self.assertRaises(ValueError):
            TennisGame("", "Bob")
        with self.assertRaises(ValueError):
            TennisGame("Alice", "Alice")
        game = TennisGame("Alice", "Bob")
        with self.assertRaises(ValueError):
            game.award_point("Mallory")
        self.assertEqual(game.score(), "0 - 0")


if __name__ == "__main__":
    unittest.main()
