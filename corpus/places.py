"""Regenerate the town index with python3 -B corpus/places.py --write."""
import argparse
from collections import defaultdict
import csv
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
HINTS = {
    'Buki': 'Start with [the 1808 roster](../guide.md#1808--try-this-in-buki) and [the 1875 number puzzle](comparison-1875/README.md). File 466 and files 475–477 are in different counting areas. R0096 mentions Buki but file 443 is headed [Kriachkivka](#kriachkivka).',
    'Antonivka': 'Which part 4? Both 181 and 465 qualify. Check the local administrative unit, or volost, first. [Try this exercise](../skills/resolve-place-namesakes/SKILL.md).',
    'Talne': 'Looking for the sugar factory? Check file 523 as well as files 281–302. Use the headings to separate the town, estate and neighboring settlements.',
    'Podibna': 'The regional catalog has no Podibna tag. The census inventory supplies five leads. Compare the visitor’s birthplace here with [Zelenyi Rog](#zelenyi-rog).',
    'Zelenyi Rog': 'Compare the same word for grain here and bread in [Justingrad](#justingrad). For birthplaces, [withdraw the proposed match](../skills/withdraw-record-link/SKILL.md).',
    'Justingrad': 'Also try [Yustingrad](#yustingrad) and the spellings on the [two census sheets](README.md#the-two-returns). Look in Lipovets district as well as nearby Uman district. Keep place of registration separate from home.',
    'Yustingrad': 'See [Justingrad](#justingrad) as a second search. Count duplicate row IDs only once.',
    'Sokolivka': 'Check [Sokolovka](#sokolovka) as a second spelling. Verify the district and neighboring towns before connecting similarly named places.',
    'Sokolovka': 'Also search [Sokolivka](#sokolivka). The 1837 groupings repeat across the roll. [See how to check the omitted positions](https://genealogy.nolanandrewfox.com/stories/reading-the-whole-town#a-page).',
    'Uman': 'For the city, begin with the census districts. For the wider district, use the village headings above. The city list continues at 518. See [three earlier volumes](../guide.md).',
    'Minsk': 'Compare two Jewish birth entries. The patronymic can recover a father’s first name without establishing his surname.',
    'Ladyzhynka': 'Also search [Ladyzhinka](#ladyzhinka). File 158 occurs twice in the catalog.',
    'Kriachkivka': 'Check the heading on file 443. The catalog includes the search term [Krachkovskaya](#krachkovskaya).',
    'Ivanka': 'Also consider [Ivanki](#ivanki) and [Ivanky](#ivanky). The name of the volost alone does not establish the village.',
    'unclassified': 'These entries lack a place tag. A known reference may still take you to a town.',
}


def require(test, reason):
    if not test:
        raise ValueError(reason)


def load(path, identifier):
    with (HERE / path).open(encoding='utf-8', newline='') as file:
        rows = list(csv.DictReader(file, delimiter='\t', strict=True))
    require(rows and all(None not in row and None not in row.values() and
                         row[identifier] for row in rows), path)
    require(len({r[identifier] for r in rows}) == len(rows), 'Check IDs in ' + path)
    return rows


def render():
    catalog = load('catalog.tsv', 'snapshot_row')
    census = load('uman-1897.tsv', 'reference')
    fields = load('fields.tsv', 'id')
    groups, books, cards = defaultdict(list), defaultdict(list), defaultdict(list)
    for row in catalog:
        for name in row['place_terms'].split(', '):
            groups[name].append(row)
    for row in census:
        num = row['reference'].split('/')[-1]
        root = 'https://uk.wikisource.org/wiki/Архів:ДАКО/384/12'
        require(row['reference'] == 'DAKO 384/12/' + num and num.isdigit(), num)
        require(row['checked'] in {'item heading', 'inventory only'}, num)
        suffix = '/' + num if row['checked'] == 'item heading' else ''
        require(row['link'] == root + suffix and row['revision'].isdigit(), num)
        books[row['place_key']].append(row)
    for row in fields:
        dest = urlparse(row['source'])
        require(all(row.values()) and dest.scheme == 'https' and
                dest.netloc == 'genealogy.nolanandrewfox.com' and
                dest.path.startswith('/stories/'), row['id'])
        cards[row['locality']].append(row)
    terms = sorted((set(groups) | set(books) | set(cards)) - {'unclassified'})
    out = ['# Find a town', '',
           '**[Buki synagogue and prayer houses](buki-synagogue/README.md)** · '
           '[1,097 name entries](buki-synagogue/surnames.md), including four for Antonovka and four for Ivanki. '
           'Counted separately from the table below.', '',
           '**[Search 829 head entries from Buki, Ladyzhinka and Talne](relief-1893/README.md)** '
           '· The 1893 relief lists are separate from the counts below.', '',
           'Pick a place to see actual readings first, then census files and other leads. '
           'Use the name in a second spelling too. A town may appear as a birthplace, '
           'a place of registration or simply part of an administrative district.', '',
           '**[Buki](#buki) · [Justingrad](#justingrad) · [Sokolovka](#sokolovka) · '
           '[Uman](#uman) · [Podibna](#podibna) · [Zelenyi Rog](#zelenyi-rog) · '
           '[Talne](#talne) · [Minsk](#minsk)**', '',
           '[How to read the tables](README.md) · [Download the repository](https://github.com/NolanFox/genealogy-lab/archive/refs/heads/main.zip)', '',
           'Counts overlap. The final column counts searchable tags. A zero means this table has no entry under that spelling.', '',
           '| Place or tag | [Fields](fields.tsv) | [1897 files](uman-1897.tsv) | [Catalog rows](catalog.tsv) |',
           '| --- | ---: | ---: | ---: |']
    names = terms + ['unclassified']
    for name in names:
        slug = name.lower().replace(' ', '-')
        out.append(f'| [{name}](#{slug}) | {len(cards[name])} | {len(books[name])} | {len(groups[name])} |')
    out += ['', 'The 1897 links open Ukrainian Wikisource. An asterisk opens the [series inventory](<https://uk.wikisource.org/wiki/Архів:ДАКО/384/12>) instead of a file heading. '
            'Look up the number there. A dash means the inventory supplies no single number for that field. '
            'The catalog IDs track the original snapshot. Multiple IDs on one line share the same reference, dates and tags.', '']
    for name in names:
        out += [f'## {name}', '']
        rosters = {'Buki': ('buki', 260), 'Talne': ('talne', 380),
                   'Ladyzhinka': ('ladyzhinka', 189), 'Ladyzhynka': ('ladyzhinka', 189)}
        if name in rosters:
            table, count = rosters[name]
            out += [f'**[1893 relief list · {count} entries](relief-1893/{table}.tsv)** '
                    '· [Search by surname and check the scan](relief-1893/README.md)', '']
        if name == 'Buki':
            out += ['**[Synagogue and prayer houses · 1,089 Buki entries](buki-synagogue/README.md)** '
                    '· [Compare a signature with a relief entry](buki-synagogue/README.md#try-a-search-in-three-scripts)', '']
        if name in HINTS:
            out += [HINTS[name], '']
        if cards[name]:
            out += ['| Source and field | Reading | What to check |', '| --- | --- | --- |']
            for row in cards[name]:
                out.append('| [{id} · {year}]({source}) · {field} | **{script}** · {english} | {check} |'.format(**row))
            out += ['', 'For the exact page, row and Latin spelling see [fields.tsv](fields.tsv).', '']
        if books[name]:
            out += ['**1897 census · DAKO 384/12**', '',
                    '| File | Local area | District / counting area | Part | Scope |',
                    '| --- | --- | --- | --- | --- |']
            for row in books[name]:
                num = row['reference'].split('/')[-1]
                star = '∗' if row['checked'] == 'inventory only' else ''
                out.append(f'| [{num}{star}](<{row["link"]}>) | {row["area_label"]} | '
                           f'{row["census_district"] or "–"} / {row["counting_area"] or "–"} | '
                           f'{row["part"] or "–"} | {row["scope"]} |')
            out.append('')
        if groups[name]:
            same = defaultdict(list)
            for row in groups[name]:
                same[row['year_mentions'], row['reference_tokens'], row['record_tags']].append(row['snapshot_row'])
            out += [f'<details><summary>Browse {len(groups[name])} catalog '
                    f'{"rows" if len(groups[name]) > 1 else "row"} for {name}</summary>', '',
                    '| Years mentioned | Reference | Tags | Row IDs |', '| --- | --- | --- | --- |']
            for (years, ref, tags), ids in sorted(same.items()):
                citation = ref.replace(' | ', ' · ')
                out.append(f'| {years} | {citation} | {tags} | {", ".join(ids)} |')
            out += ['', '</details>', '']
        out += ['[Back to places](#find-a-town)', '']
    return '\n'.join(out)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    output = HERE / 'places.md'
    result = render()
    if args.write:
        output.write_text(result, encoding='utf-8')
    else:
        require(output.read_text(encoding='utf-8') == result, 'Rebuild the place index with --write')
