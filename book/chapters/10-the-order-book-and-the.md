# Chapter 10. The order book and the queue.

## Brief

The book as a queue of individual orders at each price, and what that representation permits that a book of totals does not. The execution of a simulated order: the three cases, and why only one of them is an execution. What the simulator knows, what it infers, and what it does not model. The delay model: an order enters the book at the time it would have arrived. Feeds that publish totals, and the division of each price into orders of fixed size that lets one book serve both kinds of feed. The invariants a handler must preserve. Why a backtest that executes an order when the price reaches its level reports a result the market would not have given.

## Sources

`frame_kaspr/src/OB_SIMULATION.md`; `arch_substack/draft_v2.md` §4; Zenodo 24782532 §13.2–13.3, §14.1; `sim/BINANCE.md`.

## Sections

<!-- draft the section list from the brief -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
