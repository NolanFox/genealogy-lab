"""Compare one-factor handwriting changes on matched targets. No dependencies."""
import csv
from itertools import product
from pathlib import Path
import sys

FACTORS = ("crop", "prompt", "examples")
HEADER = ("case", "key", *FACTORS, "answer")
ALL = set(product("01", repeat=3))


def compare(rows):
    readings, keys = {}, {}
    for r in rows:
        if set(r) != set(HEADER) or not all(x and x.strip() for x in r.values()):
            raise ValueError("Missing field. Use ? only for an unknown key or answer.")
        case, key = r["case"].strip(), r["key"].strip()
        setting = tuple(r[f] for f in FACTORS)
        if setting not in ALL or keys.setdefault(case, key) != key:
            raise ValueError("Invalid setting or inconsistent answer key for " + case)
        by_setting = readings.setdefault(case, {})
        if setting in by_setting:
            raise ValueError("Duplicate condition for " + case)
        by_setting[setting] = r["answer"].strip()
    design = set().union(*(set(a) for a in readings.values()))
    if design != ALL and len(design) != 2:
        raise ValueError("Use two matched conditions or all eight.")
    if any(set(r) != design for r in readings.values()):
        raise ValueError("Missing condition. Do not silently drop a target.")
    result = []
    for i, factor in enumerate(FACTORS):
        for lo in sorted(design):
            hi = lo[:i] + ("1",) + lo[i + 1:]
            if lo == hi or hi not in design:
                continue
            scores = dict(checked=0, gained=0, lost=0, abstain_before=0, abstain_after=0,
                          unkeyed=0, unkeyed_changes=0)
            for case, answers in readings.items():
                a, b, key = answers[lo], answers[hi], keys[case]
                if key == "?":
                    scores["unkeyed"] += 1
                    scores["unkeyed_changes"] += a != b
                    continue
                scores["checked"] += 1
                scores["gained"] += a != key and b == key
                scores["lost"] += a == key and b != key
                scores["abstain_before"] += a == "?"
                scores["abstain_after"] += b == "?"
            result.append((factor, "".join(lo), "".join(hi), scores))
    if not result:
        raise ValueError("The two conditions change more than one factor.")
    return result


def demo():
    for case, key, before, after in (("a","S","S","B"), ("b","B","?","B"),
                                     ("c","S","S","S"), ("d","B","B","B"),
                                     ("e","?","B","S")):
        for crop, prompt, examples in sorted(ALL):
            yield dict(zip(HEADER, (case, key, crop, prompt, examples,
                                    before if examples == "0" else after)))


def self_test():
    rows = list(demo())
    full = compare(rows)
    assert len(full) == 12
    for name, _, _, s in full:
        assert s["checked"] == 4 and s["unkeyed"] == 1
        assert s["gained"] == s["lost"] == s["unkeyed_changes"] == int(name == "examples")
    two = [r for r in rows if r["crop"] == r["prompt"] == "0"]
    assert len(compare(reversed(two))) == 1
    for broken in ([], rows[:-1], two + two[:1], [dict(two[0], answer="")] + two[1:],
                   [dict(two[0], key="?")] + two[1:],
                   [r for r in rows if r["crop"] == r["prompt"] == r["examples"]]):
        try:
            compare(broken)
        except ValueError:
            continue
        raise AssertionError("Accepted a broken test")
    print("Paired and eight-condition checks passed, including six invalid inputs.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Use --template, --demo, --test or a tab-separated file.")
    arg = sys.argv[1]
    if arg == "--template":
        print("\t".join(HEADER))
    elif arg == "--test":
        if not __debug__:
            sys.exit("Enable assertions to test.")
        self_test()
    else:
        if arg == "--demo":
            print("Invented figures. No historical readings or measured model performance.")
            results = compare(demo())
        else:
            with Path(arg).open(encoding="utf-8-sig", newline="") as f:
                table = csv.DictReader(f, delimiter="\t", strict=True)
                if tuple(table.fieldnames or ()) != HEADER:
                    sys.exit("Use the columns from --template.")
                results = compare(table)
        for factor, before, after, scores in results:
            print(factor, before, "->", after, " ".join(f"{k}={v}" for k,v in scores.items()))
