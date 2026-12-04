# Chapter 20. The strategy interface and the three operating modes

> Status tag: [Implemented]. Stub, not drafted.

## Brief

A strategy is one actor per instrument: in, `EndOfBurst`, `Fill`, `Timeout`; out, a change to the position target, or a direct `Order` to cross the spread; registration by `Subscribe` and `FillSub`. The twenty-line strategy. The same actor in Rust. What each of the three types of traders puts in this actor: a target and a participation rate (desk), two targets and a skew (market maker), a signal and a direct order (prop). A model from Part II as one more actor that reads the book and sends predictions to the strategy, by `send` or by `fast_send` according to Chapter 26. The three placements of the strategy. Operating modes as one graph with substituted edges; the two choices are orthogonal; the clock is a property of the data source. **Parity** as a checkable property, stated here and used again in Chapters 22 and 23: the same tape through replay and through live-simulation yields the same fills. The console and monitoring over ZMQ.

## Sources

Sources: `arch_substack/draft_v2.md` §6–7; `STRATEGY_SIMULATOR_GUIDE.md`; `README.md`; `mq0/MQ0_CLIENT_GUIDE.md`; `actors/rust/interop/README.md`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
