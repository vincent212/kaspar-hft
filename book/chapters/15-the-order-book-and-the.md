# Chapter 15. The order book and the queue

> Status tag: [Implemented]. Stub, not drafted.

## Brief

Market-by-order books: a FIFO of individual orders per price level. Queue position as a defined quantity, and the link to Chapter 5. Fill inference in simulation, with the worked example given room: the three cases, a simulated order arriving at a price, a real order trading at that price, and a real order behind the simulated order trading, and why only the third fills the simulated order. **What the simulator knows and what it infers**: known, every real order's position and every recorded execution; inferred, that the simulated order would have been ahead of the executed real order and that the aggressor would have continued into it; not modelled, the aggressor's reaction to the simulated order's presence. The latency model. Price-level feeds and `Mbp2Mbo`. The rules every handler must respect. Where Kaspar sits among replay simulators and why agent-based and generative simulators answer a different question. Market impact and what a replay can and cannot answer.

## Sources

Sources: `frame_kaspr/src/OB_SIMULATION.md`; `arch_substack/draft_v2.md` §4, §9; `sim/BINANCE.md`; Zenodo 24782532 §13–15; `substack/kaspar_global_connectivity.md`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
