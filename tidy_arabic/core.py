"""Core text-cleaning helpers for tidy-arabic.

Small, dependency-free functions for cleaning and normalizing Arabic text:
removing tatweel (kashida), stripping diacritics, converting between
Arabic-Indic and Western digits, normalizing letter variants (alef forms,
taa marbuta, alef maqsura), keeping Arabic letters only, converting
punctuation between Arabic and Western styles, and normalizing whitespace.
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

# Alef variants: alef with hamza above/below, alef with madda and wasla.
_ALEF_VARIANTS = "أإآٱ"
_NORMALIZE_ALEF_TABLE = str.maketrans({a: "ا" for a in _ALEF_VARIANTS})

# Arabic letters: hamza (U+0621) through yaa (U+064A), excluding tatweel
# (U+0640). Whitespace is preserved so words stay separated.
_NON_ARABIC_LETTER_RE = re.compile(r"[^\sء-غف-ي]")

# Arabic punctuation and its Western equivalents.
_ARABIC_TO_WESTERN_PUNCT = {"،": ",", "؛": ";", "؟": "?", "٪": "%"}
_ARABIC_TO_WESTERN_PUNCT_TABLE = str.maketrans(_ARABIC_TO_WESTERN_PUNCT)
_WESTERN_TO_ARABIC_PUNCT_TABLE = str.maketrans(
    {v: k for k, v in _ARABIC_TO_WESTERN_PUNCT.items()}
)

_WHITESPACE_RUN_RE = re.compile(r"\s+")

__all__ = [
    "TATWEEL",
    "remove_tatweel",
    "strip_diacritics",
    "eastern_to_western_digits",
    "western_to_eastern_digits",
    "normalize_alef",
    "normalize_taa_marbuta",
    "normalize_alef_maqsura",
    "normalize_letters",
    "keep_arabic_letters",
    "normalize_punctuation",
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


def normalize_alef(text: str) -> str:
    """Replace every alef variant (أ إ آ ٱ) with a bare alef (ا).

    Common before indexing or searching Arabic text, where hamza and madda
    spellings of the same word should match.
    """
    return text.translate(_NORMALIZE_ALEF_TABLE)


def normalize_taa_marbuta(text: str) -> str:
    """Replace taa marbuta (ة) with haa (ه)."""
    return text.replace("ة", "ه")


def normalize_alef_maqsura(text: str) -> str:
    """Replace alef maqsura (ى) with yaa (ي)."""
    return text.replace("ى", "ي")


def normalize_letters(
    text: str,
    *,
    alef: bool = True,
    taa_marbuta: bool = False,
    alef_maqsura: bool = False,
) -> str:
    """Normalize Arabic letter variants in one call.

    Parameters
    ----------
    alef:
        Fold أ إ آ ٱ to plain ا (default True).
    taa_marbuta:
        Fold ة to ه (default False).
    alef_maqsura:
        Fold ى to ي (default False).
    """
    if alef:
        text = normalize_alef(text)
    if taa_marbuta:
        text = normalize_taa_marbuta(text)
    if alef_maqsura:
        text = normalize_alef_maqsura(text)
    return text


def keep_arabic_letters(text: str) -> str:
    """Remove every character that is not an Arabic letter or whitespace.

    Digits, Latin letters, punctuation and symbols are dropped. Tatweel is
    removed as well. Useful for building word lists or feeding tokenizers
    that expect pure Arabic text.
    """
    return _NON_ARABIC_LETTER_RE.sub("", text)


def normalize_punctuation(text: str, style: str = "western") -> str:
    """Convert punctuation between Arabic and Western styles.

    style="western" converts Arabic punctuation to Western (Arabic comma,
    semicolon, question mark and percent sign become their ASCII twins).
    style="arabic" does the reverse. Characters with no counterpart are
    left alone.
    """
    if style == "western":
        return text.translate(_ARABIC_TO_WESTERN_PUNCT_TABLE)
    if style == "arabic":
        return text.translate(_WESTERN_TO_ARABIC_PUNCT_TABLE)
    raise ValueError("style must be 'western' or 'arabic'")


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
    alef: bool = False,
    taa_marbuta_to_haa: bool = False,
    alef_maqsura_to_yaa: bool = False,
    arabic_only: bool = False,
    punctuation: str | None = None,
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
    alef:
        Fold alef variants (أ إ آ ٱ) to bare ا (default False).
    taa_marbuta_to_haa:
        Fold ة to ه (default False).
    alef_maqsura_to_yaa:
        Fold ى to ي (default False).
    arabic_only:
        Remove every character that is not an Arabic letter or whitespace
        (default False).
    punctuation:
        "western" converts Arabic punctuation to Western, "arabic" converts
        Western punctuation to Arabic, None (default) leaves it alone.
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
    if alef or taa_marbuta_to_haa or alef_maqsura_to_yaa:
        text = normalize_letters(
            text,
            alef=alef,
            taa_marbuta=taa_marbuta_to_haa,
            alef_maqsura=alef_maqsura_to_yaa,
        )
    if arabic_only:
        text = keep_arabic_letters(text)
    if punctuation is not None:
        text = normalize_punctuation(text, punctuation)
    if normalize_spaces:
        text = normalize_whitespace(text)
    return text
