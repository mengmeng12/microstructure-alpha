"""Synthetic P2 v1. One security, one session. Time in ms from UTC midnight."""
from dataclasses import dataclass

OPEN = 14 * 3600000 + 30 * 60000
CLOSE = 18 * 3600000  # Synthetic early close, exclusive.
EVENT = OPEN + 1000
VISIBLE = EVENT + 10
EXIT = VISIBLE + 5000
FEES = (0, 5, 10, 20)
DELAYS = (0, 10, 40)


@dataclass(frozen=True)
class Quote:
    ms: int  # Time visible to this observer.
    seq: int | None
    bid: int  # Cents, sufficient size for one share.
    ask: int

    @property
    def mid(self):
        return (self.ask + self.bid) / 2


def prior(quotes, ms, seq=None, max_age=100):
    """Require causal order. Never fall back behind a bad current quote."""
    if not OPEN <= ms < CLOSE:
        return None
    available = []
    for q in quotes:
        if not OPEN <= q.ms <= ms:
            continue
        if q.ms == ms:
            if seq is None or q.seq is None or q.seq == seq:
                return None
            if q.seq > seq:
                continue
        available.append(q)
    if not available:
        return None
    last = max(q.ms for q in available)
    batch = [q for q in available if q.ms == last]
    if len(batch) > 1:
        keys = {q.seq for q in batch}
        if None in keys or len(keys) != len(batch):
            return None
        batch.sort(key=lambda q: q.seq)
    q = batch[-1]
    return q if ms - last <= max_age and 0 < q.bid < q.ask else None


def path(reaction_ms):
    # An aggressive buy at EVENT, seq 2, at 10001 cents.
    # Identical terminal value across two assumed repricing speeds.
    return [
        Quote(EVENT, 1, 9999, 10001),
        Quote(EVENT, 3, 10000, 10002),
        Quote(EVENT + reaction_ms, 4, 10005, 10007),
        Quote(EXIT - 1, 5, 10005, 10007),
    ]


def observe(quotes):
    before = prior(quotes, EVENT, 2)
    visible = prior(quotes, VISIBLE)
    if before is None or visible is None:
        return None
    side = 1 if 10001 > before.mid else -1 if 10001 < before.mid else 0
    return before, visible, side


def execute(quotes, delay):
    """Buy once on a positive signal and liquidate at a fixed time."""
    if delay < 0 or VISIBLE + delay >= EXIT:
        raise ValueError("Invalid arrival")
    signal = observe(quotes)
    arrival = prior(quotes, VISIBLE + delay)
    exit_quote = prior(quotes, EXIT)
    if signal is None or signal[2] != 1 or arrival is None or exit_quote is None:
        return None
    before, visible, _ = signal
    buy, sell = arrival.ask, exit_quote.bid
    return {
        "prior_mid": before.mid, "visible_mid": visible.mid,
        "arrival_mid": arrival.mid, "buy": buy, "sell": sell,
        "mid_return_bp": (exit_quote.mid - visible.mid) * 10000 / visible.mid,
        "effective_spread_bp": 2 * (buy - arrival.mid) * 10000 / arrival.mid,
        "net_bp": {f: ((sell - buy) * 10000 - (buy + sell) * f) / buy
                   for f in FEES},
    }


if __name__ == "__main__":
    for speed in (5, 30):
        for latency in DELAYS:
            print(speed, latency, execute(path(speed), latency))
