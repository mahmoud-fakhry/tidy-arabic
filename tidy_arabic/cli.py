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
        "--no-normalize-spaces",
        dest="normalize_spaces",
        action="store_false",
        help="do not collapse whitespace runs into single spaces",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    digits = None if args.digits == "keep" else args.digits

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
            )
        )

    sys.stdout.write("\n".join(part for part in cleaned_parts if part) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
