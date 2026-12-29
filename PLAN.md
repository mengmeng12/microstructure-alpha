# P2 · Market microstructure and execution costs

A market maker may raise the quote after a buy order before a follower can act. Can order flow forecast midquote changes over 5 seconds to 5 minutes? How much of that move remains after execution costs?

## Test event ordering first

Generate synthetic orders, trades and quotes. Match trades only to valid quotes visible before execution. Use sequence numbers to order events with identical timestamps. Leave ambiguous matches missing. Test stale and crossed quotes, early closes and latency. Perturbing future events must leave the current signal unchanged.

## Market maker response

Verify access to trades and national best bid and offer (NBBO) data, historical coverage, quote size units and timestamp precision. Hold net buying volume and the current book fixed. Test whether event order improves on zero forecasts and static depth imbalance. Roll forward by day, purge overlapping labels and construct day-block intervals for error differences. Withhold claims of incremental value when the interval spans zero.

Report effective spreads and returns after latency separately. If the zero-latency strategy still loses money, faster execution alone cannot explain the loss.

## Handoff

Align security identifiers and units with P1. Supply P5 with UTC timestamps, trading dates, side, size, execution frequency, latency in milliseconds, one-way cost estimates in bp known at the decision time and `available_at`. Store realized costs separately. Re-estimate daily costs for the intended execution schedule. Restrict historical work to pre-2018 data. Use simulations until ordered trade and quote data are available.
