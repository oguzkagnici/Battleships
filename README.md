# Ultimate Battleships

A two-player Battleships game for the terminal. Each player places five ships on
a 10x10 board, then the players take turns guessing coordinates until one fleet is
destroyed. Everything printed during a game is also written to
`UltimateBattleships.txt`.

The game was written as a university assignment: the course supplied the message
helpers and the students wrote the game logic, which ended up as two nearly
identical copies of the same loops. This version keeps the supplied helpers
untouched and moves the duplicated logic into a `Game` class with a single
placement phase and a single battle loop.

## Rules

- There are five ships: Carrier (5 cells), Battleship (4), Cruiser (3),
  Submarine (3) and Destroyer (2).
- Ships may touch but may not overlap, and every cell must be on the board.
- To place a ship write its name, then `x y` coordinates, then the orientation
  (`h` for horizontal, `v` for vertical), for example `Carrier 1 5 h`.
  For a horizontal ship the leftmost cell is given, for a vertical ship the
  topmost cell.
- After all five ships are placed the player confirms the layout with `y` or
  rejects it with `n` to start over.
- Guessing uses `x y` coordinates as well. A hit lets the player guess again; a
  miss hands the turn over, and the player types `done` to confirm.
- The last player with a surviving ship wins.

## Project layout

```
.
├── Makefile
├── README.md
├── battleships
│   ├── board.py       # grid, ship placement, hits, misses
│   ├── display.py     # the message helpers supplied with the assignment
│   └── game.py        # placement phase, battle phase, turn handling
├── main.py            # entry point
└── tests
    ├── fixtures       # recorded games used as regression tests
    └── test_game.py
```

## Requirements

Python 3.8 or newer. No third-party packages are needed.

## Running

```sh
python3 main.py
```

The board is printed after every action. `Ctrl+C` or `Ctrl+D` ends the game.

## How it works

`battleships.board.Board` is a grid of characters (`-` empty, `#` ship,
`!` hit, `O` miss) with the placement and strike queries the game needs:
`fits`, `is_free`, `place_ship` and `is_sunk`.

Each `Player` owns two boards: their own `board` and a `tracking` board holding
what they know about the opponent. That split is what lets the game print the
current player's fleet next to their view of the enemy without leaking ship
positions, and it replaces the four hand-maintained grids of the original.

`Game.play` runs the three phases: print the rules, let player one and then
player two place their ships, then loop over strikes. `_take_turn` validates one
guess, applies it and decides whether the same player continues. On a miss the
turn passes and `_yield_turn` waits for `done`.

`battleships.display` contains the assignment's print helpers. They are kept as
they were on purpose: the transcript they write to the log file differs from what
they print to the terminal in a few places, and keeping them unchanged is what
makes this refactor output-identical to the original program.

## Tests

```sh
make test          # or: python3 -m unittest discover -s tests
```

The board tests cover placement, overlap detection, sinking and resetting. Two
further tests replay the games in `tests/fixtures` through a scripted input
reader and compare the complete terminal output, character for character, with
the transcripts recorded from the original implementation. One of them plays a
game that includes rejected placements, a rejected layout, invalid guesses and
misses, so the error messages and turn handling are covered too.

## Notes

- The original guess validation accepted `0` as a coordinate, which silently
  addressed the last row or column; coordinates are now checked against the
  board.
- The original `except:` around the whole game hid every error, including
  `Ctrl+D`. The game now stops cleanly on `EOFError` or `KeyboardInterrupt`.
