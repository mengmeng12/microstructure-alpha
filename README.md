# P2 · Market Microstructure and Execution

How much of a price move can a trader capture after observing an order and waiting for execution?

**Synthetic events · 2026-12-29**

When the market maker repriced after 30 ms, increasing order latency from 0 to 40 ms cut the round-trip return from about +3 to −2 bp before additional fees.

[Results and reproduction steps](RESULTS.md) · [Research plan](PLAN.md) · [Cross-project review](https://github.com/mengmeng12/alpha-research-inputs/blob/main/REVIEW.md)

[Data contract](https://github.com/mengmeng12/alpha-research-inputs/blob/main/CONTRACT.md) · [Study protocol](https://github.com/mengmeng12/alpha-research-inputs/blob/main/PROTOCOL.md) · [Research hub](https://github.com/mengmeng12/alpha-research-inputs)

## Run the tests

We used Python 3.13.5 and the standard library. The experiment uses only synthetic orders and quotes.

```sh
python -B -m unittest discover -v
```
