"""Generate or verify the alphabetical index and offline search from the three public TSVs."""
from collections import Counter
import csv
from pathlib import Path
import json
import re
from itertools import groupby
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



# Match the offline search. Keep every bracket in the original.
# Omit silent signs from the Latin column. A sort key is never an identity key.
ABC = dict(zip('абвгдежзийклмнопрстуфхцчшщъыьэюяіѣ',
               'a b v g d e zh z i y k l m n o p r s t u f kh ts ch sh shch _ y _ e yu ya i e'.split()))


def latin(name):
    return ''.join(ABC.get(c, c) for c in name.lower()).replace('_', '').replace('[]', '')


def order(row):
    return re.sub('[^a-z]', '', latin(row[8]))


def cell(s):
    return s.replace('|', r'\|').replace('[', r'\[').replace(']', r'\]')


def index():
    rows = sorted(load(), key=lambda r: (order(r), r[8], r[1], int(r[6]), r[0]))
    letters = sorted({order(r)[0].upper() for r in rows})
    contents = ' · '.join(f'[{a}](#{a.lower()})' for a in letters)
    lines = ['# Surnames in three Jewish relief lists, 1893', '',
             'Buki, Ladyzhinka and Talne in Uman district · 829 entries · provisional readings', '',
             contents, '',
             '**Try [G](#g) for Gukaylo.** Find two different entries in Buki, rows 108 and 219. Look at the given names before deciding who belongs to your family.', '',
             'Use Find on Page for part of a surname in either alphabet. Try **Volosh** or **Волош**. English spellings vary. Try Kh for Х, Ts for Ц and y for й. Brackets mark doubtful readings. We sort by the first proposed letter. The [offline search](README.md) can also find alternatives and given names.', '',
             '**Read the last column** as PDF page, side and handwritten row. L means left, R means right. A and B identify two lists in Ladyzhinka. Follow the town link to the file on Wikimedia Commons and choose the page. Count the cover. [How to check a reading and cite it](README.md#find-the-row-on-the-image).', '']
    scans = (ROOT / 'template.html').read_text(encoding='utf-8').split('const scans=')[1].split(';\n')[0]
    for town, link in json.loads(scans).items():
        lines.append(f'[{town}]: <{link}>')
    for initial, group in groupby(rows, key=lambda r: order(r)[0].upper()):
        lines.extend(['', '## ' + initial, '',
                      'Surname | Name on the list | Town and place on the page',
                      '--- | --- | ---'])
        for key, town, _, page, side, book, row, given, surname, alt, *_ in group:
            label = cell(latin(surname)).capitalize()
            other = f' · Other reading {cell(alt)}' if alt else ''
            lines.append(f'{label} | {cell(given)} **{cell(surname)}**{other} | [{town}][{town}] {page}{side} · {book}{row} <!-- {key} -->')
        lines.extend(['', '[Back to the alphabet](#surnames-in-three-jewish-relief-lists-1893)'])
    result = '\n'.join(lines) + '\n'
    require(sorted(re.findall(r'<!-- (\d{3}-\d{3}) -->', result)) ==
            sorted(r[0] for r in rows), 'missing name')
    require(result.count('Gukaylo |') == 2, 'Gukaylo')
    return result


if __name__ == '__main__':
    for filename, content in [('search.html', render()), ('surnames.md', index())]:
        path = ROOT / filename
        if sys.argv[1:] == ['--write']:
            path.write_text(content, encoding='utf-8')
        else:
            require(path.read_text(encoding='utf-8') == content, 'run build.py --write')
    print('Checked all 829 name entries, the alphabet and the offline page.')
