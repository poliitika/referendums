import json
from pathlib import Path
import unittest


DATA = json.loads((Path(__file__).resolve().parents[1] / 'data/ee.json').read_text(encoding='utf-8'))
DAYS = DATA['referendums']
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

    def test_sources_and_totals(self):
        for key, day in DAYS.items():
            self.assertEqual(key, 'ee:referendum:' + day['referendum_date'])
            self.assertLessEqual(day['referendum_date'], DATA['retrieved_on'])
            self.assertTrue(set(day['sources']).issubset(DATA['sources']))
            for flag in day.get('flags', []):
                self.assertIn(flag['source'], day['sources'])
            for q in day['questions'].values():
                self.assertEqual(q['yes_votes'] + q['no_votes'], q['valid_ballots'])
                self.assertEqual(q['valid_ballots'] + q['invalid_ballots'], q['voters'])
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

    def test_reporting_units(self):
        for day, size in [(CONSTITUTION, 25), (ACCESSION, 17)]:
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
