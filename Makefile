PYTHON ?= python3

.RECIPEPREFIX = >
.PHONY: all test clean

all:
> @echo "Run the game with: $(PYTHON) main.py"

test:
> $(PYTHON) -m unittest discover -s tests

clean:
> find . -name __pycache__ -type d -prune -exec rm -rf {} +
> rm -f UltimateBattleships.txt
