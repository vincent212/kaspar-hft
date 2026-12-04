# High-Frequency Trading Systems: From Market Data to Live Order

*Subtitle: Building a Trading System with the Open-Source Kaspar-HFT Repository.*

Vincent Maciejewski (Mayeski), M2 Tech, Montreal

Revision 6, 2026-12-04. The chapters are the sources. Each article that has no paper behind it is a chapter; each paper supplies the chapters whose subject it treats in depth; the repository is read throughout. There is no preface: the introduction states the scope, names the repository and outlines the book.

## Scope

This book is about implementing high-frequency trading systems and their architecture. <!-- author's statement, 2026-12-04 --> Kaspar-HFT is the reference implementation.

## Chapters

**1. Introduction** What such a system does and the constraints under which it does it. The three types of traders that operate one and what each requires. Kaspar-HFT and the studies that measure it. The outline of the book.
*Sources: `arch_substack/draft_v2.md` §1, §13; the papers' abstracts; `sources/industry-and-market-making-literature.md`.*

**2. The market-data feed and the budget it sets** The two exchange timestamps; the transactions of the matching engine and their spacing; the publisher and its period; the trains of packets a dense arrival sequence produces; the clustering of arrivals and what the mean interval does not describe; the cross-validation against a live receiver.
*Sources: arXiv:2609.32848 §1, §3, §5, §7, Appendices A–B; `~/rules/design-principles-for-hft-systems.md`.*

**3. The actor model and the requirements of an HFT data path** Hewitt's model; the implementations and what each binds into the type of a receiver; the case for actors in this application and its cost; the requirements of the data path, and where a mailbox at every boundary fails them.
*Sources: arXiv:2609.21173 §2–6; `arch_substack/draft_v2.md` §2.1; `actors/README.md`.*

**4. Synchronous delivery** The primitive; receiver transparency; detection of cyclic invocation; the family of delivery operations; the three properties proved of the extended model, with the calculus in Appendix B; why a send followed by a wait is a different operation when caller and callee share a thread.
*Sources: arXiv:2609.21173 §7.1–7.4; Zenodo 24572807; `actors/cpp/CLAUDE_AGENT_GUIDE.md`.*

**5. Mailboxes, groups and memory** Actor groups and the cost of a round trip within one against one across cores. The mailbox: the ring buffer with an ordered overflow, the flag that reports an empty queue, the five implementations and the conditions for each, why the default blocks, and what contention does to a lock-free queue. Batching on the drain side. The memory pool: what a compile-time size removes from an allocator, the three tiers, and the asymmetry between a thread that allocates and one that frees. The microbenchmarks.
*Sources: arXiv:2609.21173 §7.5–7.7, §9; `sources/substack/high-performance-mailbox.md`; `sources/substack/custom-memory-allocator.md`; `~/update_kaspar/ARTICLE_lockfree_tradeoffs.md`; `~/data_between_threads/batching-article.md`, `microsecond-tails-article.md`, `jitter-article.md`; `tech_reports/articles/queue_types/*`.*

**6. Topology and the rules that set it** Why the assignment of actors to threads and the delivery mode at each boundary cannot be deduced from the source. The burst-limit result and the reduction of a tandem to one server. Single thread against tandem under the measured arrivals. The six rules, each with its measurement. Where a stage is cut, where a stateless stage is pooled, and what a cut costs when it does not shorten the slowest stage. Pre-spinning and pre-warming. The procedure that applies the rules.
*Sources: arXiv:2609.32848 §2, §4, §6, §10–13; `arch_substack/draft_v2.md` §3; `~/rules/design-principles-for-hft-systems.md`.*

**7. Measuring a path** The quantities and how each is computed; the probe, attached to the framework and not to any actor, with a trace identifier that follows causation; what the clocks can measure. The tick-to-book study as the worked instance. What the measurement must become to serve any path, the criteria that compare the quantities, and the forms a proposed change takes.
*Sources: arXiv:2609.21173 §10; `substack/kaspar_design_audit_agent.md`; `kaspr/perf/*`.*

**8. Kaspar-HFT architecture and agentic software engineering** The architecture: actors throughout, the framework, the four adaptations, the deferral of the topology decision, the actor library, the execution layer and the strategy, the three operating modes. The systems assembled from it: the live CME trader, replay, the live simulator on cryptocurrency data. Agentic software engineering: generation at the design stage, context against constraints, the actor model as the constraints, what a design is, the lifecycle and the roles. The case: venue connectivity for nineteen venues. What is unresolved in both.
*Sources: `CHAPTER_PROPOSAL.md`, which gives the five sections and their twenty-four subsections, from `arch_substack/draft_v2.md`, `substack/agentic_sdlc.md`, `substack/kaspar_global_connectivity.md` and `binance_sim_article/article_substack.md`, with the repository documents named per section.*

**9. The order book and the execution of a simulated order** The book as a queue of individual orders at each price. The three cases in which a simulated order is executed, and why only one of them is an execution. What the simulator knows, infers and does not model. The delay model. Feeds that publish totals, and the division of a level into orders of fixed size. The invariants a handler must preserve. Why a backtest that executes an order when the price reaches its level reports what the market would not have given.
*Sources: `frame_kaspr/src/OB_SIMULATION.md`; Zenodo 24782532 §13.2–13.3, §14.1–14.2; `arch_substack/draft_v2.md` §4; `sim/BINANCE.md`.*

**10. Passive execution without a model** The methods in use and the prior patents. The method: on a qualifying addition by another participant, place at that price and venue, bind by the venue's identifier, cancel when the followed order leaves, hold through a grace interval when it is executed. The placement rate, the quantity, the information retained. Its realisation as actors and the guards the implementation adds.
*Sources: arXiv:2609.18019 §2–4, §6, §7; `light/SHADOW_ALGORITHM.md`; `arch_substack/draft_v2.md` §5.1–5.2; `~/Downloads/patents/`.*

**11. What the execution layer costs: a year of ES** The design of the evaluation; the results at zero delay and the agreement between the two arms; the mark-outs; the sensitivity to delay and the difference in the two rates; the control on information thirty seconds old; participation and parent-order size; what the evaluation establishes and what it does not.
*Sources: arXiv:2609.18019 §8–10; `arch_substack/draft_v2.md` §5.3; `sim/README.md`.*

**12. Order-book models and what the system must provide them** The models, by what each reads and what it produces: imbalance and the micro-price; the queue and first-passage models; the self-exciting point processes; the discriminative networks; the generative models. For each, what the system must supply: the representation, the state carried between events, and the time available. The criterion by which any is judged, and the floor set by Chapter 10. How a model enters the system as one more actor. The conditions under which two published figures may be compared.
*Sources: Zenodo 24782532 §4–11, §13.1, §15.6, §2.4; `substack/lob_survey_review.md`.*

**13. Actors on an FPGA** High-level synthesis and what it compiles. The requirements of a hybrid data path. The model on the card: processes as free-running tasks, wiring without stored pointers, delivery through hardware queues, groups and inline calls, actors on raw streams, pipelining, one message format for both sides. Communication across PCIe: the rings, the addressing, the transport, the path end to end, the mailbox that polls without a routing thread, receiver transparency across the link, and where the boundary is placed. Verification from a C++ model to register-transfer level. The measured performance on the card.
*Sources: Zenodo 24573048 §2, §4–9; `actors/fpga/*`; `~/fpga_actors_article/article_substack.md`; `~/fpga_cpu_article/article_substack.md`.*

**14. The market-data handler on the card** The tail of the software handler and its cause. The five actors on the card and the one on the host. Decoding as bytes arrive, the filter, and the packing of events into lines. The clock-by-clock model and what it measured. The agreement with the venue's own codec. The synthesis result. What is not built, and what the estimate rests on.
*Sources: Zenodo 24573048 §10; `mdp3_fpga/DESIGN.md`, `MDP3_PLAN.md`; `~/fpga-actors-articles/mdp3.md`.*

**15. Inference time and where a model can run** The published inference times and their relation to the period of Chapter 2. The three costs of a model that is too slow. Why recurrence and attention are expensive per event. The audited benchmarks. The placements of a model, with what each costs. The specification a model must satisfy to occupy a given position.
*Sources: Zenodo 24782532 §16; `sources/inference-hardware-literature.md`; arXiv:2609.32848 for the period; arXiv:2609.18019 §9 for the cost of delay.*

**16. Strategy search with a language model** A language model off the hot path: what it is given, what it returns, and how the result is scored. The adjustment for the breadth of the search. What the method produced and what it did not.
*Sources: `sources/papers/latss.pdf`; `sources/substack/latss.md`.*

**17. Open problems** What the measurements do not settle, what the designs leave unbuilt, and what the literature of Chapter 12 leaves open.
*Sources: the chapters' open items; Zenodo 24782532 §18; arXiv:2609.18019 §8.6, §11; arXiv:2609.32848 §14; Zenodo 24573048 §11.*

## Appendices

- **A. The repository.** The clone, the build, the test suite, and the configurations with which the systems of Chapter 8 are run.
- **B. The formal semantics of synchronous delivery.** The calculus, the three properties and their proofs.
- **C. What the repository implements.** One table: for each component the book describes, whether the repository contains it; for each design, that it does not. The only page that states implementation status.
- **D. The actor inventory and the message catalogue.**
- **E. The venue contract and the field-table format.**
- **F. Notation and glossary.**

## Word budget

| Chapters | Words |
|---|---|
| 1–2 | 9,000 |
| 3–5 | 18,000 |
| 6–7 | 14,000 |
| 8 | 14,000 |
| 9–12 | 26,000 |
| 13–15 | 20,000 |
| 16–17 | 7,000 |
| A–F | 10,000 |
| target | 118,000 |

## Production notes

- **Register and rules.** `STYLE.md` and `REVIEW.md`.
- **Ledgers.** `NUMBERS.csv`, `TERMS.md`, and a sentence ledger per chapter.
- **The repository.** Code references are checked against a fixed tag, which is named only in Appendix A.
- **Author name.** Cover and title page: Vincent Maciejewski (Mayeski).
- **Superseded.** Earlier revisions and the chapters written under them are in `superseded/`.
