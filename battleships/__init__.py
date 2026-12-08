"""A two-player terminal game of Battleships."""

from .board import SHIP_LENGTHS, Board
from .game import Game

__all__ = ["Board", "Game", "SHIP_LENGTHS"]
