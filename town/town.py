"""Compare readings, search saved titles and inspect one possible link offline."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path
from random import Random
from unicodedata import normalize


def table(path, header):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream, delimiter="\t", strict=True)
        if rows.fieldnames != header.split():
            raise ValueError(f"{path.name} needs these columns in order: {header}")
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"{path.name} line {rows.line_num}: wrong column count")
            yield [value.strip() for value in row.values()]


def key(text):
    return normalize("NFC", text.casefold())


def uncertain(text):
    return not text or any(mark in text for mark in "?[]")


def show(reading):
    return " / ".join(v or "?" for v in reading) if reading else "missing"


def compare_pair(pair, values):
    left, right = pair
    print(f"\nCandidate only: {left} | {right}")
    for field in sorted(values[left].keys() | values[right].keys()):
        a = values[left].get(field, "—")
        b = values[right].get(field, "—")
        print(f"{field}: {a or 'review'} | {b or 'review'}")
    print("Withdraw the link. Which claims rest on just one row?")
    for pos, other in ((left, right), (right, left)):
        for field, claim in sorted(values[pos].items()):
            if claim is not None and values[other].get(field) is None:
                note = f" ({other} still needs review)" if field in values[other] else ""
                print(f"Only {pos} gives {field} = {claim}{note}")


def compare(directory, pair=None, seed=1):
    cells, fields, names = {}, defaultdict(dict), defaultdict(list)
    header = "book page row column field reader literal english"
    for book, page, row, col, field, reader, literal, english in table(directory / "readings.tsv", header):
        if any(not s or ":" in s for s in (book, page, row, col)) or not field or reader not in ("A", "B"):
            raise ValueError("Check the coordinates, field and reader A or B")
        pos = f"{book}:{page}:{row}"
        label, readings = cells.setdefault((pos, col), (field, {}))
        if field != label or fields[pos].setdefault(field, col) != col:
            raise ValueError(f"{pos}:{col} has inconsistent column labels")
        if reader in readings:
            raise ValueError(f"{pos}:{col} repeats reader {reader}")
        readings[reader] = (literal, english)
        if field in ("name", "surname") and not uncertain(literal):
            names[literal].append(f"{pos}:{col} {reader}")
    if not cells:
        raise ValueError("No readings")
    if pair and (pair[0] == pair[1] or any(p not in fields for p in pair)):
        raise ValueError("Choose two distinct book:page:row entries in this file")

    agreed, checks, values = [], [], defaultdict(dict)
    for (pos, col), (field, readings) in sorted(cells.items()):
        a, b = readings.get("A"), readings.get("B")
        label = f"{pos}:{col} {field}"
        if a and a == b and not any(map(uncertain, a)):
            agreed.append(f"{label}  {show(a)}")
            values[pos][field] = a[1]
        else:
            values[pos][field] = None
            checks.append(f"{label}  A: {show(a)}  B: {show(b)}")
    print(f"{len(fields)} rows, {len(cells)} cells, {len(agreed)} agreements, {len(checks)} to review")
    for check in checks:
        print("Review", check)
    if agreed:
        print("Spot-check", Random(seed).choice(agreed))

    titles = {}
    path = directory / "titles.tsv"
    if path.exists():
        for item, title in table(path, "item title"):
            if not item or not title or titles.setdefault(item, title) != title:
                raise ValueError("Each item needs one ID and one consistent title")
    print("\nSearch spellings, with book:page:row:column and reader")
    found = set()
    for name, origins in sorted(names.items()):
        hits = [item for item, title in titles.items() if key(name) in key(title)]
        found.update(hits)
        result = ", ".join(sorted(hits)) or "no local hit"
        suffix = f" -> {result}" if titles else ""
        print(f"{name} ({', '.join(sorted(origins))}){suffix}")
    if titles:
        print(f"{len(found)} distinct leads in {len(titles)} local titles")
        for item in sorted(found):
            print(item, titles[item])
    else:
        print("No titles supplied. Try these spellings in the archive's catalogue.")

    if pair:
        compare_pair(pair, values)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path(__file__).resolve().parent,
                        help="folder with readings.tsv and optional titles.tsv")
    parser.add_argument("--pair", nargs=2, metavar=("LEFT", "RIGHT"),
                        help="compare two book:page:row IDs without merging")
    parser.add_argument("--seed", type=int, default=1, help="change the agreement sample")
    args = parser.parse_args()
    try:
        compare(args.data, args.pair, args.seed)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
