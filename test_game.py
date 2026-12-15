"""Unit tests for the Number Guessing Game. Run with: python -m unittest -v"""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import main


class HighScoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "scores.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_missing_file_returns_empty(self):
        self.assertEqual(main.load_high_scores(self.path), {})

    def test_corrupt_file_returns_empty(self):
        self.path.write_text("not json")
        self.assertEqual(main.load_high_scores(self.path), {})

    def test_new_record_saved_and_only_better_replaces(self):
        self.assertTrue(main.update_high_score("Easy", "Ayesha", 5, self.path))
        self.assertFalse(main.update_high_score("Easy", "Sara", 7, self.path))
        self.assertTrue(main.update_high_score("Easy", "Sara", 3, self.path))
        best = main.load_high_scores(self.path)["Easy"]
        self.assertEqual(best, {"player": "Sara", "attempts": 3})


class InputTests(unittest.TestCase):
    def test_get_guess_rejects_bad_input(self):
        with patch("builtins.input", side_effect=["abc", "", "0", "101", "42"]):
            self.assertEqual(main.get_guess(100), 42)

    def test_get_guess_quit(self):
        with patch("builtins.input", side_effect=["q"]):
            self.assertIsNone(main.get_guess(100))

    def test_choose_difficulty_retries(self):
        with patch("builtins.input", side_effect=["9", "x", "2"]):
            self.assertEqual(main.choose_difficulty()["name"], "Medium")


class GameTests(unittest.TestCase):
    def test_win(self):
        with patch("main.random.randint", return_value=30), \
             patch("main.update_high_score", return_value=False), \
             patch("builtins.input", side_effect=["1", "10", "30"]):
            self.assertTrue(main.play_round("Tester"))

    def test_lose_after_max_attempts(self):
        guesses = [str(n) for n in range(1, 11)]  # Easy has 10 attempts
        with patch("main.random.randint", return_value=50), \
             patch("builtins.input", side_effect=["1"] + guesses):
            self.assertFalse(main.play_round("Tester"))

    def test_repeated_guess_does_not_cost_attempt(self):
        # Easy: 10 attempts. 5 repeats should not use them up.
        inputs = ["1"] + ["5"] * 6 + ["20"]
        with patch("main.random.randint", return_value=20), \
             patch("main.update_high_score", return_value=False), \
             patch("builtins.input", side_effect=inputs):
            self.assertTrue(main.play_round("Tester"))

    def test_quit_mid_game(self):
        with patch("main.random.randint", return_value=20), \
             patch("builtins.input", side_effect=["1", "q"]):
            self.assertFalse(main.play_round("Tester"))

    def test_closeness_hint(self):
        self.assertIn("burning", main.closeness_hint(50, 51, 100))
        self.assertIn("warm", main.closeness_hint(50, 60, 100))
        self.assertIn("Cold", main.closeness_hint(1, 90, 100))


if __name__ == "__main__":
    unittest.main()
