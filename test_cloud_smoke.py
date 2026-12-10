import unittest
from reconnect import apply_messages

class CloudSmokeTest(unittest.TestCase):
    def test_duplicate_followed_by_gap(self):
        self.assertEqual(apply_messages(7, [(8, "A"), (8, "dup"), (10, "C")]), (["A"], 8, 9))
