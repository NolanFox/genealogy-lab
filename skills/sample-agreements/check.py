"""Choose a simple random sample of matching fields without replacement."""
import argparse
from fractions import Fraction
from math import comb


def miss(total, flagged, sample):
    if not 0 <= flagged <= total or not 0 <= sample <= total:
        raise ValueError("Counts must be nonnegative and cannot exceed the population.")
    # Choose the flagged positions in the part left out, or choose the
    # sample from the unflagged part. Use the smaller of the two counts.
    a, b = sorted((flagged, sample))
    return Fraction(comb(total - b, a), comb(total, a))


def minimum(total, flagged, target):
    if not 1 <= flagged <= total or not 0 < target <= 1:
        raise ValueError("Use 1 or more flagged fields and a target in (0,1].")
    lo, hi = 0, total
    while lo < hi:
        middle = (lo + hi) // 2
        if 1 - miss(total, flagged, middle) >= target:
            hi = middle
        else:
            lo = middle + 1
    return lo


def test():
    if (round(float(miss(271, 7, 25)), 8) != 0.50382770
            or miss(12, 0, 12) != 1 or miss(12, 2, 11) != 0
            or miss(10, 2, 3) != Fraction(7, 15)
            or minimum(10, 1, Fraction(9, 10)) != 9):
        raise ValueError("Probability check failed.")
    for total in range(1, 24):
        for flagged in range(1, total + 1):
            for goal in (Fraction(1, 2), Fraction(19, 20), Fraction(1)):
                n = minimum(total, flagged, goal)
                if not 1 - miss(total, flagged, n-1) < goal <= 1 - miss(total, flagged, n):
                    raise ValueError("Sample is not minimal.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--total", type=int, default=271)
    parser.add_argument("--flagged", type=int, default=7)
    parser.add_argument("--sample", type=int, default=25)
    parser.add_argument("--percent", type=int, default=95)
    args = parser.parse_args()
    test()
    try:
        p = miss(args.total, args.flagged, args.sample)
        size = minimum(args.total, args.flagged, Fraction(args.percent, 100))
    except ValueError as exc:
        parser.error(str(exc))
    print(f"With {args.flagged} flagged among {args.total}, reviewing {args.sample} "
          f"misses all of them {float(p):.2%} of the time.")
    print(f"For at least {args.percent}% chance of finding one, review {size} or more.")
