"""Tests for the tidy-arabic command line interface."""

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def run_cli(args=(), stdin_text=""):
    result = subprocess.run(
        [sys.executable, "-m", "tidy_arabic", *args],
        input=stdin_text,
        capture_output=True,
        text=True,
        cwd=PROJECT_ROOT,
    )
    assert result.returncode == 0, result.stderr
    return result.stdout


def test_stdin_default_strips_tatweel_and_normalizes_spaces():
    assert run_cli(stdin_text="العــربية   جميلة") == "العربية جميلة\n"


def test_digits_western_flag():
    assert run_cli(["--digits", "western"], "العدد ٤٢") == "العدد 42\n"


def test_digits_eastern_flag():
    assert run_cli(["--digits", "eastern"], "العدد 42") == "العدد ٤٢\n"


def test_diacritics_flag():
    assert run_cli(["--diacritics"], "بِسْمِ اللَّهِ") == "بسم الله\n"


def test_keep_tatweel_flag():
    assert run_cli(["--keep-tatweel"], "العــربية") == "العــربية\n"


def test_file_input(tmp_path):
    sample = tmp_path / "sample.txt"
    sample.write_text("مـرحـبا  ١٢٣", encoding="utf-8")
    assert run_cli(["--digits", "western", str(sample)]) == "مرحبا 123\n"
