"""Core text-cleaning helpers for tidy-arabic.

Small, dependency-free functions for cleaning and normalizing Arabic text:
removing tatweel (kashida), stripping diacritics, converting between
Arabic-Indic and Western digits, and normalizing whitespace.
"""

from __future__ import annotations

import re

TATWEEL = "ـ"  # U+0640, the kashida/tatweel elongation character

# Arabic harakat (short vowel marks), tanween, shadda, sukun, Quranic
# annotation signs and the superscript (dagger) alef.
_DIACRITIC_CHARS = "".join(
    chr(c)
    for c in list(range(0x0610, 0x061B))  # Quranic annotation signs
    + list(range(0x064B, 0x0660))  # tanween, harakat, shadda, sukun and relatives
    + [0x0670]  # dagger alef
)
_DIACRITICS_RE = re.compile("[" + re.escape(_DIACRITIC_CHARS) + "]")

# Arabic-Indic digits used in Egypt and the Levant (U+0660..U+0669), plus the
# extended Arabic-Indic digits common in Persian and Urdu text (U+06F0..U+06F9).
_EASTERN_TO_WESTERN = {chr(0x0660 + i): str(i) for i in range(10)}
_EASTERN_TO_WESTERN.update({chr(0x06F0 + i): str(i) for i in range(10)})
_EASTERN_TO_WESTERN_TABLE = str.maketrans(_EASTERN_TO_WESTERN)
_WESTERN_TO_EASTERN_TABLE = str.maketrans({str(i): chr(0x0660 + i) for i in range(10)})

_WHITESPACE_RUN_RE = re.compile(r"\s+")

__all__ = [
    "TATWEEL",
    "remove_tatweel",
    "strip_diacritics",
    "eastern_to_western_digits",
    "western_to_eastern_digits",
    "normalize_whitespace",
    "clean",
]


def remove_tatweel(text: str) -> str:
    """Remove every tatweel (kashida) character, including inside words.

    >>> remove_tatweel("العــربية")
    'العربية'
    """
    return text.replace(TATWEEL, "")


def strip_diacritics(text: str) -> str:
    """Remove Arabic diacritical marks (harakat, tanween, shadda, sukun).

    Letters themselves are untouched, so the stripped text stays readable.
    """
    return _DIACRITICS_RE.sub("", text)


def eastern_to_western_digits(text: str) -> str:
    """Convert Arabic-Indic digits (٠١٢٣٤٥٦٧٨٩) to Western digits (0-9).

    Extended Arabic-Indic digits (۰۱۲۳۴۵۶۷۸۹, used in Persian/Urdu text)
    are converted as well. Non-digit characters are left alone.
    """
    return text.translate(_EASTERN_TO_WESTERN_TABLE)


def western_to_eastern_digits(text: str) -> str:
    """Convert Western digits (0-9) to Arabic-Indic digits (٠١٢٣٤٥٦٧٨٩).

    The U+0660 block is used, which is the standard in Egypt and the Levant.
    Non-digit characters are left alone.
    """
    return text.translate(_WESTERN_TO_EASTERN_TABLE)


def normalize_whitespace(text: str) -> str:
    """Collapse every run of whitespace to a single space and trim the ends.

    Newlines and tabs count as whitespace, so multi-line input becomes one
    line. Use the individual helpers instead if you need to keep line breaks.
    """
    return _WHITESPACE_RUN_RE.sub(" ", text).strip()


def clean(
    text: str,
    *,
    strip_tatweel: bool = True,
    diacritics: bool = False,
    digits: str | None = None,
    normalize_spaces: bool = True,
) -> str:
    """Clean Arabic text in one call.

    Parameters
    ----------
    text:
        The text to clean.
    strip_tatweel:
        Remove tatweel/kashida characters (default True).
    diacritics:
        Also strip Arabic diacritics/tashkeel (default False).
    digits:
        "western" converts ٠-٩ to 0-9, "eastern" converts 0-9 to ٠-٩,
        None (default) leaves digits as they are.
    normalize_spaces:
        Collapse whitespace runs to a single space (default True).
    """
    if strip_tatweel:
        text = remove_tatweel(text)
    if diacritics:
        text = strip_diacritics(text)
    if digits == "western":
        text = eastern_to_western_digits(text)
    elif digits == "eastern":
        text = western_to_eastern_digits(text)
    elif digits is not None:
        raise ValueError("digits must be 'western', 'eastern' or None")
    if normalize_spaces:
        text = normalize_whitespace(text)
    return text
