"""Generate or verify a single offline search page from the three public TSVs."""
from collections import Counter
import csv
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
FILES = {'buki': (619, 'Buki', 260), 'ladyzhinka': (656, 'Ladyzhinka', 189),
         'talne': (646, 'Talne', 380)}
HEADER = 'id town file pdf side list row name_line surname alternative check status'.split()


def require(test, reason):
    if not test:
        raise ValueError(reason)


def load():
    combined = []
    for stem, (num, town, size) in FILES.items():
        with (ROOT / (stem + '.tsv')).open(encoding='utf-8', newline='') as f:
            parsed = csv.reader(f, delimiter='\t', strict=True)
            require(next(parsed) == HEADER, stem)
            records = list(parsed)
        require(len(records) == size, town)
        for i, fields in enumerate(records, 1):
            key = f'{num}-{i:03}'
            require(len(fields) == len(HEADER), key)
            require(fields[:3] == [key, town, f'DAKO 1/129/{num}'], key)
            require(fields[11] == 'draft', key)
            require(fields[7] and fields[8] and fields[3].isdigit() and
                    fields[6].isdigit() and fields[4] in ('L','R',''), key)
            require(all(not v.startswith(('=', '+', '-', '@')) for v in fields), key)
        require(len({tuple(r[2:7]) for r in records}) == size, town + ' locator')
        numbers = [int(r[6]) for r in records]
        if stem == 'buki':
            require(numbers == list(range(1,261)), 'Buki numbers')
            require(records[107][3:7] == ['10', 'L', '', '108'], 'check Buki 108')
        elif stem == 'ladyzhinka':
            require(Counter(r[5] for r in records) == {'A':77,'B':112}, 'A and B')
            require(numbers == [*range(1,78), *range(1,72), *range(71,112)], 'repeated 71')
            require([r[3:5] for r in records[147:149]] == [['22','L'],['22','R']], '71 sides')
        else:
            require(numbers == [*range(1,121), *range(130,390)], 'Talne jump')
            require(records[119][3] == records[120][3] == '14', 'Talne spread')
        combined.extend(records)
    return combined


def render():
    text = (ROOT / 'template.html').read_text(encoding='utf-8')
    data = json.dumps(load(), ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')
    require(text.count('/*PUBLIC_ROWS*/[]') == 1, 'template')
    return text.replace('/*PUBLIC_ROWS*/[]', data)


if __name__ == '__main__':
    page = ROOT / 'search.html'
    if sys.argv[1:] == ['--write']:
        page.write_text(render(), encoding='utf-8')
    else:
        require(page.read_text(encoding='utf-8') == render(), 'run build.py --write')
    print('Checked all 829 name entries and the offline page.')
