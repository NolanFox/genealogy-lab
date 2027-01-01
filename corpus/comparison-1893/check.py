"""Recount the 1893 Buki readings and test the Ladyzhinka position keys offline."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
RELIEF = HERE.parent / "relief-1893"


def read(path):
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    require(rows and all(None not in r and None not in r.values() for r in rows),
            f"Empty or malformed table: {path}")
    return rows


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pair(row, field):
    cells = [row[field + suffix] for suffix in ("_m", "_f")]
    require(all(x.isdecimal() for x in cells), f"Invalid count at {row}")
    return tuple(map(int, cells))


def total(readings):
    return tuple(map(sum, zip(*readings.values())))


def one_row_options(readings, target):
    """All single-row replacements that balance the columns with counts >= 0."""
    dm, df = (goal - seen for goal, seen in zip(target, total(readings)))
    if (dm, df) == (0, 0):
        return {}
    return {n: (m + dm, f + df) for n, (m, f) in readings.items()
            if m + dm >= 0 and f + df >= 0}


def recount(counts, controls, buki):
    """Match by location, never by a person's name or by physical file order."""
    expected = set(range(1, 261))
    for table in (counts, buki):
        require(len(table) == 260 and {int(r["row"]) for r in table} == expected,
                "Each Buki row 1 through 260 must appear exactly once")
    by_row = {int(r["row"]): r for r in counts}
    for r in buki:
        n = int(r["row"])
        require(r["file"] == "DAKO 1/129/619" and r["id"] == f"619-{n:03d}"
                and all(r[k] == by_row[n][k] for k in ("id", "pdf", "side", "row")),
                f"Buki locator mismatch at {n}")

    first = {n: pair(r, "first") for n, r in by_row.items()}
    review = {n: pair(r, "review") for n, r in by_row.items()}
    changes = {n: (first[n], review[n]) for n in expected if first[n] != review[n]}
    pages = {}
    covered = set()
    for c in controls:
        key = c["pdf"] + c["side"]
        nums = range(int(c["start"]), int(c["end"]) + 1)
        if c["status"] == "grand":
            require(key == "13L" and set(nums) == expected, "Grand total locator")
            key = "All"
        else:
            require(nums and not covered.intersection(nums) and
                    all(by_row[n]["pdf"] + by_row[n]["side"] == key for n in nums),
                    f"Bad row range at {key}")
            covered.update(nums)
        require(key not in pages, f"Repeated control at {key}")
        if c["status"] == "clipped":
            require(key == "10L" and c["clerk_m"] == c["clerk_f"] == "",
                    "Leave the clipped subtotal blank")
            clerk = None
        else:
            require(c["status"] in ("legible", "grand"), f"Unknown status at {key}")
            clerk = pair(c, "clerk")
        a, b = (total({n: data[n] for n in nums}) for data in (first, review))
        require(clerk is None or b == clerk, f"Review {b} differs from {clerk} at {key}")
        pages[key] = (a, b, clerk)

    require(covered == expected and len(pages) == 13 and "All" in pages
            and pages["10L"][2] is None, "Expected 12 sides and the grand total")
    require(changes == {1: ((1, 2), (6, 2)), 201: ((1, 7), (6, 2))}
            and first[108] == (3, 9), "Unexpected differences between passes")
    require(pages["All"] == ((683, 724), (693, 719), (693, 719)), "Grand totals")
    require(pages["12L"] == ((71, 87), (76, 82), (76, 82)), "Page 12 left")
    side = {n: first[n] for n in range(193, 220)}
    options = one_row_options(side, pages["12L"][2])
    require(set(options) == {194, 195, 196, 201, 212, 217}, "Single-row options")
    return pages, changes, options


def ladyzhinka(rows):
    keys = [("row",), ("list", "row"), ("pdf", "side", "list", "row")]
    counts = [len({tuple(r[k] for k in key) for r in rows}) for key in keys]
    require(len(rows) == 189 and counts == [111, 188, 189], "Ladyzhinka key counts")
    repeated = {(r["id"], r["pdf"], r["side"]) for r in rows
                if (r["list"], r["row"]) == ("B", "71")}
    require(repeated == {("656-148", "22", "L"), ("656-149", "22", "R")},
            "Ladyzhinka B71 must have two distinct positions on PDF 22")
    return counts


def main():
    pages, changes, options = recount(read(HERE / "counts.tsv"), read(HERE / "subtotals.tsv"),
                                      read(RELIEF / "buki.tsv"))
    print("Buki      First     Review      Clerk   (M/F)")
    for key, pairs in pages.items():
        cells = ["clipped" if p is None else f"{p[0]}/{p[1]}" for p in pairs]
        print(f"{key:4}" + "".join(f"{x:>11}" for x in cells))
    legible = [p for k, p in pages.items() if k != "All" and p[2] is not None]
    for label, compare in (("Combined", sum), ("Both columns", tuple)):
        matches = [sum(compare(p[i]) == compare(p[2]) for p in legible) for i in (0, 1)]
        print(f"{label}, first -> review: {matches[0]}/{len(legible)} -> {matches[1]}/{len(legible)}")
    print("Changed count pairs:", changes)
    print("12L combined:", sum(pages["12L"][0]), "->", sum(pages["12L"][1]))
    print("12L single-row options (arithmetic only):", dict(sorted(options.items())))
    print("Ladyzhinka keys (row, list+row, full position):", ladyzhinka(read(RELIEF / "ladyzhinka.tsv")))


if __name__ == "__main__":
    main()
