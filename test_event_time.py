import unittest

from event_time import (CLOSE, EVENT, EXIT, OPEN, VISIBLE, Quote,
                        execute, observe, path, prior)


class EventTimeTests(unittest.TestCase):
    def test_sequence(self):
        quotes = path(30)
        self.assertEqual(prior(quotes[::-1], EVENT, 2), quotes[0])
        self.assertEqual(prior(quotes, EVENT + 1), quotes[1])
        self.assertIsNone(prior(quotes, EVENT))
        self.assertIsNone(prior(quotes, EVENT, 1))
        unknown = [Quote(EVENT, None, 1, 3)]
        self.assertIsNone(prior(unknown, EVENT, 2))
        self.assertIsNone(prior(unknown + quotes, EVENT + 1))

    def test_session(self):
        self.assertIsNone(prior([Quote(OPEN - 1, 1, 1, 3)], OPEN))
        self.assertIsNone(prior([Quote(CLOSE - 1, 1, 1, 3)], CLOSE))

    def test_invalid_latest(self):
        quotes = path(30)
        for bid in (0, 3, 4):
            self.assertIsNone(prior(quotes + [Quote(EVENT + 2, 4, bid, 3)], VISIBLE))
        self.assertIsNone(prior(quotes, EVENT + 131))
        self.assertIsNone(execute(quotes[:-1], 0))

    def test_future_change(self):
        quotes = path(30)
        altered = quotes[:2] + [Quote(VISIBLE + 1, 4, 9000, 9002), quotes[-1]]
        self.assertEqual(observe(quotes), observe(altered))
        self.assertNotEqual(execute(quotes, 10), execute(altered, 10))

    def test_prices_and_cost(self):
        fast, late = execute(path(30), 0), execute(path(30), 40)
        self.assertEqual((fast["prior_mid"], fast["visible_mid"],
                          late["arrival_mid"], late["buy"]), (10000, 10001, 10006, 10007))
        self.assertAlmostEqual(fast["net_bp"][5], (30000 - 5 * 20007) / 10002)
        self.assertGreater(fast["net_bp"][0], 0)
        self.assertLess(late["net_bp"][0], 0)
        self.assertLess(execute(path(5), 0)["net_bp"][0], 0)
        self.assertIsNone(execute(path(30), 20))  # Unknown order at same time.
        for delay in (-1, EXIT - VISIBLE):
            with self.assertRaises(ValueError):
                execute(path(30), delay)
