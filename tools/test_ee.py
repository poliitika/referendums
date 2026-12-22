import json
from pathlib import Path
import unittest


DATA = json.loads((Path(__file__).resolve().parents[1] / 'data/ee.json').read_text(encoding='utf-8'))
DAYS = DATA['referendums']
NATIONAL_ASSEMBLY = DAYS['ee:referendum:1936-02-23']
RESTORATION = DAYS['ee:referendum:1991-03-03']
CONSTITUTION = DAYS['ee:referendum:1992-06-28']
ACCESSION = DAYS['ee:referendum:2003-09-14']
COUNTS = ('turnout_denominator', 'yes_votes', 'no_votes', 'invalid_ballots')


class ReferendumTest(unittest.TestCase):
    def test_decisions(self):
        cases = [
            (RESTORATION, 'main', 1144309, 948130, 737964, 203199, 6967, 'approved'),
            (CONSTITUTION, 'main', 669080, 446708, 407867, 36147, 2694, 'approved'),
            (CONSTITUTION, 'additional', 669080, 446478, 205980, 236819, 3679, 'rejected'),
            (ACCESSION, 'main', 867714, 555835, 369657, 183454, 2724, 'approved'),
        ]
        for day, key, base, voters, yes, no, invalid, outcome in cases:
            q = day['questions'][key]
            self.assertEqual((q['turnout_denominator'], q['voters'], q['yes_votes'], q['no_votes'],
                              q['invalid_ballots'], q['outcome']), (base, voters, yes, no, invalid, outcome))
            self.assertTrue(q['text'].endswith('?'))

    def test_prewar_results(self):
        cases = [
            ('1923-02-17', '1923-02-19', 700357, 461005, 328369, 130476, 2160, None, None, 'approved'),
            ('1932-08-13', '1932-08-15', 765111, 692364, 333979, 345215, 6520, None, 6650, 'rejected'),
            ('1933-06-10', '1933-06-12', 749453, 498139, 161598, 333118, 1714, None, 1709, 'rejected'),
            ('1933-10-14', '1933-10-16', 739416, 576317, 416878, 156894, 1469, 1076, None, 'approved'),
            ('1936-02-23', '1936-02-25', 759338, 629217, 474218, 148824, 6175, None, None, 'approved'),
        ]
        fields = ('turnout_denominator', 'voters', 'yes_votes', 'no_votes', 'invalid_ballots',
                  'neutral_votes', 'empty_envelopes', 'outcome')
        for start, end, *expected in cases:
            with self.subTest(start=start):
                day = DAYS['ee:referendum:' + start]
                q = day['questions']['main']
                self.assertEqual(day['referendum_end_date'], end)
                self.assertEqual(q['text_basis'], 'proposal_title')
                self.assertEqual([q.get(field) for field in fields], expected)

    def test_sources_and_totals(self):
        for key, day in DAYS.items():
            self.assertEqual(key, 'ee:referendum:' + day['referendum_date'])
            self.assertLessEqual(day['referendum_date'], DATA['retrieved_on'])
            if 'referendum_end_date' in day:
                self.assertLess(day['referendum_date'], day['referendum_end_date'])
                self.assertLessEqual(day['referendum_end_date'], DATA['retrieved_on'])
            self.assertTrue(set(day['sources']).issubset(DATA['sources']))
            for flag in day.get('flags', []):
                self.assertIn(flag['source'], day['sources'])
            for q in day['questions'].values():
                self.assertEqual(q['yes_votes'] + q['no_votes'] + q.get('neutral_votes', 0), q['valid_ballots'])
                self.assertEqual(q['valid_ballots'] + q['invalid_ballots'] + q.get('empty_envelopes', 0), q['voters'])
                self.assertLessEqual(q['voters'], q['turnout_denominator'])

    def test_1991_protocol(self):
        q = RESTORATION['questions']['main']
        self.assertEqual(q['ballot_recipients'], 949354)
        self.assertLessEqual(q['voters'], q['ballot_recipients'])
        self.assertLessEqual(q['ballot_recipients'], q['turnout_denominator'])
        self.assertNotIn('turnout_percent', q)
        self.assertEqual((RESTORATION['reporting_voting_districts'], RESTORATION['voting_districts']), (1001, 1008))
        self.assertTrue(any(f.get('field') == 'reporting_voting_districts' for f in RESTORATION['flags']))

    def test_published_turnout(self):
        for day, key, published, calculated in [(CONSTITUTION, 'main', 66.8, 66.8),
                                                (CONSTITUTION, 'additional', 66.8, 66.7),
                                                (ACCESSION, 'main', 64.1, 64.1)]:
            q = day['questions'][key]
            self.assertEqual(q['turnout_percent'], published)
            self.assertEqual(round(100 * q['voters'] / q['turnout_denominator'], 1), calculated)
        self.assertTrue(any(f.get('field') == 'questions' and 'additional' in f['comment']
                            for f in CONSTITUTION['flags']))

    def test_1936_turnout(self):
        q = NATIONAL_ASSEMBLY['questions']['main']
        self.assertEqual(q['turnout_percent'], 82.86)
        self.assertEqual(round(100 * q['voters'] / q['turnout_denominator'], 2), q['turnout_percent'])

    def test_1936_vorumaa(self):
        unit = NATIONAL_ASSEMBLY['questions']['main']['reporting_units']['Võrumaa']
        self.assertEqual(tuple(unit[field] for field in COUNTS), (53837, 31850, 11392, 130))
        self.assertEqual(sum(unit[field] for field in COUNTS[1:]), 43372)

    def test_reporting_units(self):
        for day, size in [(NATIONAL_ASSEMBLY, 14), (CONSTITUTION, 25), (ACCESSION, 17)]:
            for q in day['questions'].values():
                units = q['reporting_units']
                self.assertEqual(len(units), size)
                for field in COUNTS:
                    self.assertEqual(sum(u[field] for u in units.values()), q[field])
                for u in units.values():
                    self.assertLessEqual(u['yes_votes'] + u['no_votes'] + u['invalid_ballots'], u['turnout_denominator'])
        main, extra = (CONSTITUTION['questions'][key]['reporting_units'] for key in ('main', 'additional'))
        self.assertEqual({k: r['turnout_denominator'] for k, r in main.items()},
                         {k: r['turnout_denominator'] for k, r in extra.items()})

    def test_overseas_ballots_are_counted_once(self):
        for key, expected in [('main', (8314, 8010, 206, 26)), ('additional', (8314, 1673, 6514, 39))]:
            q = CONSTITUTION['questions'][key]
            self.assertEqual(q['overseas_unit'], 'Lisajaoskonnad')
            self.assertEqual(tuple(q['reporting_units'][q['overseas_unit']][k] for k in COUNTS), expected)
        q = ACCESSION['questions']['main']
        subset = q['overseas_subset']
        self.assertEqual(subset['included_in'], 'Tallinna linn')
        self.assertEqual(tuple(subset[k] for k in COUNTS), (2768, 2583, 174, 11))
        for k in COUNTS:
            self.assertLessEqual(subset[k], q['reporting_units'][subset['included_in']][k])
