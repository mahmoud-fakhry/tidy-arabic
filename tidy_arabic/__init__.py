"""tidy-arabic: small helpers for cleaning and normalizing Arabic text."""

from .core import (
    TATWEEL,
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

__version__ = "0.2.0"

__all__ = [
    "TATWEEL",
    "clean",
    "eastern_to_western_digits",
    "keep_arabic_letters",
    "normalize_alef",
    "normalize_alef_maqsura",
    "normalize_letters",
    "normalize_punctuation",
    "normalize_taa_marbuta",
    "normalize_whitespace",
    "remove_tatweel",
    "strip_diacritics",
    "western_to_eastern_digits",
    "__version__",
]
