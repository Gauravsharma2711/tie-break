import unittest

from dispatchbench.__main__ import compare
from dispatchbench.score import score


class DemoTests(unittest.TestCase):
    def test_matched_histories(self):
        for family in (5, 42):
            with self.subTest(family=family):
                directed, relay = compare(family)
                self.assertEqual(len(directed), 8)
                self.assertEqual(directed, relay)
                self.assertEqual(score(directed, 8, "steering"), 1.0)
                self.assertTrue(all(row["O"] == row["disposition"] for row in relay))
