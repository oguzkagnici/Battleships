"""Entry point: python3 main.py"""

from battleships import display
from battleships.game import Game

TRANSCRIPT = "UltimateBattleships.txt"


def main():
    display.start_log(TRANSCRIPT)
    try:
        Game().play()
    except (EOFError, KeyboardInterrupt):
        print()
    finally:
        display.close_log()


if __name__ == "__main__":
    main()
