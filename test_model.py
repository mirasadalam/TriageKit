import unittest
from model import Router, load


class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.model = Router(load("train.csv"))

    def test_unknown(self):
        self.assertEqual(self.model.route("zzz")[0], "Manual review")

    def test_routing(self):
        self.assertEqual(self.model.route("RESET PASSWORD!")[0], "Access")

    def test_strict(self):
        self.assertEqual(self.model.route("refund", 1)[0], "Manual review")

    def test_split(self):
        self.assertFalse({x for _, x in load("train.csv")} & {x for _, x in load("holdout.csv")})
