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


def test_normalize_alef_flag():
    assert run_cli(["--normalize-alef"], "أحمد إبراهيم") == "احمد ابراهيم\n"


def test_taa_marbuta_to_haa_flag():
    assert run_cli(["--taa-marbuta-to-haa"], "مدرسة جميلة") == "مدرسه جميله\n"


def test_alef_maqsura_to_yaa_flag():
    assert run_cli(["--alef-maqsura-to-yaa"], "على موسى") == "علي موسي\n"


def test_normalize_letters_flag_applies_all_foldings():
    assert run_cli(["--normalize-letters"], "إلى مدرسة") == "الي مدرسه\n"


def test_arabic_only_flag():
    assert run_cli(["--arabic-only"], "مرحبا hello 123!") == "مرحبا\n"


def test_punctuation_western_flag():
    assert run_cli(["--punctuation", "western"], "مرحبا، كيف حالك؟") == "مرحبا, كيف حالك?\n"


def test_punctuation_arabic_flag():
    assert run_cli(["--punctuation", "arabic"], "نعم, بالتأكيد?") == "نعم، بالتأكيد؟\n"


def test_combined_new_flags():
    args = ["--normalize-alef", "--punctuation", "western"]
    assert run_cli(args, "أهلاً بك، كيف حالك؟") == "اهلاً بك, كيف حالك?\n"


def test_arabic_only_then_spaces_normalized():
    assert run_cli(["--arabic-only"], "مرحبا hello 123!") == "مرحبا\n"


def test_file_input(tmp_path):
    sample = tmp_path / "sample.txt"
    sample.write_text("مـرحـبا  ١٢٣", encoding="utf-8")
    assert run_cli(["--digits", "western", str(sample)]) == "مرحبا 123\n"
