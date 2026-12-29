"""Run python3 -B -m unittest test_places in this directory."""
from collections import Counter
import re
import unittest

from places import load, render


class PlaceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guide = render()
        cls.files = load('uman-1897.tsv', 'reference')
        cls.fields = load('fields.tsv', 'id')

    def test_searchable(self):
        self.assertEqual(len(self.fields), 43)
        self.assertEqual(len({r['locality'] for r in self.fields}), 7)
        for row in self.fields:
            self.assertIn(f"[{row['id']} · {row['year']}]", self.guide)
            self.assertRegex(row['script'], '[А-Яа-яא-ת]')

    def test_repeated_word(self):
        cases = {r['id']: r['english'] for r in self.fields if 'хлѣба' in r['script']}
        self.assertEqual(set(cases), {'F06', 'F11'})
        self.assertIn('bread', cases['F06'].lower())
        self.assertIn('grain', cases['F11'].lower())

    def test_namesakes(self):
        listings = [r for r in self.files if r['place_key'] == 'Antonivka']
        self.assertEqual({r['census_district'] for r in listings}, {'8', '15', '19'})
        self.assertEqual({r['reference'] for r in listings if r['part'] == '4'},
                         {'DAKO 384/12/181', 'DAKO 384/12/465'})

    def test_inventory_only(self):
        self.assertEqual(len(self.files), 149)
        self.assertEqual({int(r['reference'].split('/')[-1]) for r in self.files
                          if r['checked'] == 'inventory only'}, {302, 464, 465, 466})

    def test_catalog_ids_by_tag(self):
        want = Counter()
        for r in load('catalog.tsv', 'snapshot_row'):
            for name in r['place_terms'].split(', '):
                want[name, r['snapshot_row']] += 1
        seen = Counter()
        for section in self.guide.split('\n## ')[1:]:
            title, body = section.split('\n', 1)
            for line in body.splitlines():
                if line.startswith('| ') and line.split('|')[-2].strip().startswith('R0'):
                    for num in re.findall(r'\bR\d{4}\b', line.split('|')[-2]):
                        seen[title, num] += 1
        self.assertEqual(want, seen)

    def test_links(self):
        headings = {name.lower().replace(' ', '-') for name in
                    re.findall(r'^##? (.*)$', self.guide, flags=re.M)}
        self.assertFalse(set(re.findall(r'\]\(#([^)]+)\)', self.guide)) - headings)


if __name__ == '__main__':
    unittest.main()
