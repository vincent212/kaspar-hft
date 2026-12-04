# Chapter 19. Design of a market maker on the actor library

> Status tag: [Reviewed, Designed]. Writer's file; the tag is not printed. Stub, not drafted.

## Brief

The chapter reviews the literature of market making and then designs a market maker on the actors of Chapter 14: the actors, their state, the messages they handle, the contracts on each handler, and the evaluation the design specifies. Appendix B records which of the components named here the repository contains.

**Adverse selection and inventory.** Earning the spread against adverse selection (Glosten and Milgrom 1985; Kyle 1985) and inventory (Ho and Stoll 1981). Menkveld's market maker.

**The control-theoretic literature.** Avellaneda and Stoikov (2008); Guéant, Lehalle and Fernandez-Tapia (2013); Guéant (2017); Cartea, Jaimungal and Ricci (2014) and Cartea, Jaimungal and Penalva (2015); Fodra and Labadie (2012); latency in the control problem; competition; robustness.

**The queue-based literature.** Guilbaud and Pham (2013); the queue-reactive environment; Lehalle and Mounjid (2017); Hawkes-flow market making.

**The reinforcement-learning literature.** Spooner et al. (2018); the 22-paper survey; Hawkes-driven environments; multi-level and non-stationary RL market makers; the deep Hawkes market maker. What every one of them assumed about fills.

**The inputs a market maker takes from Part II.** Skew from Chapter 4; fill probability and the value of queue position from Chapter 5; intensities and bursts from Chapter 6; the simulator-fitting warning from Chapter 8.

**Differences between a market maker and Shadow-PPOV.** Both quote passively; they solve different problems. Shadow follows displayed liquidity and inherits price, venue and lifecycle from a followed order; it has no view of its own and no two-sided inventory to manage. A market maker chooses its own quote prices from a reservation price and a skew, manages two-sided inventory, and must reprice when the book moves rather than when a followed order leaves. This is why `QuoteLight` is a second class and not a parameter of `light22`.

**The design of a model actor.** Written as a Chapter 28 artifact, one entry per actor. `MarketMaker`, one per instrument: state is inventory, reservation price, skew and per-side distance; handles `EndOfBurst` (recompute reservation price and skew; move the two targets in `PCoord`; set the per-side distance), `Fill` (update inventory; hedge through `Order` to `SOM` when a band is breached), `Timeout` (decay the skew). `QuoteLight`: quotes at a chosen distance from the inside, same `Order`/`Cancel`/`Fill` contract to `SOM`, same completion and over-hedge guards. Every order passes the `RiskGate` of Chapter 17. Contracts in Meyer's form; closure check over the graph.

**The evaluation protocol.** The same 246 ES sessions; P&L decomposed into spread earned and inventory lost (the Menkveld decomposition); against a fixed-spread quoter and against Shadow quoting both sides at zero skew; cancel latency as the exposure dial. The protocol is the deliverable.

## Sources

Sources: `sources/industry-and-market-making-literature.md`; Zenodo 24782532 §6.1.4, §7.3.4, §9.5, §11, §13; arXiv:2609.18019 §8–9; `light/SHADOW_ALGORITHM.md`.

## Sections

<!-- Draft the section list from the brief. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- -->
