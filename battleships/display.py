"""Console and log output for the game.

These message helpers were supplied with the assignment and are kept as they
were, including the places where the transcript written to the log file differs
from the transcript printed to the terminal. Keeping them unchanged is what makes
the output of this refactor identical to the original program.
"""

_log = None


def start_log(path):
    """Open the transcript file that mirrors everything printed."""
    global _log
    _log = open(path, "w", encoding="utf-8")


def close_log():
    global _log
    if _log is not None:
        _log.close()
        _log = None


# Ultimate Battleships

def print_ships_to_be_placed():
    print("Ships to be placed:", end=" ")
    if _log is not None:
        _log.write("Ships to be placed: ")


def print_single_element(elem):
    print(str(elem), end=" ")
    if _log is not None:
        _log.write(str(elem) + " ")


def print_empty_line():
    print()
    if _log is not None:
        _log.write("\n")


# n expected to be str or int.
def print_player_turn_to_place(n):
    print("It is Player {}'s turn to place their ships.".format(n))
    if _log is not None:
        _log.write("It is Player {}'s turn to place their ships.\n".format(n))


def print_to_place_ships():
    print("Enter a name, coordinates and orientation to place a ship (Example: Carrier 1 5 h) :", end=" ")
    if _log is not None:
        _log.write("Enter a name, coordinates and orientation to place a ship (Example: Carrier 1 5 h) : \n")
        # There is a \n because we want the board to start printing on the next line.


def print_incorrect_input_format():
    print("Input is in incorrect format, please try again.")
    if _log is not None:
        _log.write("Input is in incorrect format, please try again.\n")


def print_incorrect_coordinates():
    print("Incorrect coordinates given, please try again.")
    if _log is not None:
        _log.write("Incorrect coordinates given, please try again.\n")


def print_incorrect_ship_name():
    print("Incorrect ship name given, please try again.")
    if _log is not None:
        _log.write("Incorrect ship name given, please try again.\n")


def print_incorrect_orientation():
    print("Incorrect orientation given, please try again.")
    if _log is not None:
        _log.write("Incorrect orientation given, please try again.\n")


# ship expected to be str.
def print_ship_is_already_placed(ship):
    print(ship, "is already placed, please try again.")
    if _log is not None:
        _log.write(ship + " is already placed, please try again.\n")


# ship expected to be str.
def print_ship_cannot_be_placed_outside(ship):
    print(ship, "cannot be placed outside the board, please try again.")
    if _log is not None:
        _log.write(ship + " cannot be placed outside the board, please try again.\n")


# ship expected to be str.
def print_ship_cannot_be_placed_occupied(ship):
    print(ship, "cannot be placed to an already occupied space, please try again.")
    if _log is not None:
        _log.write(ship + " cannot be placed to an already occupied space, please try again.\n")


def print_confirm_placement():
    print("Confirm placement Y/N :", end=" ")
    if _log is not None:
        _log.write("Confirm placement Y/N : \n")


# n expected to be str or int.
def print_player_turn_to_strike(n):
    print("It is Player {}'s turn to strike.".format(n))
    if _log is not None:
        _log.write("It is Player {}'s turn to strike.\n".format(n))


def print_choose_target_coordinates():
    print("Choose target coordinates :", end=" ")
    if _log is not None:
        _log.write("Choose target coordinates : ")


def print_miss():
    print("Miss.")
    if _log is not None:
        _log.write("Miss.\n")


# n expected to be str or int.
def print_type_done_to_yield(n):
    print("Type done to yield your turn to player {} :".format(n), end=" ")
    if _log is not None:
        _log.write("Type done to yield your turn to player {} : \n".format(n))


def print_tile_already_struck():
    print("That tile has already been struck. Choose another target.")
    if _log is not None:
        _log.write("That tile has already been struck. Choose another target.\n")


def print_hit():
    print("Hit!")
    if _log is not None:
        _log.write("Hit!\n")


# n expected to be str or int.
def print_player_won(n):
    print("Player {} has won!".format(n))
    if _log is not None:
        _log.write("Player {} has won!\n".format(n))


def print_thanks_for_playing():
    print("Thanks for playing.")
    if _log is not None:
        _log.write("Thanks for playing.\n")


# my_list expected to be a 3-dimensional list, formed from two 2-dimensional lists containing the boards of each player.
def print_3d_list(my_list):
    first_d = len(my_list[0])
    for row_ind in range(first_d):
        second_d = len(my_list[0][row_ind])
        print("{:<2}".format(row_ind + 1), end=' ')
        for col_ind in range(second_d):
            print(my_list[0][row_ind][col_ind], end=' ')
        print("\t\t\t", end='')
        print("{:<2}".format(row_ind + 1), end=' ')
        for col_ind in range(second_d):
            print(my_list[1][row_ind][col_ind], end=' ')
        print()
    print("", end='   ')
    for row_ind in range(first_d):
        print(row_ind + 1, end=' ')
    print("\t\t", end='   ')
    for row_ind in range(first_d):
        print(row_ind + 1, end=' ')
    print("\nPlayer 1\t\t\t\t\t\tPlayer 2")
    print()

    if _log is not None:
        first_d = len(my_list[0])
        for row_ind in range(first_d):
            second_d = len(my_list[0][row_ind])
            _log.write("{:<2} ".format(row_ind + 1))
            for col_ind in range(second_d):
                _log.write(my_list[0][row_ind][col_ind] + " ")
            _log.write("\t\t\t")
            _log.write("{:<2} ".format(row_ind + 1))
            for col_ind in range(second_d):
                _log.write(my_list[1][row_ind][col_ind] + " ")
            _log.write("\n")
        _log.write("   ")
        for row_ind in range(first_d):
            _log.write(str(row_ind + 1) + " ")
        _log.write("\t\t   ")
        for row_ind in range(first_d):
            _log.write(str(row_ind + 1) + " ")
        _log.write("\nPlayer 1\t\t\t\t\t\tPlayer 2\n")
        _log.write("\n")


def print_rules():
    print("Welcome to Ultimate Battleships")
    print("This is a game for 2 people, to be played on two 10x10 boards.")
    print(
        "There are 5 ships in the game:  Carrier (occupies 5 spaces), Battleship (4), Cruiser (3), Submarine (3), and Destroyer (2).")
    print(
        "First, the ships are placed. Ships can be placed on any unoccupied space on the board. The entire ship must be on board.")
    print(
        "Write the ship's name, followed by an x y coordinate, and the orientation (v for vertical or h for horizontal) to place the ship.")
    print("If a player is placing a ship with horizontal orientation, they need to give the leftmost coordinate.")
    print("If a player is placing a ship with vertical orientation, they need to give the uppermost coordinate.")
    print(
        "Player 1 places first, then Player 2 places. Afterwards, players take turns (starting from Player 1) to strike and sink enemy ships by guessing their location on the board.")
    print("Guesses are again x y coordinates. Do not look at the board when it is the other player's turn.")
    print("The last player to have an unsunk ship wins.")
    print("Have fun!")
    print()

    if _log is not None:
        _log.write("Welcome to Ultimate Battleships\n")
        _log.write("This is a game for 2 people, to be played on two 10x10 boards.\n")
        _log.write(
            "There are 5 ships in the game:  Carrier (occupies 5 spaces), Battleship (4), Cruiser (3), Submarine (3), and Destroyer (2).\n")
        _log.write(
            "First, the ships are placed. Ships can be placed on any unoccupied space on the board. The entire ship must be on board.\n")
        _log.write(
            "Write the ship's name, followed by an x y coordinate, and the orientation (v for vertical or h for horizontal) to place the ship.\n")
        _log.write(
            "If a player is placing a ship with horizontal orientation, they need to give the leftmost coordinate.\n")
        _log.write(
            "If a player is placing a ship with vertical orientation, they need to give the uppermost coordinate.\n")
        _log.write(
            "Player 1 places first, then Player 2 places. Afterwards, players take turns (starting from Player 1) to strike and sink enemy ships by guessing their location on the board.\n")
        _log.write("Guesses are again x y coordinates. Do not look at the board when it is the other player's turn.\n")
        _log.write("The last player to have an unsunk ship wins.\n")
        _log.write("Have fun!\n")
        _log.write("\n")


