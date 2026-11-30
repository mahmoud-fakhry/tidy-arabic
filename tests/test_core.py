"""Tests for the core cleaning helpers."""

import pytest

from tidy_arabic import (
    clean,
    eastern_to_western_digits,
    normalize_whitespace,
    remove_tatweel,
    strip_diacritics,
    western_to_eastern_digits,
)


class TestRemoveTatweel:
    def test_removes_tatweel_between_letters(self):
        assert remove_tatweel("العــربية") == "العربية"

    def test_removes_tatweel_inside_word(self):
        assert remove_tatweel("مـرحـبا") == "مرحبا"

    def test_leaves_text_without_tatweel_alone(self):
        assert remove_tatweel("نص عادي") == "نص عادي"

    def test_removes_multiple_tatweels(self):
        assert remove_tatweel("ـــكلمةـــ") == "كلمة"


class TestStripDiacritics:
    def test_strips_harakat(self):
        assert strip_diacritics("بِسْمِ اللَّهِ") == "بسم الله"

    def test_strips_tanween(self):
        assert strip_diacritics("كتابٌ جميلٌ") == "كتاب جميل"

    def test_strips_dagger_alef(self):
        assert strip_diacritics("هَٰذَا") == "هذا"

    def test_leaves_plain_text_alone(self):
        assert strip_diacritics("مرحبا بالعالم") == "مرحبا بالعالم"


class TestDigitConversion:
    def test_arabic_indic_to_western(self):
        assert eastern_to_western_digits("رقم ٣٤٥") == "رقم 345"

    def test_all_arabic_indic_digits(self):
        assert eastern_to_western_digits("٠١٢٣٤٥٦٧٨٩") == "0123456789"

    def test_extended_arabic_indic_digits(self):
        assert eastern_to_western_digits("۰۱۲۳۴۵۶۷۸۹") == "0123456789"

    def test_western_to_arabic_indic(self):
        assert western_to_eastern_digits("123") == "١٢٣"

    def test_round_trip(self):
        original = "سنة ٢٠٢٦"
        assert western_to_eastern_digits(eastern_to_western_digits(original)) == original

    def test_mixed_text(self):
        assert eastern_to_western_digits("عنده ٥ كتب و 12 قلما") == "عنده 5 كتب و 12 قلما"


class TestNormalizeWhitespace:
    def test_collapses_spaces(self):
        assert normalize_whitespace("كلمة   أخرى") == "كلمة أخرى"

    def test_trims_ends(self):
        assert normalize_whitespace("   مرحبا   ") == "مرحبا"

    def test_collapses_newlines_and_tabs(self):
        assert normalize_whitespace("سطر أول\n\tسطر ثان") == "سطر أول سطر ثان"

    def test_empty_string(self):
        assert normalize_whitespace("") == ""


class TestClean:
    def test_defaults_strip_tatweel_and_normalize_spaces(self):
        assert clean("  العــربية   جميلة  ") == "العربية جميلة"

    def test_defaults_keep_diacritics_and_digits(self):
        assert clean("بِسْمِ ١٢٣") == "بِسْمِ ١٢٣"

    def test_keep_tatweel(self):
        assert clean("العــربية", strip_tatweel=False) == "العــربية"

    def test_strip_diacritics_option(self):
        assert clean("بِسْمِ اللَّهِ", diacritics=True) == "بسم الله"

    def test_digits_western_option(self):
        assert clean("العدد ٤٢", digits="western") == "العدد 42"

    def test_digits_eastern_option(self):
        assert clean("العدد 42", digits="eastern") == "العدد ٤٢"

    def test_no_normalize_spaces(self):
        assert clean("أ  ب", normalize_spaces=False) == "أ  ب"

    def test_everything_together(self):
        text = "  بِسْمِ اللَّهِ  العــدد: ٧٨٩  "
        assert clean(text, diacritics=True, digits="western") == "بسم الله العدد: 789"

    def test_invalid_digits_value(self):
        with pytest.raises(ValueError):
            clean("نص", digits="roman")
