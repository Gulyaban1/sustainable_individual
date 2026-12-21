"""Tests for pig.computer: a computer player for Pig, built test first."""

# The test list. Tick off each item as it turns green, [ ] to [x]:
#
# [ ] 1. HoldAt(20) rolls when the turn total is 0
# [ ] 2. HoldAt(20) holds when the turn total is 20
# ... the rest of the list, one line per item

import pytest

from pig.computer import HoldAt
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


# @pytest.mark.xfail(strict=True, reason="HoldAt does not decide yet")
def test_hold_at_20_rolls_when_the_turn_total_is_0(game):
    strategy = HoldAt(20)

    assert strategy.wants_to_roll(game)
