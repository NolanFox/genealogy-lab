"""Enumerate a fictional ledger. Never modify a source transcription."""
from itertools import product

ROWS = ((30, 3, 4, 64), (50, 50, 5, 110), (20, 20, 4, 42))
FOOTER = (100, 100, 11, 211)


def balanced(rows):
    return (all(sum(r[:3]) == r[3] and min(r) >= 0 for r in rows)
            and tuple(map(sum, zip(*rows))) == FOOTER)


def repair(row, column):
    values = list(row)
    delta = row[3] - sum(row[:3])
    values[column] += delta if column != 3 else -delta
    return tuple(values)


def main():
    fits = []
    for choice in product((1, 2, 3), repeat=len(ROWS)):
        candidate = tuple(repair(r, c) for r, c in zip(ROWS, choice))
        if balanced(candidate):
            fits.append(candidate)
    expected = ((30, 30, 4, 64), (50, 50, 5, 105), (20, 20, 2, 42))
    other = ((30, 29, 5, 64), (50, 51, 4, 105), (20, 20, 2, 42))
    if fits != [expected] or balanced(ROWS) or not balanced(other):
        raise ValueError("Check the rows and the written footer.")
    print("One of 27 balances under the single-change rule.", fits[0])
    print("With extra changes this also balances.", other)


if __name__ == "__main__":
    main()
