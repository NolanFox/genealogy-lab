"""Rebuild or verify search.html using only the four published name tables."""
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
    payload = json.dumps([books, rows], separators=(',', ':'), ensure_ascii=False)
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
