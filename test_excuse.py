"""Checks for the umbrella excuse entry. Stdlib only, no network."""

import subprocess
import sys

import excuse


def run_program():
    result = subprocess.run(
        [sys.executable, "excuse.py"],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def test_tournament_size():
    assert 24 <= len(excuse.CANDIDATES) <= 32
    assert len(set(excuse.CANDIDATES)) == len(excuse.CANDIDATES)


def test_winner_is_the_expected_line():
    assert excuse.winner() == excuse.EXPECTED_WINNER


def test_winner_has_all_three_layers():
    line = excuse.winner()
    assert excuse.layer_score(line, excuse.SPECIFIC_MARKERS) > 0
    assert excuse.layer_score(line, excuse.ESCALATION_MARKERS) > 0
    assert excuse.layer_score(line, excuse.TWIST_MARKERS) > 0


def test_one_line_within_limit():
    line = excuse.winner()
    assert "\n" not in line
    assert len(line) <= 280
    assert line.endswith(".")


def test_title_is_the_twist_fragment():
    assert excuse.TITLE.lower() in excuse.winner().lower()


def test_program_output_is_deterministic():
    first = run_program()
    second = run_program()
    assert first == second
    assert first == excuse.winner() + "\n"
    assert first.count("\n") == 1


if __name__ == "__main__":
    test_tournament_size()
    test_winner_is_the_expected_line()
    test_winner_has_all_three_layers()
    test_one_line_within_limit()
    test_title_is_the_twist_fragment()
    test_program_output_is_deterministic()
    print("all checks passed")
    print(excuse.winner())
    print(f"characters: {len(excuse.winner())}/280")
