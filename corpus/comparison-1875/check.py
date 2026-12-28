"""Reproduce the 1875 field counts offline. Python 3.9+ with no dependencies."""
from collections import Counter
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
import sys

HEADER = ["field_no", "image", "field_type", "initial_comparison", "verdict"]
OUTCOMES = ("claude_only", "chatgpt_only", "both", "neither", "unresolved", "outside")
EXPECTED = {
    "agree":             (0, 0, 1, 0, 1, 118),
    "minor":             (6, 2, 0, 0, 3, 1),
    "conflict":          (36, 6, 0, 6, 2, 0),
    "claude_entry_only": (2, 0, 0, 0, 0, 0),
}
DIGEST = "c47a9a5f9aba17a088c125d120e8ea4e91bbed832d3166b8d42df8794d4b3f6a"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def check(text):
    reader = csv.reader(StringIO(text), strict=True)
    require(next(reader, []) == HEADER, "unexpected header")
    rows = list(reader)
    require(len(rows) == 184, "expected 184 fields")
    counts, table, pages = Counter(), Counter(), Counter()
    for i, row in enumerate(rows, 1):
        require(len(row) == len(HEADER) and row[0] == str(i), "bad field number or width")
        _, image, field, category, verdict = row
        require(field and category in EXPECTED and verdict in OUTCOMES, "unknown label")
        pages[image] += 1
        counts[verdict] += 1
        table[category, verdict] += 1
    require(pages == {"593": 51, "594": 50, "595": 39, "596": 44}, "image totals")
    for category, expected in EXPECTED.items():
        require(tuple(table[category, k] for k in OUTCOMES) == expected, category)
    require(sha256(text.encode("ascii")).hexdigest() == DIGEST, "file fingerprint")
    return counts, table


def show(text):
    counts, table = check(text)
    print(f"1875 · {sum(counts.values())} fields · {sum(counts.values()) - counts['outside']} reviewed")
    for outcome in OUTCOMES:
        print(f"{outcome:<18} {counts[outcome]:>3}")
    print("With two conflicting readings:")
    print(", ".join(f"{k} {table['conflict', k]}" for k in OUTCOMES if table['conflict', k]))
    print("Selected fields. The counts do not estimate model accuracy.")


if __name__ == "__main__":
    try:
        if len(sys.argv) > 2:
            raise ValueError("usage: python3 check.py [verdicts.csv]")
        path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name("verdicts.csv")
        show(path.read_text(encoding="ascii"))
    except (OSError, csv.Error, ValueError) as exc:
        sys.exit(f"Check failed: {exc}")
