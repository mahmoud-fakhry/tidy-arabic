"""Tests for the core cleaning helpers."""

import pytest

from tidy_arabic import (
    clean,
    eastern_to_western_digits,
    keep_arabic_letters,
    normalize_alef,
    normalize_alef_maqsura,
    normalize_letters,
    normalize_punctuation,
    normalize_taa_marbuta,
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


class TestNormalizeAlef:
    def test_folds_hamza_forms(self):
        assert normalize_alef("أحمد إبراهيم") == "احمد ابراهيم"

    def test_folds_madda(self):
        assert normalize_alef("آسف") == "اسف"

    def test_folds_wasla(self):
        assert normalize_alef("ٱلسلام") == "السلام"

    def test_leaves_bare_alef_alone(self):
        assert normalize_alef("السلام عليكم") == "السلام عليكم"


class TestNormalizeTaaMarbuta:
    def test_folds_taa_marbuta(self):
        assert normalize_taa_marbuta("مدرسة جميلة") == "مدرسه جميله"

    def test_leaves_taa_alone(self):
        assert normalize_taa_marbuta("بنت تلعب") == "بنت تلعب"


class TestNormalizeAlefMaqsura:
    def test_folds_alef_maqsura(self):
        assert normalize_alef_maqsura("على موسى") == "علي موسي"

    def test_leaves_yaa_alone(self):
        assert normalize_alef_maqsura("في البيت") == "في البيت"


class TestNormalizeLetters:
    def test_default_folds_alef_only(self):
        assert normalize_letters("أنا في المدرسة") == "انا في المدرسة"

    def test_folds_everything(self):
        text = "إلى المدرسة"
        assert (
            normalize_letters(text, taa_marbuta=True, alef_maqsura=True)
            == "الي المدرسه"
        )

    def test_selective_folding(self):
        assert normalize_letters("على", alef_maqsura=True) == "علي"
        assert normalize_letters("على") == "على"


class TestKeepArabicLetters:
    def test_removes_latin_and_digits(self):
        assert keep_arabic_letters("مرحبا hello 123") == "مرحبا  "

    def test_removes_punctuation(self):
        assert keep_arabic_letters("السلام عليكم! كيف حالك؟") == "السلام عليكم كيف حالك"

    def test_removes_tatweel(self):
        assert keep_arabic_letters("العــربية") == "العربية"

    def test_keeps_arabic_untouched(self):
        assert keep_arabic_letters("نص عربي خالص") == "نص عربي خالص"

    def test_empty_after_stripping(self):
        assert keep_arabic_letters("123abc!!!") == ""


class TestNormalizePunctuation:
    def test_arabic_to_western(self):
        assert normalize_punctuation("مرحبا، كيف حالك؟") == "مرحبا, كيف حالك?"

    def test_all_arabic_marks(self):
        assert normalize_punctuation("،؛؟٪") == ",;?%"

    def test_western_to_arabic(self):
        assert normalize_punctuation("a,b;c?", "arabic") == "a،b؛c؟"

    def test_round_trip(self):
        original = "نعم، بالتأكيد؛ لماذا لا؟"
        assert normalize_punctuation(
            normalize_punctuation(original, "western"), "arabic"
        ) == original

    def test_invalid_style(self):
        with pytest.raises(ValueError):
            normalize_punctuation("نص", "french")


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

    def test_alef_option(self):
        assert clean("أحمد إبراهيم", alef=True) == "احمد ابراهيم"

    def test_taa_marbuta_option(self):
        assert clean("مدرسة", taa_marbuta_to_haa=True) == "مدرسه"

    def test_alef_maqsura_option(self):
        assert clean("على", alef_maqsura_to_yaa=True) == "علي"

    def test_arabic_only_option(self):
        assert clean("مرحبا hello 123!", arabic_only=True) == "مرحبا"

    def test_punctuation_western_option(self):
        assert clean("مرحبا، كيف حالك؟", punctuation="western") == "مرحبا, كيف حالك?"

    def test_punctuation_arabic_option(self):
        assert clean("نعم, بالتأكيد?", punctuation="arabic") == "نعم، بالتأكيد؟"

    def test_invalid_punctuation_value(self):
        with pytest.raises(ValueError):
            clean("نص", punctuation="greek")

    def test_full_pipeline(self):
        text = "  أهلاً بك  في موقعنا! visit us ٣ times، please؟  "
        result = clean(
            text,
            diacritics=True,
            digits="western",
            alef=True,
            taa_marbuta_to_haa=True,
            alef_maqsura_to_yaa=True,
            arabic_only=True,
        )
        assert result == "اهلا بك في موقعنا"
