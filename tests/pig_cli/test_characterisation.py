"""Characterisation tests for pig_cli: they pin down what the game does today, bugs and all."""

import contextlib
import io

import pytest

from pig_cli.play import main


@pytest.fixture
def run(monkeypatch, capsys):
    """Run the game with the answers and dice until the answers run out; return the output."""

    def run_game(answers: list[str], dice: list[int]) -> str:
        monkeypatch.setattr("sys.stdin", io.StringIO("".join(f"{a}\n" for a in answers)))
        rolls = iter(dice)
        monkeypatch.setattr("random.randint", lambda a, b: next(rolls))
        monkeypatch.setattr("time.sleep", lambda seconds: None)
        with contextlib.suppress(EOFError):
            main()
        return capsys.readouterr().out

    return run_game


def test_you_roll_and_hold_then_the_computer_rolls_to_its_limit(run):
    output = run(["r", "r", "h"], [4, 5, 6, 6, 6, 4])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 4.\n"
        "Your turn total is 4. Roll or hold? [r/h] You rolled a 5.\n"
        "Your turn total is 9. Roll or hold? [r/h] You hold. Your score is 9.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 6.\n"
        "The computer rolled a 4.\n"
        "The computer holds. Its score is 22.\n"
        "You have 9, the computer 22.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


def test_a_one_loses_the_turn_total_for_both_players(run):
    output = run(["r"], [1, 1])

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
        "You rolled a 1 and lose your turn total.\n"
        "The computer rolled a 1 and loses its turn total.\n"
        "You have 0, the computer 0.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


@pytest.mark.parametrize("answer", ["x", "", " ", "Z"])
def test_any_answer_but_h_rolls(run, answer):
    output = run([answer], [4, 1])

    assert "You rolled a 4.\n" in output


@pytest.mark.parametrize("answer", ["H", " h "])
def test_h_with_any_case_or_spaces_holds(run, answer):
    output = run([answer], [1])

    assert "You hold. Your score is 0.\n" in output


def test_roll_102_hold_and_answer_n_to_play_again_quits(run):
    answers = ["r"] * 17 + ["h", "n"]
    dice = [6] * 17

    output = run(answers, dice)

    assert output == (
        "Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 6. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 12. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 18. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 24. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 30. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 36. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 42. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 48. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 54. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 60. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 66. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 72. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 78. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 84. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 90. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 96. Roll or hold? [r/h] You rolled a 6.\n"
        "Your turn total is 102. Roll or hold? [r/h] You hold. Your score is 102.\n"
        "You win!\n"
        "Play again? [y/n] Bye!\n"
    )


def test_computer_wins_by_holding_below_its_limit_y_starts_new_game(run):
    answers = ["h"] * 5 + ["y"]
    dice = [6] * 17

    output = run(answers, dice)

    assert output.endswith(
        "You have 0, the computer 96.\n"
        "Your turn total is 0. Roll or hold? [r/h] You hold. Your score is 0.\n"
        "The computer rolled a 6.\n"
        "The computer holds. Its score is 102.\n"
        "The computer wins.\n"
        "Play again? [y/n] Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )


@pytest.mark.parametrize("answer", ["n", " y ", "Y", "", " "])
def test_which_answers_play_again(run, answer):
    answers = ["r"] * 17 + ["h", answer]
    dice = [6] * 17

    output = run(answers, dice)

    assert output.endswith("Play again? [y/n] Bye!\n")


def test_which_answer_quits_the_game(run):
    answer = ["r"] * 17 + ["h", "y"]
    dice = [6] * 17

    output = run(answer, dice)

    assert output.endswith(
        "Your turn total is 102. Roll or hold? [r/h] You hold. Your score is 102.\n"
        "You win!\n"
        "Play again? [y/n] Pig: the first to 100 wins. A 1 loses your turn total.\n"
        "Your turn total is 0. Roll or hold? [r/h] "
    )
