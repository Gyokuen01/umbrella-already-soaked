"""Checks for the umbrella excuse entry. Stdlib only, no network."""

import subprocess
import sys

import main


def run_program():
    result = subprocess.run(
        [sys.executable, "main.py"],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def test_tournament_size():
    assert 24 <= len(main.CANDIDATES) <= 32
    assert len(set(main.CANDIDATES)) == len(main.CANDIDATES)


def test_winner_is_the_expected_line():
    assert main.winner() == main.EXPECTED_WINNER


def test_winner_has_all_three_layers():
    line = main.winner()
    assert main.layer_score(line, main.SPECIFIC_MARKERS) > 0
    assert main.layer_score(line, main.ESCALATION_MARKERS) > 0
    assert main.layer_score(line, main.TWIST_MARKERS) > 0


def test_one_line_within_limit():
    line = main.winner()
    assert "\n" not in line
    assert len(line) <= 280
    assert line.endswith(".")


def test_title_is_the_twist_fragment():
    assert main.TITLE.lower() in main.winner().lower()


def test_program_output_is_deterministic():
    first = run_program()
    second = run_program()
    assert first == second
    assert first == main.winner() + "\n"
    assert first.count("\n") == 1


if __name__ == "__main__":
    test_tournament_size()
    test_winner_is_the_expected_line()
    test_winner_has_all_three_layers()
    test_one_line_within_limit()
    test_title_is_the_twist_fragment()
    test_program_output_is_deterministic()
    print("all checks passed")
    print(main.winner())
    print(f"characters: {len(main.winner())}/280")
