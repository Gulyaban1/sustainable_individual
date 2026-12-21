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
#
# [x] 8. rolls until the strategy holds, then holds: dice 6, 6, 6, 4 give 22, and it is Bo's turn
# [x] 9. stops on a 1: dice 5, 1 give a score of 0, and it is Bo's turn
# [x] 10. returns the values it rolled: dice 6, 6, 6, 4 return [6, 6, 6, 4]
# [x] 11. can win the game: score 95, a 6, and Ada has won
# [ ] 12. two computer players play a whole game to the end

import pytest

from pig.computer import HoldAt, play_turn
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


# @pytest.mark.xfail(strict=True, reason="play_turn does not play yet")
def test_play_turn_rolls_until_the_limit_then_holds(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 22
    assert game.player == "Bo"


# @pytest.mark.xfail(strict=True, reason="play_turn does not stop on a 1 yet")
def test_turn_stops_on_one_and_turn_total_is_zero(game, fake_die):
    game.die = fake_die(5, 1)

    play_turn(game, HoldAt(20))

    assert game.scores["Ada"] == 0
    assert game.player == "Bo"


# @pytest.mark.xfail(strict=True, reason="play_turn does not return rolled values yet")
def test_turn_returns_the_rolled_values(game, fake_die):
    game.die = fake_die(6, 6, 6, 4)

    player_rolls = play_turn(game, HoldAt(20))

    assert player_rolls == [6, 6, 6, 4]


def test_one_can_win_the_game(game, fake_die):
    game.scores["Ada"] = 95
    game.die = fake_die(6)

    play_turn(game, HoldAt(20))

    assert game.winner == "Ada" and game.is_over()


def test_a_game_between_two_computer_players_ends():
    game = PigGame(["Ada", "Bo"])
    players = {"Ada": HoldAt(20), "Bo": HoldAt(25)}

    while not game.is_over():
        play_turn(game, players[game.player])

    assert game.scores[game.winner] >= 100
