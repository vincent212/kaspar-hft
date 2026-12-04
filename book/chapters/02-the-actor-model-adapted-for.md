# Chapter 2. The actor model adapted for high-frequency trading

## Brief

The origins of the model and the implementations of it, with what each binds into the type of a receiver. The case for actors in this application and its cost. The requirements an HFT data path places on a runtime. The four adaptations: synchronous delivery, with receiver transparency and the detection of cyclic invocation; actor groups; selectable mailbox queues; the per-type memory pool. A representative architecture built on them. The microbenchmarks, and the selection of a mailbox. The socket-to-book study on live CME data: the setup, the per-message model, the distribution and its tail, latency against queue occupancy, the cost of a hand-off, and the limits of the measurement. The duality that makes one group serve both production and simulation. The limitations the paper states.

## Source

arXiv:2609.21173, 34 pages.

<!-- length: 17,000 words. Supplemented by the five short articles on the mailbox, the allocator, lock-free queues, sharding and batching, and by `actors/cpp/CLAUDE_AGENT_GUIDE.md` and `tech_reports/articles/queue_types/ -->

## Sections

<!-- draft the section list from the source's own table of contents -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
