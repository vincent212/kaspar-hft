# Chapter 18. Model-free passive execution: Shadow-PPOV

> Status tag: [Implemented, Measured]. Stub, not drafted.

## Brief

Prior art: scheduled slicing, POV and its control loop, smart order routing, liquidity seeking, quote matching; optimal-execution theory; queue position and adverse selection; the patents. The method: on a qualifying third-party add, place at the same price and venue and bind by exchange identifier; rest just behind in FIFO; cancel on the followed order's delete; hold through a grace window of B end-of-burst events on a trade. Placement rate as a fixed probability or every N-th add over observed flow. Realisation as eight `light22` actors per instrument with the guards. **The evaluation, made independently reproducible**: parent-order and participation constraints; construction of the passive and aggressive arms in the same actor class; the three latency dials; fill inference (Chapter 15); the slippage definitions (relative to mid, relative to immediate execution, mark-outs); treatment of incomplete windows; clustering of intervals by session; sensitivity to placement probability; the stale-information control. The results: 246 ES sessions of 2025, 9,592 windows, passive and aggressive matched to the fourth decimal at zero latency (+0.0955 vs +0.0952 ticks), passive degrading at 0.011 ticks/ms against 0.042 for aggressive, the 30-second control (3.9× slippage, participation to a third). What the evaluation establishes and what it does not: no market impact, one instrument, one year. **The general lesson**: a sophisticated predictive model is not necessarily a better execution algorithm than a simple rule that obtains good queue position; Shadow computes nothing, so it is the floor, and a placement model from Part II enters as one more actor that gates or skews the lights and must beat the floor out of sample. The worked example's add, shadowed.

## Sources

Sources: arXiv:2609.18019 (all); `light/SHADOW_ALGORITHM.md`; `arch_substack/draft_v2.md` §5; `~/Downloads/patents/shadow algo/`, `~/Downloads/follow order patent/`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
