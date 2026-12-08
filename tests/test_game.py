"""Tests for the board model and for complete scripted games."""

import io
import os
import sys
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from battleships import display  # noqa: E402
from battleships.board import EMPTY, HIT, MISS, SHIP, Board  # noqa: E402
from battleships.game import Game  # noqa: E402

FIXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")


def run_game(inputs, log_path):
    """Play a whole game with scripted answers and return what was printed."""
    answers = iter(inputs)

    def reader():
        return next(answers)

    buffer = io.StringIO()
    display.start_log(log_path)
    try:
        with redirect_stdout(buffer):
            Game(input_reader=reader).play()
    finally:
        display.close_log()
    return buffer.getvalue()


class BoardTest(unittest.TestCase):
    def test_new_board_is_empty(self):
        board = Board(10)
        self.assertTrue(all(cell == EMPTY for row in board.cells for cell in row))

    def test_place_ship_marks_the_covered_cells(self):
        board = Board(10)
        board.place_ship(1, 1, 5, "h")
        self.assertEqual(board[0, 0], SHIP)
        self.assertEqual(board[0, 4], SHIP)
        self.assertEqual(board[0, 5], EMPTY)

    def test_vertical_ship_uses_rows(self):
        board = Board(10)
        board.place_ship(3, 2, 3, "v")
        self.assertEqual(board[1, 2], SHIP)
        self.assertEqual(board[3, 2], SHIP)
        self.assertEqual(board[1, 3], EMPTY)

    def test_fits_rejects_ships_that_leave_the_board(self):
        board = Board(10)
        self.assertFalse(board.fits(9, 1, 5, "h"))
        self.assertTrue(board.fits(6, 1, 5, "h"))
        self.assertFalse(board.fits(1, 10, 2, "v"))

    def test_is_free_detects_overlap(self):
        board = Board(10)
        board.place_ship(1, 1, 5, "h")
        self.assertFalse(board.is_free(1, 1, 4, "h"))
        self.assertFalse(board.is_free(3, 1, 4, "h"))
        self.assertTrue(board.is_free(1, 2, 4, "h"))

    def test_ship_is_sunk_only_when_every_cell_was_hit(self):
        board = Board(10)
        board.place_ship(1, 1, 2, "h")
        self.assertFalse(board.is_sunk())
        board[0, 0] = HIT
        self.assertFalse(board.is_sunk())
        board[0, 1] = HIT
        self.assertTrue(board.is_sunk())

    def test_reset_clears_the_board(self):
        board = Board(10)
        board.place_ship(1, 1, 5, "h")
        board[0, 0] = MISS
        board.reset()
        self.assertTrue(all(cell == EMPTY for row in board.cells for cell in row))


class ScriptedGameTest(unittest.TestCase):
    def check_fixture(self, name):
        base = os.path.join(FIXTURES, name)
        with open(base + ".in", encoding="utf-8") as handle:
            inputs = [line.rstrip("\n") for line in handle]

        log_path = os.path.join(os.path.dirname(base), "transcript.log")
        try:
            printed = run_game(inputs, log_path)
            with open(log_path, encoding="utf-8") as handle:
                transcript = handle.read()
        finally:
            if os.path.exists(log_path):
                os.remove(log_path)

        with open(base + ".out", encoding="utf-8") as handle:
            expected = handle.read()

        self.assertEqual(expected, printed)
        self.assertTrue(transcript.startswith("Welcome to Ultimate Battleships"))
        return transcript

    def test_winning_game_matches_the_recorded_transcript(self):
        transcript = self.check_fixture("winning_game")
        self.assertIn("Player 1 has won!", transcript)

    def test_game_with_rejected_input_matches_the_recorded_transcript(self):
        transcript = self.check_fixture("error_game")
        self.assertIn("Incorrect coordinates given, please try again.", transcript)
        self.assertIn("is already placed, please try again.", transcript)
        self.assertIn("Player 2 has won!", transcript)


if __name__ == "__main__":
    unittest.main()
