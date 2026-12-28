"""Unit tests for pig_cli.play."""

import pytest

from pig_cli.play import computer_turn, computer_wants_to_roll, human_turn, is_hold, play


def answers(*replies: str):
    remaining = iter(replies)
    return lambda prompt: next(remaining)


def dice(*values: int):
    remaining = iter(values)
    return lambda: next(remaining)


def test_your_rolls_add_up_and_a_hold_adds_them_to_your_score():
    said = []

    score = human_turn(10, roll=dice(4, 5), ask=answers("r", "r", "h"), say=said.append)

    assert score == 19
    assert said == ["You rolled a 4.", "You rolled a 5.", "You hold. Your score is 19."]


def test_rolling_one_ends_the_turn_for_player():
    said = []

    score = human_turn(10, roll=dice(6, 1), ask=answers("r", "r"), say=said.append)

    assert score == 10
    assert said == ["You rolled a 6.", "You rolled a 1 and lose your turn total."]


def test_computer_rolls_until_reaching_twenty():
    said = []

    score = computer_turn(0, roll=dice(6, 6, 6, 2), pause=0, say=said.append)

    assert score == 20
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 2.",
        "The computer holds. Its score is 20.",
    ]


def test_computer_stops_when_reaches_the_main_goal_even_hand_is_less_than_20():
    said = []

    score = computer_turn(83, roll=dice(6, 6, 5), pause=0, say=said.append)

    assert score == 100
    assert said == [
        "The computer rolled a 6.",
        "The computer rolled a 6.",
        "The computer rolled a 5.",
        "The computer holds. Its score is 100.",
    ]


def test_rolling_one_ends_the_turn_for_computer():
    said = []

    score = computer_turn(93, roll=dice(6, 1), pause=0, say=said.append)

    assert score == 93
    assert said == ["The computer rolled a 6.", "The computer rolled a 1 and loses its turn total."]


def test_human_can_win():
    said = []

    winner = play(
        pause=0,
        roll=dice(*([6] * 17)),
        ask=answers(*(["r"] * 17), "h"),
        say=said.append,
    )

    assert winner == "you"
    assert said[-1] == "You win!"


def test_computer_can_win():
    said = []

    winner = play(
        pause=0,
        roll=dice(*([6] * 17)),
        ask=answers(*(["h"] * 5)),
        say=said.append,
    )

    assert winner == "computer"
    assert "You have 0, the computer 96." in said
    assert said[-1] == "The computer wins."


@pytest.mark.parametrize("answer", ["h", "H", " h ", "\th\n"])
def test_is_hold_accepts_h_regardless_of_case_or_whitespace(answer):
    assert is_hold(answer)


@pytest.mark.parametrize("answer", ["a", "B", "", " ", "hold", "%"])
def test_is_hold_returns_false_for_any_other_answer(answer):
    assert not is_hold(answer)


def test_computer_rolls_below_below_goal():
    assert computer_wants_to_roll(80, 19)


def test_computer_does_not_roll_above_goal():
    assert not computer_wants_to_roll(90, 10)


def test_computer_holds_when_the_hand_is_exactly_twenty():
    assert not computer_wants_to_roll(0, 20)


def test_computer_holds_when_the_hand_is_above_twenty():
    assert not computer_wants_to_roll(0, 21)


def test_computer_does_not_roll_when_hand_is_twenty_even_if_one_below_goal():
    assert not computer_wants_to_roll(79, 20)
