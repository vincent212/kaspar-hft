# Chapter 23. The live Binance simulator

<!-- status: Implemented -->

## Brief

Template applied. The claim: most backtests fill a limit order when the market touches its price, ignoring the queue, and the queue is where adverse selection comes from. `BnSimKaspr`: one `Group`, the feed actor outside it, console actors for a Python client over ZMQ. Orders from Python. Chunks and the ladder. Sync and reconnects for Binance, Coinbase and Hyperliquid as instances of Chapter 16. Market time as the exchange's event time. What the slippage probe reports.

## Sources

Sources: `~/binance_sim_article/article_substack.md` (+ `images/`); `sim/BINANCE.md`; `sim/CRYPTO.md`; `arch_substack/draft_v2.md` §9.

## Sections

<!-- draft the section list from the brief -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
