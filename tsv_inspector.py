#!/usr/bin/env python3
"""Inspect a TSV file and check that its rows have a consistent width."""

import argparse
import csv
import sys
from pathlib import Path


def inspect_tsv(path: Path) -> tuple[int, int, int]:
    """Return (data_rows, columns, malformed_rows)."""
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, delimiter="\t")
        try:
            header = next(reader)
        except StopIteration:
            return 0, 0, 0

        malformed_rows = 0
        data_rows = 0
        for row in reader:
            data_rows += 1
            if len(row) != len(header):
                malformed_rows += 1

    return data_rows, len(header), malformed_rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect a tab-separated values file.")
    parser.add_argument("file", type=Path, help="Path to the TSV file")
    args = parser.parse_args()

    if not args.file.is_file():
        parser.error(f"file not found: {args.file}")

    try:
        rows, columns, malformed = inspect_tsv(args.file)
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(f"Data rows: {rows}")
    print(f"Columns: {columns}")
    print(f"Rows with inconsistent column counts: {malformed}")
    return 1 if malformed else 0


if __name__ == "__main__":
    raise SystemExit(main())
