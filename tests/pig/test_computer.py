"""Tests for pig.computer: a computer player for Pig, built test first."""

# The test list. Tick off each item as it turns green, [ ] to [x]:
#
# [x] 1. HoldAt(20) rolls when the turn total is 0
# [x] 2. HoldAt(20) holds when the turn total is 20
# [x] 3. HoldAt(20) rolls when the turn total is 19, and holds at 25
# [x] 4. the limit is 20 by default
# [x] 5. the limit can be chosen: HoldAt(10) holds at 10
# [x] 6. holds below the limit when holding wins the game: score 95, turn total 5, goal 100
# [x] 7. rolls when holding is one short of winning: score 95, turn total 4

import pytest

from pig.computer import HoldAt
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


# Combined with
# test_hold_at_20_rolls_when_turn_total_is_19_and_holds_at_25()
# @pytest.mark.xfail(strict=True, reason="HoldAt does not decide yet")
# def test_hold_at_20_rolls_when_the_turn_total_is_0(game):
#     strategy = HoldAt(20)

#     assert strategy.wants_to_roll(game)


# Combined with
# test_hold_at_20_rolls_when_turn_total_is_19_and_holds_at_25()
# @pytest.mark.xfail(strict=True, reason="HoldAt always returns True")
# def test_hold_at_20_holds_when_the_turn_total_is_20(game):
#     strategy = HoldAt(20)
#     game.turn_total = 20

#     assert not strategy.wants_to_roll(game)


@pytest.mark.parametrize(
    ("turn_total", "expected"),
    [
        (0, True),
        (19, True),  # Rolls below the limit
        (20, False),
        (25, False),  # Holds above the limit
    ],
)
def test_hold_at_20_rolls_when_turn_total_is_19_and_holds_at_25(game, turn_total, expected):
    strategy = HoldAt(20)
    game.turn_total = turn_total

    assert strategy.wants_to_roll(game) is expected


@pytest.mark.parametrize(
    ("turn_total", "expected"),
    [
        (19, True),  # Rolls below the default limit
        (20, False),  # Holds at the default limit
    ],
)
# @pytest.mark.xfail(strict=True, reason="HoldAt has no default limit yet")
def test_the_limit_is_20_by_default(game, turn_total, expected):
    strategy = HoldAt()  # without any argument to test the default
    game.turn_total = turn_total

    assert strategy.wants_to_roll(game) is expected


def test_the_limit_can_be_chosen(game):
    strategy = HoldAt(10)
    game.turn_total = 10

    assert not strategy.wants_to_roll(game)


# @pytest.mark.xfail(strict=True, reason="Logic not implemented yet")
def test_holds_below_the_limit_when_holding_wins_the_game(game):
    strategy = HoldAt()
    game.scores[game.player] = 95
    game.turn_total = 5

    assert not strategy.wants_to_roll(game)


def test_rolls_when_holding_is_one_short_of_winning(game):
    strategy = HoldAt()
    game.scores[game.player] = 95
    game.turn_total = 4

    assert strategy.wants_to_roll(game)
