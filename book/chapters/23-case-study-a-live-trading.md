# Chapter 23. Case study: a live trading simulator for Binance in five minutes

> Status tag: [Implemented]. Stub, not drafted.

## Brief

Template applied. The claim: most backtests fill a limit order when the market touches its price, ignoring the queue, and the queue is where adverse selection comes from. `BnSimKaspr`: one `Group`, the feed actor outside it, console actors for a Python client over ZMQ. Orders from Python. Chunks and the ladder. Sync and reconnects for Binance, Coinbase and Hyperliquid as instances of Chapter 16. Market time as the exchange's event time. What the slippage probe reports.

## Sources

Sources: `~/binance_sim_article/article_substack.md` (+ `images/`); `sim/BINANCE.md`; `sim/CRYPTO.md`; `arch_substack/draft_v2.md` §9.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
