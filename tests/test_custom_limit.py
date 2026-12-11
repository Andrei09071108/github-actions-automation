import unittest

from src.follow_up import needs_follow_up


class CustomLimitTests(unittest.TestCase):
    def test_below_custom_limit(self):
        self.assertFalse(needs_follow_up(11, limit_hours=12))

    def test_at_custom_limit(self):
        self.assertTrue(needs_follow_up(12, limit_hours=12))

    def test_above_custom_limit(self):
        self.assertTrue(needs_follow_up(13, limit_hours=12))
