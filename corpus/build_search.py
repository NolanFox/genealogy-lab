"""Rebuild or verify search.html from four books and the saved Buki readings."""
import csv
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent


def render():
    rows = []
    books = {}
    for fid, stem, count in [('619', 'relief-1893/buki', 260),
                             ('656', 'relief-1893/ladyzhinka', 189),
                             ('646', 'relief-1893/talne', 380),
                             ('205', 'buki-synagogue/buki', 1097)]:
        path = HERE / (stem + '.tsv')
        guide = path.with_name('README.md').read_text(encoding='utf-8')
        links = set(re.findall(r'https://commons\.wikimedia\.org/wiki/File:ДАКО_1-129-'
                               + fid + r'\.[^<>]+?\.pdf', guide))
        if len(links) != 1:
            raise ValueError('scan link ' + fid)
        books[fid] = links.pop().split('/wiki/')[1]
        with path.open(encoding='utf-8', newline='') as f:
            book = list(csv.reader(f, delimiter='\t', strict=True))[1:]
        if len(book) != count or any(not r[0].startswith(fid + '-') or not r[3].isdigit()
                                     or len(r) != (14 if fid == '205' else 12) for r in book):
            raise ValueError(fid)
        rows.extend(book)
    if len(set(row[0] for row in rows)) != len(rows):
        raise ValueError('duplicate IDs')
    template = (HERE / 'search-template.html').read_text(encoding='utf-8')
    pairs = {}
    def read_table(name):
        path = HERE / 'comparison-1893' / name
        with path.open(encoding='utf-8', newline='') as f:
            return list(csv.DictReader(f, delimiter='\t', strict=True))
    positions = {r[0]:[r[3], r[4], r[6]] for r in rows if r[0].startswith('619-')}
    for name in ['first-pass.tsv', 'counts.tsv']:
        seen = set()
        for record in read_table(name):
            loc = record['id']
            if (loc in seen or positions.get(loc) != [record[k] for k in ['pdf','side','row']]):
                raise ValueError('Invalid or repeated position ' + loc)
            seen.add(loc)
            if name == 'first-pass.tsv':
                if not record['first_name_line'] or record['status'] != 'first pass only':
                    raise ValueError('Missing earlier reading ' + loc)
                pairs[loc] = [record['first_name_line']]
            else:
                pairs[loc].extend(int(record[k]) for k in ['first_m','first_f','review_m','review_f'])
        if seen != set(positions):
            raise ValueError('Incomplete comparison ' + name)
    target, = [(int(r['clerk_m']), int(r['clerk_f'])) for r in read_table('subtotals.tsv')
               if r['pdf'] == '12' and r['side'] == 'L' and r['status'] == 'legible']
    payload = json.dumps([books, rows, pairs, target], separators=(',', ':'), ensure_ascii=False)
    token = '/*PUBLIC_TABLES*/[{},[]]'
    if template.count(token) != 1:
        raise ValueError('missing slot')
    return template.replace(token, payload.replace('<', r'\u003c'))


if __name__ == '__main__':
    page = HERE / 'search.html'
    content = render()
    if sys.argv[1:] == ['--write']:
        page.write_text(content, encoding='utf-8')
    elif sys.argv[1:] or page.read_text(encoding='utf-8') != content:
        sys.exit('Use python3 -B build_search.py --write after reviewing the public tables.')
    print('Verified 1,926 entries from four files.')
