"""Computer players for Pig."""

from pig.game import PigGame


class HoldAt:
    """A strategy that rolls until a turn limit or a winning score is reached."""

    def __init__(self, limit: int = 20) -> None:
        """A strategy that holds at the given turn-total limit."""
        self.limit = limit

    def wants_to_roll(self, game: PigGame) -> bool:
        """Return True if the current player should roll again, return False to hold."""
        reached_the_limit = game.turn_total >= self.limit
        holding_wins = game.scores[game.player] + game.turn_total >= game.goal
        return not (reached_the_limit or holding_wins)


def play_turn(game, strategy):
    rolls = []
    while strategy.wants_to_roll(game):
        die_face = game.roll()
        rolls.append(die_face)
        if die_face == 1:
            return rolls
    game.hold()
    return rolls
