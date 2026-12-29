# P2 · Synthetic quotes and execution latency

**2026-12-29 · Two deterministic paths, three delays per path, one asset.** The main checks require earlier signals to remain unchanged after future quotes change, reject unresolved timestamp ties and distinguish the pre-event quote, signal-time quote, arrival quote and execution price. Stop on any failure. All five tests passed, including early closes, stale or crossed quotes and fees.

## Reproduce

Run from the repository root with Python 3.10 or later. Only the standard library is required.

```sh
python -B -m unittest -v test_event_time
python -B event_time.py
```

## One aggressive buy under two repricing assumptions

The clock counts milliseconds from midnight UTC on a synthetic early-close day. A quote expires after 100 ms. Prices are in cents. The pre-trade midpoint is 10000 and the trade price is 10001. Ignoring sequence numbers could match the trade to the updated midpoint of 10001 at the same timestamp, erasing the buy signal.

The signal becomes visible 10 ms after the trade. The market maker moves the midpoint to 10006 after either 5 or 30 ms. The primary comparison fixes repricing at 30 ms and compares delays of 0 and 40 ms.

Start flat, buy one share at the ask on arrival and sell at the bid of 10005 exactly 5 seconds after signal visibility. Measure midpoint changes from signal visibility and net returns relative to purchase notional. Quotes already include the spread. Apply additional fees to each side’s traded value. The four net columns show returns at one-way fees of 0, 5, 10 and 20 bp. Changes, effective spreads and returns are in bp.

| Repricing (ms) | Delay (ms) | Visible mid | Arrival mid | Buy price | Mid change | Effective spread | Net 0 | Net 5 | Net 10 | Net 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 30 | 0, 10 | 10001 | 10001 | 10002 | 5.00 | 2.00 | 3.00 | −7.00 | −17.00 | −37.01 |
| 30 | 40 | 10001 | 10006 | 10007 | 5.00 | 2.00 | −2.00 | −12.00 | −22.00 | −41.99 |
| 5 | 0, 10, 40 | 10006 | 10006 | 10007 | 0.00 | 2.00 | −2.00 | −12.00 | −22.00 | −41.99 |

Under slow repricing, the return before additional fees falls from about +3 bp to −2 bp. Under fast repricing, the move has already finished when the signal becomes visible, even at zero order latency.

The simulation assumes full execution at quoted prices and omits queueing and own-order impact. It specifies the response time and does not estimate market predictability or equilibrium behavior. Keep realized prices out of P5’s ex ante cost inputs and daily calibration. The next test needs ordered event data and must control for net buying volume and the current book.
