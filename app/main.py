#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    __package__ = "app"

from app import __version__
from collections import Counter

from app.core.shannon import classify, count_bytes, shannon
from app.utils.doc_reader import format_help, read_app_doc

NAME = "entropy"
EXIT_ERROR = 1


def print_help() -> None:
    print(format_help(NAME))


def print_version() -> None:
    print(read_app_doc(NAME).get("version", __version__))


def _die(message: str) -> None:
    print(f"{NAME}: {message}", file=sys.stderr)
    sys.exit(EXIT_ERROR)


def _report(counts: Counter, label: str) -> None:
    bits = shannon(counts)
    size = sum(counts.values())
    print(f"{bits:.4f} bits/byte  {size} bytes  {classify(bits)}  {label}")


def main() -> int:
    args = sys.argv[1:]

    if args and args[0] in ("-h", "--help", "help"):
        print_help()
        return 0

    if args and args[0] in ("-v", "--version"):
        print_version()
        return 0

    if args and args[0] == "-s":
        if len(args) < 2:
            _die("-s requires a string")
        _report(Counter(" ".join(args[1:]).encode("utf-8")), "(string)")
        return 0

    sources = []
    for arg in args:
        if arg.startswith("-") and arg != "-":
            _die(f"unknown option: {arg}")
        sources.append(arg)

    if not sources:
        if sys.stdin.isatty():
            print_help()
            return 0
        sources = ["-"]

    status = 0
    for source in sources:
        try:
            if source == "-":
                _report(count_bytes(sys.stdin.buffer), "(stdin)")
            else:
                with open(source, "rb") as stream:
                    _report(count_bytes(stream), source)
        except OSError as error:
            print(f"{NAME}: {source}: {error.strerror}", file=sys.stderr)
            status = EXIT_ERROR
    return status


if __name__ == "__main__":
    sys.exit(main())
