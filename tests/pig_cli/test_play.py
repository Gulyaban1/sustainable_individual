"""Unit tests for pig_cli.play."""

import pytest

from pig_cli.play import computer_wants_to_roll, is_hold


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
