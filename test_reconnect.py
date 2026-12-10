import unittest
from reconnect import apply_messages

class ReplayTests(unittest.TestCase):
    def test_in_order(self):
        self.assertEqual(apply_messages(7, [(8, "A"), (9, "B")]), (["A", "B"], 9, None))

    def test_duplicate(self):
        self.assertEqual(apply_messages(7, [(8, "A"), (8, "duplicate"), (9, "B")]),
                         (["A", "B"], 9, None))

    def test_gap(self):
        self.assertEqual(apply_messages(7, [(8, "A"), (10, "C"), (9, "B")]), (["A"], 8, 9))

    def test_stale(self):
        self.assertEqual(apply_messages(9, [(8, "A"), (9, "B"), (10, "C")]), (["C"], 10, None))

    def test_empty(self):
        self.assertEqual(apply_messages(7, []), ([], 7, None))

    def test_stop_consuming_at_gap(self):
        def stream():
            yield 9, "B"
            self.fail("read past the first gap")
        self.assertEqual(apply_messages(7, stream()), ([], 7, 8))
