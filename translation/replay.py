"""Run from any directory with Python 3.9+. No accounts or downloads."""
import argparse
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def table(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t" if path.endswith(".tsv") else ","))


def check(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def review(ages, fields):
    allowed = {"different", "exact", "uncertain"}
    check(len(ages) == 382 and len({r["row"] for r in ages}) == 382, "Check alignment or repeated positions")
    check(all(r[k] in allowed for r in ages for k in ("first", "later_revised")), "Unknown status")
    groups = Counter((r["first"] == "exact", r["later_revised"] != "exact") for r in ages)
    check(groups == {(True, False): 264, (True, True): 7, (False, True): 31, (False, False): 80}, "Revisit the comparison")
    check(len(fields) == 184 and len({r["field_no"] for r in fields}) == 184, "Check field IDs")
    decisions = Counter(r["verdict"] for r in fields)
    check(decisions == dict(outside=119, neither=6, both=1, unresolved=6, chatgpt_only=8, claude_only=44), "Check selected fields")
    return groups, decisions


def conclusions(available, linked):
    # Sources remain untouched. Changes affect only the inferences below.
    claims = []
    if "C33" in available:
        claims.append("Home sheet: Kovel district")
    if "C34" in available:
        claims.append("Visitor sheet: town of Kovel")
    if "C35" in available:
        claims.append("Visitor status: married preferred from a same-hand comparison")
    if linked and {"C33", "C34", "C36"} <= available:
        claims.append("Working inference: search Kovel town for the woman on the home sheet")
    if {"C05", "C07"} <= available:
        claims.append("Separate lead: search Gorel and Friedman using ship and dates")
    return claims


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--withdraw", action="append", default=[], metavar="ID", help="Ignore one source field, repeatable")
    parser.add_argument("--unlink-visitor", action="store_true", help="Test whether two records concern different people")
    parser.add_argument("--case", help="Display a record group, for example fannie")
    args = parser.parse_args()
    a, f = review(table("corpus/comparison-1808/positions.csv"), table("corpus/comparison-1875/verdicts.csv"))
    print(f"1808: {a[False,True]} later questions among 111 initial differences, {a[True,True]} among 271 agreements.")
    print(f"1875: {sum(f.values())-f['outside']} selected for review, {f['outside']} outside review. No accuracy estimate.")
    rows = table("translation/records.tsv")
    ids = {r["id"] for r in rows}
    check(len(ids) == len(rows) and all(ids), "Missing or duplicate observation ID")
    check(set(args.withdraw) <= ids, "Unknown field to withdraw")
    keep = ids - set(args.withdraw)
    if args.case:
        check(args.case in {r["case"] for r in rows}, "Unknown case")
        for row in rows:
            if row["case"] == args.case and row["id"] in keep:
                print(row["id"], row["year"], row["locator"], row["observation"], row["limitation"], sep=" | ")
    print(*conclusions(keep, not args.unlink_visitor), sep="\n")


if __name__ == "__main__":
    run()
