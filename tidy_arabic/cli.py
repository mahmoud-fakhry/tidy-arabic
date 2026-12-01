"""Command line interface for tidy-arabic.

Reads files (or standard input), cleans the Arabic text and writes the
result to standard output.

    $ echo "العــربية  ١٢٣" | tidy-arabic --digits western
    العربية 123
"""

from __future__ import annotations

import argparse
import sys

from .core import clean


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tidy-arabic",
        description="Clean and normalize Arabic text from files or standard input.",
    )
    parser.add_argument(
        "files",
        nargs="*",
        metavar="FILE",
        help="Files to clean (UTF-8). Reads standard input when omitted or when FILE is '-'.",
    )
    parser.add_argument(
        "--diacritics",
        action="store_true",
        help="strip Arabic diacritics (tashkeel)",
    )
    parser.add_argument(
        "--keep-tatweel",
        action="store_true",
        help="keep tatweel/kashida characters (removed by default)",
    )
    parser.add_argument(
        "--digits",
        choices=["western", "eastern", "keep"],
        default="keep",
        help="convert Arabic-Indic digits to Western or the other way around (default: keep)",
    )
    parser.add_argument(
        "--normalize-alef",
        action="store_true",
        help="fold alef variants (أ إ آ ٱ) to bare alef (ا)",
    )
    parser.add_argument(
        "--taa-marbuta-to-haa",
        action="store_true",
        help="fold taa marbuta (ة) to haa (ه)",
    )
    parser.add_argument(
        "--alef-maqsura-to-yaa",
        action="store_true",
        help="fold alef maqsura (ى) to yaa (ي)",
    )
    parser.add_argument(
        "--normalize-letters",
        action="store_true",
        help="apply all letter folding: alef variants, taa marbuta and alef maqsura",
    )
    parser.add_argument(
        "--arabic-only",
        action="store_true",
        help="remove every character that is not an Arabic letter or whitespace",
    )
    parser.add_argument(
        "--punctuation",
        choices=["western", "arabic", "keep"],
        default="keep",
        help="convert punctuation between Arabic and Western styles (default: keep)",
    )
    parser.add_argument(
        "--no-normalize-spaces",
        dest="normalize_spaces",
        action="store_false",
        help="do not collapse whitespace runs into single spaces",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    digits = None if args.digits == "keep" else args.digits
    punctuation = None if args.punctuation == "keep" else args.punctuation
    normalize_letters = args.normalize_letters

    sources = args.files or ["-"]
    cleaned_parts = []
    for name in sources:
        if name == "-":
            data = sys.stdin.read()
        else:
            with open(name, encoding="utf-8") as handle:
                data = handle.read()
        cleaned_parts.append(
            clean(
                data,
                strip_tatweel=not args.keep_tatweel,
                diacritics=args.diacritics,
                digits=digits,
                normalize_spaces=args.normalize_spaces,
                alef=args.normalize_alef or normalize_letters,
                taa_marbuta_to_haa=args.taa_marbuta_to_haa or normalize_letters,
                alef_maqsura_to_yaa=args.alef_maqsura_to_yaa or normalize_letters,
                arabic_only=args.arabic_only,
                punctuation=punctuation,
            )
        )

    sys.stdout.write("\n".join(part for part in cleaned_parts if part) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
