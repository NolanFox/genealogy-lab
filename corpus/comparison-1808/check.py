#!/usr/bin/env python3
"""Recount the companion table. Python 3.9+, standard library, offline."""
from collections import Counter
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
import sys

COLUMNS = ("row", "first", "reviewed", "later_initial", "saved_table",
           "later_revised", "amendment", "value_changed")
STATES = ("exact", "uncertain", "different")
EXPECTED = ((271, 26, 85), (358, 17, 7), (341, 32, 9), (343, 31, 8), (344, 31, 7))
DIGEST = "e664f30bf7459fbc4cb061584b11b85bda9266e5e94881fa2612212f0737d428"


def require(condition, why):
    if not condition:
        raise ValueError(why)


def tally(values):
    counts = Counter(values)
    return tuple(counts[k] for k in STATES)


def check(text):
    reader = csv.reader(StringIO(text), strict=True)
    require(tuple(next(reader, ())) == COLUMNS, "column names or order changed")
    rows = list(reader)
    require(len(rows) == 382, "expected 382 positions")
    for n, row in enumerate(rows, 1):
        require(len(row) == len(COLUMNS) and row[0] == str(n), "bad row number or width")
        _, first, reviewed, early, saved, revised, amendment, changed = row
        require(all(s in STATES for s in row[1:6]), "invalid status")
        require(amendment in ("none", "included", "omitted"), "invalid amendment")
        require(changed in ("yes", "no"), "invalid change flag")
        require(first != "exact" or reviewed == first, "a carried result was altered")
        require(saved == (revised if amendment == "included" else early),
                "wrong amendment version in the saved table")
        require(amendment != "none" or changed == "no", "unmarked amendment")
        require(changed == "yes" or early == revised, "unmarked status change")
    stages = [tally(r[i] for r in rows) for i in range(1, 6)]
    require(tuple(stages) == EXPECTED, "stage totals differ")
    revisions = Counter(r[6] for r in rows)
    changes = Counter((r[3], r[5]) for r in rows if r[7] == "yes")
    require(revisions == {"none": 367, "included": 8, "omitted": 7}, "revision count")
    require(changes == {("uncertain", "exact"): 2, ("different", "exact"): 1,
                        ("different", "uncertain"): 1, ("uncertain", "uncertain"): 1},
            "changed-field totals differ")
    carried = tally(r[5] for r in rows if r[1] == "exact")
    queued = tally(r[5] for r in rows if r[1] != "exact")
    require(carried == (264, 6, 1) and queued == (80, 25, 6), "queue breakdown differs")
    require(sha256(text.encode("ascii")).hexdigest() == DIGEST, "table fingerprint differs")
    return stages, revisions, changes, carried, queued


def show(text):
    stages, revisions, changes, carried, queued = check(text)
    print(f"{'Stage':<19} {'exact':>6} {'uncertain':>10} {'different':>10}")
    for label, counts in zip(COLUMNS[1:6], stages):
        print(f"{label:<19} {counts[0]:>6} {counts[1]:>10} {counts[2]:>10}")
    print(f"Amendments included {revisions['included']}, omitted {revisions['omitted']}.")
    print(f"{sum(changes.values())} changed values, "
          f"{sum(n for (a, b), n in changes.items() if a != b)} changed statuses.")
    print(f"Later exact matches gained {stages[4][0] - stages[2][0]} of {sum(carried)+sum(queued)}.")
    print(f"Among {sum(carried)} initial agreements, {carried[1]} later uncertain "
          f"and {carried[2]} different.")
    missed, caught = sum(carried[1:]), sum(queued[1:])
    print(f"Reviewing {sum(queued)} initial nonmatches flags {caught} of "
          f"{missed + caught} later questions and misses {missed}.")
    print("These are differences from a saved index. Historical accuracy is unknown.")


if __name__ == "__main__":
    try:
        if len(sys.argv) > 2:
            raise ValueError("usage: python3 check.py [positions.csv]")
        path = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).with_name("positions.csv")
        show(path.read_text(encoding="ascii"))
    except (OSError, csv.Error, ValueError) as exc:
        sys.exit(f"Check failed: {exc}")
