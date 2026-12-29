"""Build small alphabetical reading lists from the public Buki TSV."""
import csv
from collections import Counter
from itertools import groupby
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
KEYS = 'id town file pdf folio position year_hint cyrillic surname_hint hebrew hebrew_status check reviewed_reading reading_status'.split()


def check(ok, label):
    if not ok:
        raise ValueError(label)


def read():
    with (ROOT / 'buki.tsv').open(encoding='utf-8', newline='') as f:
        data = csv.DictReader(f, delimiter='\t', strict=True)
        check(data.fieldnames == KEYS, 'columns')
        rows = list(data)
    for row in rows:
        key = row['id']
        check(None not in row and all(x is not None and not x.startswith(('=', '+', '@', '-'))
                                      for x in row.values()), key)
        check(re.fullmatch(r'205-\d{4}', key) and (row['town'] == 'Buki' or row['pdf'] == '29')
              and row['file'] == 'DAKO 1/129/205' and 1 <= int(row['pdf']) <= 226, key)
        check(re.search('[А-Яа-я]', row['cyrillic']) and row['folio'], key)
        check(row['check'] in ('', 'yes'), key)
        check(bool(row['hebrew']) == (row['hebrew_status'] in ('letters', 'fragment')), key)
        check(not row['hebrew'] or re.fullmatch('[א-ת. ]+', row['hebrew']), key)
        check(row['pdf'] != '61' or row['position'] != '89', 'F30 and F31 already listed')
    check(Counter(r['town'] for r in rows) == {'Buki': 1089, 'Antonovka': 4, 'Ivanki': 4}, 'towns')
    check(len(rows) == len(set(r['id'] for r in rows)) == 1097, 'source IDs')
    check(len(set(r['pdf'] for r in rows)) == 129, 'coverage')
    check(sum(bool(r['surname_hint']) for r in rows) == 1084, 'surname clues')
    check(Counter(r['hebrew_status'] for r in rows if r['hebrew_status']) ==
          {'letters': 16, 'fragment': 68, 'marked': 261}, 'script coverage')
    check(Counter(r['reading_status'] for r in rows) ==
          {'draft': 1082, 'probable': 13, 'reading-unresolved': 2}, 'assessment')
    return rows


def plain(s):
    return s.replace('|', r'\|').replace('[', r'\[').replace(']', r'\]')


def index(rows):
    def order(row):
        return (row['surname_hint'].lower() or '~', row['id'])

    def group(row):
        return row['surname_hint'][:1].upper() or 'Other'

    groups = [(a, list(g)) for a, g in groupby(sorted(rows, key=order), group)]
    letters = ' · '.join(f'[{a}](#{a.lower()})' for a, _ in groups)
    out = ['# Buki synagogue names', '', letters, '',
           '**1,097 provisional readings.** Eight entries concern Antonovka or Ivanki, marked below. Look for a short stem in either alphabet. '
           'Try [V](#v) for Vishnevetsky or [Other](#other) for entries without a Latin surname. '
           'A repeated name can belong to different people. A signature can belong to someone who signed for a neighbor.', '',
           '[Open the source and check an example](README.md) · [All columns including dates and review flags](buki.tsv) · '
           '[Other families on the relief list](../relief-1893/surnames.md)', '',
           'The left column gives a search spelling. An arrow shows a proposed revision. '
           'Read the last two columns as **PDF page · position** followed by the entry ID. A dash means no position. '
           'A missing Hebrew reading here says nothing about whether a signature appears on the page.', '']
    for letter, entries in groups:
        out.extend(['## ' + letter, '', 'Search | Clerk or signer | PDF · Position | ID',
                    '--- | --- | --- | ---'])
        for r in entries:
            label = plain(r['surname_hint'] or '—')
            text = plain(r['cyrillic'])
            if r['town'] != 'Buki':
                text = '**' + r['town'] + '** · ' + text
            if r['reviewed_reading']:
                text += ' → ' + plain(r['reviewed_reading'])
            if r['hebrew']:
                text += ' · ' + r['hebrew']
            if r['reading_status'] == 'reading-unresolved':
                text += ' (unresolved)'
            out.append(f"{label} | {text} | {r['pdf']} · {r['position'] or '—'} | {r['id']}")
        out.extend(['', '[Back to the alphabet](#buki-synagogue-names)', ''])
    text = '\n'.join(out)
    check(sorted(re.findall(r'205-\d{4}', text)) == sorted(r['id'] for r in rows), 'index')
    return text


if __name__ == '__main__':
    path = ROOT / 'surnames.md'
    result = index(read())
    if sys.argv[1:] == ['--write']:
        path.write_text(result, encoding='utf-8')
    else:
        check(path.read_text(encoding='utf-8') == result, 'rebuild with --write')
    print('Checked 1,097 file 205 entries and their alphabetical index.')
