"""The game board: ship placement, strikes and occupancy checks."""

EMPTY = "-"
SHIP = "#"
HIT = "!"
MISS = "O"

SHIP_LENGTHS = {
    "carrier": 5,
    "battleship": 4,
    "cruiser": 3,
    "submarine": 3,
    "destroyer": 2,
}

SHIP_NAMES = ["Carrier", "Battleship", "Cruiser", "Submarine", "Destroyer"]


class Board:
    """A square grid of cells, each holding one character.

    Coordinates used by the game are one based, ``x`` is the column and ``y`` is
    the row, so ``(1, 1)`` is the top-left cell.
    """

    def __init__(self, size):
        self.size = size
        self.cells = [[EMPTY for _ in range(size)] for _ in range(size)]

    def reset(self):
        self.cells = [[EMPTY for _ in range(self.size)] for _ in range(self.size)]

    def __getitem__(self, position):
        row, column = position
        return self.cells[row][column]

    def __setitem__(self, position, value):
        row, column = position
        self.cells[row][column] = value

    def contains(self, x, y):
        return 1 <= x <= self.size and 1 <= y <= self.size

    def cells_of(self, x, y, length, orientation):
        """Cells covered by a ship of ``length`` starting at ``(x, y)``."""
        if orientation == "h":
            return [(y - 1, column) for column in range(x - 1, x - 1 + length)]
        return [(row, x - 1) for row in range(y - 1, y - 1 + length)]

    def fits(self, x, y, length, orientation):
        """Whether the ship stays inside the board."""
        if orientation == "h":
            return x - 1 + length <= self.size
        return y - 1 + length <= self.size

    def is_free(self, x, y, length, orientation):
        """Whether every cell the ship would cover is still empty."""
        return all(self[cell] == EMPTY for cell in self.cells_of(x, y, length, orientation))

    def place_ship(self, x, y, length, orientation):
        for cell in self.cells_of(x, y, length, orientation):
            self[cell] = SHIP

    def is_sunk(self):
        """True when no ship cell is left."""
        return all(cell != SHIP for row in self.cells for cell in row)
