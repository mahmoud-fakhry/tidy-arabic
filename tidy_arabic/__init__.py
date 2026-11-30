"""tidy-arabic: small helpers for cleaning and normalizing Arabic text."""

from .core import (
    TATWEEL,
    clean,
    eastern_to_western_digits,
    normalize_whitespace,
    remove_tatweel,
    strip_diacritics,
    western_to_eastern_digits,
)

__version__ = "0.1.0"

__all__ = [
    "TATWEEL",
    "clean",
    "eastern_to_western_digits",
    "normalize_whitespace",
    "remove_tatweel",
    "strip_diacritics",
    "western_to_eastern_digits",
    "__version__",
]
