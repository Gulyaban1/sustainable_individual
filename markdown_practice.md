# The dice example

## What it does

[dice.py](src/dice/dice.py) is where the domain logic lives, containing two classes for dice creation and rolling mechanics. [__main__.py](src/dice/__main__.py) serves as the entry point: it creates a `Hand` object, rolls the dice, and prints the formatted result to the terminal.

- `Die`: represents a single die and holds the logic to throw it. `__init__()` explicitly checks that a die has at least two sides, and `roll()` assigns a random number to `value` which adapts to the die's number of sides.
- `Hand`: creates a collection of `Die` objects. Rolls all of them via `roll()`, and calculates their sum with `total()`.

## The code

Initializer method in the `Die` class (shown below) is important, because it is defining what a die is, and setting up the random number generator. The die is created as a standard 6-sided die, has no value before being rolled (`None`), and uses the random number generator provided (or creates a standard one by default).

```python
def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
    if sides < 2:
        raise ValueError(f"a die needs at least 2 sides, got {sides}")
    self.sides = sides
    self._rng = rng or random.Random()
    self.value: int | None = None
```

In [test_dice.py](tests/dice/test_dice.py), the `FixedRandom` class is particularly interesting, because it gives us the opportunity to test the code without random values. It's initializer and `randint` methods provide the foundation to test the following methods, which can only be tested and trusted if we know what values were actually given to the dice beforehand:

- `test_roll_returns_what_the_generator_gives`
- `test_hand_total_is_the_sum_of_the_dice`

## Measurements

| Methods | Cyclomatic Complexity | Cognitive Complexity |
| :-- | --: | --: |
| `Die.__init__` | 3 | 2 |
| `Hand.__init__` | 3 | 1 |
| `Hand.total` | 3 | 1 |
| `Hand.roll` | 2 | 0 |
| `Die.roll` | 1 | 0 |

One may use the command `uv run poe metrics` on a bash or zsh terminal to replicate the test. According to results, all these methods in dice directory has very low complexity, which means that the code is easy to understand and maintain. 

## Test coverage

![Test coverage report for src/dice/dice.py showing 100% coverage across 19 statements with all lines highlighted in green](img/coverage.png)

*Figure 1. Line-by-line HTML test coverage for `src/dice/dice.py`.*

All 19 executable statements in `src/dice/dice.py` are covered by the test (100% coverage, with 0 missing and 0 partial lines).

## Diagrams

### Class Diagram

```mermaid
classDiagram
  class Hand {
    +list dice
    +roll() list
    +total() int
  }
  class Die {
    +int sides
    +int value
    +roll() int
  }
  Hand "1" *-- "*" Die : contains
```

### Flowchart

```mermaid
flowchart TD
  Start([Start main]) --> CreateHand[Create Hand with 5 Die objects]
  CreateHand --> Loop{More dice to roll?}
  Loop -- Yes --> RollDie[Roll die: randint 1 to sides]
  RollDie --> Loop
  Loop -- No --> Total[Calculate Hand.total]
  Total --> Print[Print rolled values and total]
  Print --> End([End])
```
