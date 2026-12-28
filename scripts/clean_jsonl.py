"""Clean the "text" field of every row in a JSONL file.

Usage: python scripts/clean_jsonl.py INPUT OUTPUT
"""

import sys

from retrievallab.ingest.clean_text import normalize, read_jsonl, write_jsonl


def main(argv: list[str]) -> int:
    """Return 0 on success, 1 on a bad row, 2 on wrong arguments."""
    if len(argv) != 2:
        print("Usage: python scripts/clean_jsonl.py INPUT OUTPUT", file=sys.stderr)
        return 2

    input_path, output_path = argv
    rows = read_jsonl(input_path)
    for number, row in enumerate(rows, start=1):
        if not isinstance(row.get("text"), str):
            print(f'Row {number} has no "text" string', file=sys.stderr)
            return 1
        row["text"] = normalize(row["text"])

    write_jsonl(rows, output_path)
    print(f"Cleaned {len(rows)} rows -> {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))