"""Pig in the terminal, you against the computer.

Written the right way: it works, it has tests, and it is not hard to test.
"""

import random
import time
from collections.abc import Callable
from typing import Literal

GOAL = 100
COMPUTER_HOLDS_AT = 20


def is_hold(answer: str) -> bool:
    """True if the answer means hold: h, in either case."""
    return answer.strip().lower() == "h"


def roll_die() -> int:
    """Roll a single six-sided die and return the result (1-6)."""
    return random.randint(1, 6)


def human_turn(
    score: int,
    say: Callable[[str], None] = print,
    ask: Callable[[str], str] = input,
    roll: Callable[[], int] = roll_die,
) -> int:
    """Run one turn for the human player and return the updated score."""
    turn_total = 0
    while True:
        answer = ask(f"Your turn total is {turn_total}. Roll or hold? [r/h] ")
        if is_hold(answer):
            new_score = score + turn_total
            say(f"You hold. Your score is {new_score}.")
            return new_score
        value = roll()
        if value == 1:
            say("You rolled a 1 and lose your turn total.")
            return score
        turn_total += value
        say(f"You rolled a {value}.")


def computer_wants_to_roll(score: int, turn_total: int) -> bool:
    """Return True if the computer should roll again."""
    return turn_total < COMPUTER_HOLDS_AT and score + turn_total < GOAL


def computer_turn(
    score: int,
    say: Callable[[str], None] = print,
    roll: Callable[[], int] = roll_die,
    pause: float = 0.5,
) -> int:
    """Run one turn for the computer and return the updated score."""
    turn_total = 0
    while computer_wants_to_roll(score, turn_total):
        time.sleep(pause)  # so that you can follow what the computer does
        value = roll()
        if value == 1:
            say("The computer rolled a 1 and loses its turn total.")
            return score
        turn_total += value
        say(f"The computer rolled a {value}.")
    new_score = score + turn_total
    say(f"The computer holds. Its score is {new_score}.")
    return new_score


def play(
    say: Callable[[str], None] = print,
    ask: Callable[[str], str] = input,
    roll: Callable[[], int] = roll_die,
    pause: float = 0.5,
) -> Literal["you", "computer"]:
    """Play one full game of Pig and return the winner ('you' or 'computer')."""
    your_score = 0
    computer_score = 0
    say(f"Pig: the first to {GOAL} wins. A 1 loses your turn total.")
    while True:
        your_score = human_turn(your_score, say=say, ask=ask, roll=roll)
        if your_score >= GOAL:
            say("You win!")
            return "you"
        computer_score = computer_turn(computer_score, say=say, roll=roll, pause=pause)
        if computer_score >= GOAL:
            say("The computer wins.")
            return "computer"
        say(f"You have {your_score}, the computer {computer_score}.")


def main() -> None:
    """Run games of Pig until the player chooses to quit."""
    while True:
        play()
        if input("Play again? [y/n] ") != "y":
            print("Bye!")
            return
