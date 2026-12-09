import json
import re
from collections.abc import Iterable
from pathlib import Path

_WHITESPACE = re.compile(r"\s+")


def normalize(text: str) -> str:
    """Lowercase, trim the ends, and collapse any run of whitespace into one space."""
    return _WHITESPACE.sub(" ", text.lower()).strip()


def read_jsonl(path: str | Path) -> list[dict]:
    """Read one JSON object per line. Blank lines are skipped."""
    with open(path, "r", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(rows: Iterable[dict], path: str | Path) -> None:
    """Write one JSON object per line, keeping non-ASCII text (Devanagari, emoji) readable."""
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)