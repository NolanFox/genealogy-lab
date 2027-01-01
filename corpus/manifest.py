"""Regenerate the machine-readable guide from the actual public tables."""
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TABLES = [
    ("relief-1893/buki.tsv", "position", 260, "DAKO 1/129/619"),
    ("relief-1893/ladyzhinka.tsv", "position", 189, "DAKO 1/129/656"),
    ("relief-1893/talne.tsv", "position", 380, "DAKO 1/129/646"),
    ("buki-synagogue/buki.tsv", "position", 1097, "DAKO 1/129/205"),
    ("comparison-1893/first-pass.tsv", "earlier English draft", 260, "DAKO 1/129/619"),
    ("comparison-1893/counts.tsv", "paired household counts", 260, "DAKO 1/129/619"),
    ("comparison-1893/subtotals.tsv", "control including one clipped and one grand total", 13, "DAKO 1/129/619"),
    ("comparison-1808/positions.csv", "field comparison", 382, None),
    ("comparison-1875/verdicts.csv", "field comparison", 184, None),
    ("catalog.tsv", "regional catalog entry", 314, None),
    ("uman-1897.tsv", "inventory reference", 149, None),
    ("fields.tsv", "excerpt", 43, None),
    ("readings.tsv", "selected fragment", 9, None),
    ("../finding-list.tsv", "archive reference", 173, None),
    ("../volumes.tsv", "volume", 7, None),
    ("../translation/records.tsv", "observation", 36, None),
    ("../census.tsv", "census return", 2, None),
]


def build():
    tables, positions = [], set()
    for name, unit, expected, source in TABLES:
        path = ROOT / name
        delimiter = ',' if path.suffix == '.csv' else '\t'
        with path.open(encoding='utf-8', newline='') as f:
            table = csv.DictReader(f, delimiter=delimiter, strict=True)
            data = list(table)
        if len(data) != expected or any(None in r or None in r.values() for r in data):
            raise ValueError('Check coverage and columns in ' + name)
        entry = dict(path=name, unit=unit, rows=len(data), delimiter=delimiter,
                     columns=table.fieldnames, sha256=hashlib.sha256(path.read_bytes()).hexdigest())
        if source:
            entry['archive'] = source
        if unit == "position":
            ids = {r["id"] for r in data}
            if len(ids) != len(data) or ids & positions or {r["file"] for r in data} != {source}:
                raise ValueError('Invalid position IDs or source in ' + name)
            positions.update(ids)
        if unit in ('paired household counts', 'earlier English draft'):
            entry['join'] = {"path": "relief-1893/buki.tsv", "key": "id", "relationship": "one-to-one"}
        tables.append(entry)
    output = dict(format_version=1, encoding='UTF-8', paths_relative_to='manifest.json',
                  indexed_positions=len(positions), warning='Draft readings. IDs locate entries, not people. Tables overlap.',
                  tables=tables)
    return json.dumps(output, ensure_ascii=False, indent=2) + '\n'


if __name__ == '__main__':
    dest = ROOT / 'manifest.json'
    value = build()
    if sys.argv[1:] == ['--write']:
        dest.write_text(value, encoding='utf-8')
    elif sys.argv[1:] or value != dest.read_text(encoding='utf-8'):
        sys.exit('After checking the change, run python3 -B corpus/manifest.py --write.')
    print('Verified coverage and checksums for', len(TABLES), 'public tables.')
