"""Placement and battle phases of the game."""

from . import display
from .board import EMPTY, HIT, MISS, SHIP, SHIP_LENGTHS, SHIP_NAMES, Board

BOARD_SIZE = 10


class Player:
    """One player: their own board, their knowledge of the enemy and their ships."""

    def __init__(self, number, size=BOARD_SIZE):
        self.number = number
        self.board = Board(size)
        self.tracking = Board(size)
        self.remaining = list(SHIP_NAMES)
        self.placed = []
        self.confirmation = " "
        self.yield_confirmation = "done"


class Game:
    def __init__(self, size=BOARD_SIZE, input_reader=None):
        self.size = size
        self.read_input = input_reader if input_reader is not None else input
        self.players = [Player(1, size), Player(2, size)]
        self.current_player = 0

    # ------------------------------------------------------------------ setup

    def play(self):
        display.print_rules()
        self.players[0].tracking = Board(self.size)
        display.print_3d_list(self.view_for(0))
        self.place_ships(self.players[0])
        display.print_3d_list(self.view_for(1))
        self.place_ships(self.players[1])
        display.print_3d_list(self.view_for(0))
        self.battle()
        display.print_thanks_for_playing()

    def view_for(self, index):
        """The two boards a player sees, own board first for player one."""
        player = self.players[index]
        if index == 0:
            return [player.board.cells, player.tracking.cells]
        return [player.tracking.cells, player.board.cells]

    # -------------------------------------------------------------- placement

    def place_ships(self, player):
        while player.remaining:
            display.print_ships_to_be_placed()
            for ship in player.remaining:
                display.print_single_element(ship)
            display.print_empty_line()
            display.print_player_turn_to_place(player.number)
            display.print_to_place_ships()

            tokens = self.read_input().lower().strip().split()
            if not self._place_from_tokens(player, tokens):
                continue

            display.print_3d_list(self.view_for(player.number - 1))
            self._confirm_placement(player)

    def _place_from_tokens(self, player, tokens):
        """Try to place the ship described by ``tokens``.

        Returns True when the ship was placed, False when the input was rejected
        and the player has to try again.
        """
        if len(tokens) < 4 or not tokens[1].isdigit() or not tokens[2].isdigit():
            try:
                int(tokens[1])
                int(tokens[2])
                display.print_incorrect_coordinates()
            except (IndexError, ValueError):
                display.print_incorrect_input_format()
            display.print_3d_list(self.view_for(player.number - 1))
            return False

        x, y = int(tokens[1]), int(tokens[2])
        if not player.board.contains(x, y):
            display.print_incorrect_coordinates()
            display.print_3d_list(self.view_for(player.number - 1))
            return False

        name = tokens[0]
        if name not in SHIP_LENGTHS:
            display.print_incorrect_ship_name()
            display.print_3d_list(self.view_for(player.number - 1))
            return False

        orientation = tokens[3]
        if orientation not in ("h", "v"):
            display.print_incorrect_orientation()
            display.print_3d_list(self.view_for(player.number - 1))
            return False

        if name in player.placed:
            display.print_ship_is_already_placed(name.capitalize())
            display.print_3d_list(self.view_for(player.number - 1))
            return False

        length = SHIP_LENGTHS[name]
        if not player.board.fits(x, y, length, orientation):
            display.print_ship_cannot_be_placed_outside(name.capitalize())
            display.print_3d_list(self.view_for(player.number - 1))
            return False

        if not player.board.is_free(x, y, length, orientation):
            display.print_ship_cannot_be_placed_occupied(name.capitalize())
            display.print_3d_list(self.view_for(player.number - 1))
            return False

        player.board.place_ship(x, y, length, orientation)
        player.remaining.remove(next(ship for ship in SHIP_NAMES if ship.lower() == name))
        player.placed.append(name)
        return True

    def _confirm_placement(self, player):
        """Ask whether the finished layout is acceptable and reset it if not."""
        while not player.remaining and player.confirmation.lower() not in ("y", "n"):
            display.print_confirm_placement()
            player.confirmation = self.read_input()
            if player.confirmation.lower() == "n":
                player.board.reset()
                player.remaining = list(SHIP_NAMES)
                player.placed.clear()
                player.confirmation = " "
                display.print_3d_list(self.view_for(player.number - 1))

    # ----------------------------------------------------------------- battle

    def battle(self):
        while not self.players[0].board.is_sunk() and not self.players[1].board.is_sunk():
            self._take_turn(self.players[self.current_player])

        if self.players[1].board.is_sunk():
            display.print_player_won(1)
        elif self.players[0].board.is_sunk():
            display.print_player_won(2)

    def _take_turn(self, player):
        attacker_index = player.number - 1
        defender = self.players[1 - attacker_index]

        display.print_player_turn_to_strike(player.number)
        display.print_choose_target_coordinates()
        tokens = self.read_input().lower().strip().split()

        if len(tokens) < 2 or not tokens[0].isdigit() or not tokens[1].isdigit():
            try:
                int(tokens[0])
                int(tokens[1])
                display.print_incorrect_coordinates()
            except (IndexError, ValueError):
                display.print_incorrect_input_format()
            display.print_3d_list(self.view_for(attacker_index))
            return

        x, y = int(tokens[0]), int(tokens[1])
        if not player.tracking.contains(x, y):
            display.print_incorrect_coordinates()
            display.print_3d_list(self.view_for(attacker_index))
            return

        row, column = y - 1, x - 1
        if player.tracking[row, column] in (MISS, HIT):
            display.print_tile_already_struck()
            display.print_3d_list(self.view_for(attacker_index))
            return

        if defender.board[row, column] == SHIP:
            defender.board[row, column] = HIT
            player.tracking[row, column] = HIT
            display.print_hit()
            display.print_3d_list(self.view_for(attacker_index))
            return

        if defender.board[row, column] == EMPTY:
            defender.board[row, column] = MISS
            player.tracking[row, column] = MISS
            display.print_miss()
            self.current_player = 1 - attacker_index
            self._yield_turn(player)

    def _yield_turn(self, player):
        """After a miss the player confirms that the terminal can be handed over."""
        player.yield_confirmation = " "
        while player.yield_confirmation.lower() != "done":
            display.print_type_done_to_yield(3 - player.number)
            player.yield_confirmation = self.read_input()
            if player.yield_confirmation.lower() == "done":
                display.print_3d_list(self.view_for(2 - player.number))
