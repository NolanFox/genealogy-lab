import unittest
from replay import conclusions, table, review


class TranslationTests(unittest.TestCase):
    def setUp(self):
        self.ids = {r['id'] for r in table('translation/records.tsv')}
        self.ages = table('corpus/comparison-1808/positions.csv')
        self.fields = table('corpus/comparison-1875/verdicts.csv')

    def test_arithmetic(self):
        groups, _ = review(self.ages, self.fields)
        self.assertEqual(groups[True, True], 7)

    def test_duplicate(self):
        self.ages[0] = self.ages[1]
        with self.assertRaises(ValueError):
            review(self.ages, self.fields)

    def test_bad_verdict(self):
        self.fields[0]['verdict'] = 'unresolved'
        with self.assertRaises(ValueError):
            review(self.ages, self.fields)

    def test_unlink(self):
        claims = conclusions(self.ids, True)
        self.assertEqual(len(claims), 5)
        self.assertEqual(conclusions(self.ids, False), claims[:3]+claims[4:])

    def test_withdraw(self):
        claims = conclusions(self.ids, True)
        self.assertEqual(conclusions(self.ids-{'C35'}, True), claims[:2]+claims[3:])
        self.assertEqual(conclusions(self.ids-{'C34'}, True), [claims[0], claims[2], claims[4]])
        self.assertEqual(conclusions(self.ids-{'C07'}, True), claims[:4])

    def test_table(self):
        rows = table('translation/records.tsv')
        self.assertEqual(len(rows), len(self.ids))
        self.assertEqual(len({r['case'] for r in rows}), 10)
        for r in rows:
            self.assertTrue(all(r.values()))
            self.assertTrue(r['source'].startswith('https://genealogy.nolanandrewfox.com/stories/'))


if __name__ == '__main__':
    unittest.main()
