"""Command-line interface for DevMind AI."""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .scanner import scan_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="devmind",
        description="Scan Python files for common maintenance and safety issues.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="command", required=True)

    scan = subparsers.add_parser("scan", help="scan a Python file or project directory")
    scan.add_argument("path", help="path to a .py file or project directory")
    scan.add_argument(
        "--max-line-length", type=int, default=100,
        help="maximum allowed line length (default: 100)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        findings = scan_path(args.path, args.max_line_length)
    except (OSError, ValueError) as exc:
        print(f"devmind: error: {exc}", file=sys.stderr)
        return 2

    if not findings:
        print("DevMind AI: no findings. Your scanned Python files passed these checks.")
        return 0

    print(f"DevMind AI: found {len(findings)} issue(s):\n")
    for finding in findings:
        print(f"  {finding}")
    print("\nTip: review each finding; some checks may require human judgment.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
