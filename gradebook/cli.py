"""Command line interface: python -m gradebook --name Ayesha 85 92 78"""
from __future__ import annotations

import argparse
from typing import List, Optional

from . import __version__
from .core import calculate_average, get_grade, is_passing


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gradebook",
        description="Calculate the average, letter grade and pass/fail status from marks.",
    )
    parser.add_argument("scores", nargs="+", type=float, help="one or more marks between 0 and 100")
    parser.add_argument("--name", default="Student", help="student name (default: Student)")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        average = calculate_average(args.scores)
    except ValueError as exc:
        print(f"Error: {exc}")
        return 1

    status = "PASS" if is_passing(average) else "FAIL"
    print(f"Report for {args.name}")
    print(f"  Subjects : {len(args.scores)}")
    print(f"  Average  : {average}")
    print(f"  Grade    : {get_grade(average)}")
    print(f"  Result   : {status}")
    return 0
