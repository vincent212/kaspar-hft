# High-Frequency Trading Systems: From Market Data to Live Order

*Subtitle: Building a Trading System with the Open-Source Kaspar-HFT Repository.*

Vincent Maciejewski (Mayeski), M2 Tech, Montreal

Revision 5, 2026-12-04. Rebuilt from the sources. The four earlier revisions took their structure from the survey of order-book models, which is the one source whose subject is not this system, and produced a book that opened with two chapters of review before anything was built. The structure below is taken from the sources' own tables of contents, with the architecture article as the spine, and `SOURCE_MAP.md` records where every section of every source lands. `STYLE.md`, `REVIEW.md` and the ledgers are unchanged; they are the writing standard, not the structure.

## Scope

This book is about implementing high-frequency trading systems and their architecture. <!-- author's statement, 2026-12-04 --> Kaspar-HFT is the reference implementation.

## How the structure follows from the sources

The architecture article states the system in thirteen sections: the framework, the design principle that topology is deferred, the actor library, the execution layer, the strategy interface, the operating modes, and four assemblies of the same actors. Those thirteen sections are the order in which the system is built, and they are the order of this book. The four papers supply what the article compresses: the actor paper the framework and its measurement, the measurement study the arrival process and the threading rules, the execution paper the algorithm and its year of evaluation, the FPGA paper the extension to a card. The survey supplies one chapter, on what a model requires of the system, and one on inference time. The two articles on development with generated code close the book, because they describe how the system was built rather than what it does.

## Chapters

**1. Introduction.** What such a system does and the three constraints under which it does it: the budget set by the interval between the exchange's packets, the exactness required of a reconstructed book, and the dependence of a resting order's value on its queue position. The three types of traders that operate these systems and what each requires. Kaspar-HFT: the actor model, the three operating modes, the order-level reconstruction, the configurable topology, and the figures of the four studies that measure it. The plan of the book.
*Sources: `arch_substack/draft_v2.md` §1, §13; the four papers' abstracts; `sources/industry-and-market-making-literature.md`; Zenodo 24782532 §13.1.*
*Drafted.*

**2. The market-data feed and the budget it sets.** How a CME feed reaches a receiver: the two exchange timestamps, the transactions of the matching engine and their sub-microsecond spacing, the publisher and its period, and the trains of packets a burst produces. The arrival process: clustering, the branching ratio, and why the mean interval between packets describes no load under which a queue forms. What the period implies for every stage downstream, and the cross-validation of the corpus against a live receiver.
*Sources: arXiv:2609.32848 §1, §3, §5, §7, Appendices A–B; `~/rules/design-principles-for-hft-systems.md`.*

**3. Actors, and the requirements of an HFT data path.** The model of Hewitt, Bishop and Steiger; the implementations and what each binds into the type of a receiver; the case for actors in this application and its cost; the requirements an HFT data path places on a runtime, and where a mailbox at every boundary fails them.
*Sources: arXiv:2609.21173 §2–6; `arch_substack/draft_v2.md` §2.1.*

**4. Synchronous delivery.** The primitive: the sender's thread takes the receiver's lock, executes the handler inline and takes the reply as a value. Receiver transparency, and what it permits that a typed asynchronous interface does not. Detection of cyclic invocation. The family of delivery operations. The three properties proved of the extended model, isolation, determinism relative to replies and conditional liveness, with the calculus in Appendix C. Why a send followed by a wait is not the same operation when caller and callee share a thread.
*Sources: arXiv:2609.21173 §7.1–7.4; Zenodo 24572807; `actors/cpp/CLAUDE_AGENT_GUIDE.md`.*

**5. Groups, mailboxes and memory.** Actor groups: many actors on one thread behind one mailbox, and the measured cost of a round trip within a group against one across cores. The mailbox: the ring buffer with an overflow that preserves order, the flag that reports an empty queue and what an actor does with it, and the five implementations with the conditions under which each is chosen. The memory pool: what a compile-time size removes from an allocator, the three tiers, and the asymmetry between a thread that allocates and a thread that frees. The microbenchmarks, and the C++ and Rust implementations.
*Sources: arXiv:2609.21173 §7.5–7.7, §9; `sources/substack/high-performance-mailbox.md`; `sources/substack/custom-memory-allocator.md`; `~/update_kaspar/ARTICLE_lockfree_tradeoffs.md`; `~/data_between_threads/*.md`; `~/update_kaspar/ARTICLE_actor_systems_cpp_and_rust.md`, `ARTICLE_actors_cpp_rust_merged.md`; `tech_reports/articles/queue_types/*`.*

**6. Topology as a deployment decision.** The statement: the assignment of actors to threads and the delivery mode at each boundary are properties of the deployment and are not deducible from the source. What makes the deferral possible, and why a framework that binds the mode into the receiver's type forecloses it.
*Sources: `arch_substack/draft_v2.md` §3.1–3.2; arXiv:2609.21173 §7.2.*

**7. The rules that set the topology, and the procedure that applies them.** The theory: the burst-limit throughput result and the reduction of a tandem to one server. Single thread against tandem under the measured arrivals, and the tails each produces. The six rules, each with the measurement that establishes it. Where a stage is cut, where a stateless stage is pooled instead, and what a cut costs when it does not shorten the slowest stage. Pre-spinning and pre-warming, and why they are not applied by default. The procedure: write the actors, test by message, wire them conveniently, measure, change one boundary, keep the change if the pair improves.
*Sources: arXiv:2609.32848 §2, §4, §6, §10–13; `arch_substack/draft_v2.md` §3.3–3.4; `~/rules/design-principles-for-hft-systems.md`.*

**8. Measuring a path.** The method, stated once for the rest of the book. The quantities: the arrival process at the source, the service time of each stage, the cost of a boundary measured on an empty mailbox, the wait regressed on depth, the cost per event within an arrival, the end-to-end distribution, and the decomposition of its tail. The probe: timestamps in framework code, a trace identifier that follows causation, no cost when compiled out. What the clocks can and cannot measure. The tick-to-book study as the worked instance: the setup, the per-message model of a floor plus serialisation, the distribution and its tail, latency against queue occupancy, and the limits of the measurement.
*Sources: arXiv:2609.21173 §10; `substack/kaspar_design_audit_agent.md` §3–4; `kaspr/perf/*`; `tech_reports/articles/md_latency_article.md`.*

**9. The actor library.** The actors the system is assembled from, by role: ingest, books, execution, sessions, services. The two delivery modes the ingest chain fixes by construction. Fan-out by subscription, so that a producer has no compile-time knowledge of its consumers. The two coordination objects that are not actors, and why that is a defect rather than an optimisation. Actors created at run time, for instrument universes that cannot be enumerated in configuration.
*Sources: `arch_substack/draft_v2.md` §4, §11; `ACTORS_INVENTORY.md`; `interface/README.md`; arXiv:2609.21173 §8; arXiv:2609.32848 §9.*

**10. The order book and the queue.** The book as a queue of individual orders at each price, and what that representation permits that a book of totals does not. The execution of a simulated order: the three cases, and why only one of them is an execution. What the simulator knows, what it infers, and what it does not model. The delay model: an order enters the book at the time it would have arrived. Feeds that publish totals, and the division of each price into orders of fixed size that lets one book serve both kinds of feed. The invariants a handler must preserve. Why a backtest that executes an order when the price reaches its level reports a result the market would not have given.
*Sources: `frame_kaspr/src/OB_SIMULATION.md`; `arch_substack/draft_v2.md` §4; Zenodo 24782532 §13.2–13.3, §14.1; `sim/BINANCE.md`.*

**11. Market data in: readers, arbitration, decode and recovery.** The ingest chain of the CME handler, actor by actor. Two feeds and their arbitration. Detection of a gap, and recovery from the retransmission and snapshot services. How a recovered book is timestamped so that recovered and live records interleave correctly. What a sequence number counts, and how that differs between venues. Fault injection as the test: dropped, duplicated and reordered messages, a restart, and a join in the middle of a session.
*Sources: `arch_substack/draft_v2.md` §4, §8; `kaspr/README.md`; `mdp3/README.md`; `substack/kaspar_global_connectivity.md`; `sources/substack/high-performance-mailbox.md`.*

**12. Orders out: the order manager, the sessions, positions and risk.** The order manager and the message set it exchanges with a venue handler. Client order identifiers that remain unique across a restart. The state machine of an order, and the races that a venue produces: an execution before its acknowledgement, an execution against a cancellation, a replay of reports after a reconnection. The iLink 3 and FIX sessions. Positions, and their reconciliation against the venue's record. A design for the risk controls that a strategy must not be able to circumvent.
*Sources: `substack/kaspar_global_connectivity.md`; `arch_substack/draft_v2.md` §4; `ilink/README.md`; `ttom/README.md`; `positionman/README.md`; `light/SHADOW_ALGORITHM.md`.*

**13. The strategy interface and the operating modes.** What a strategy is: one actor, its inputs, its output, and its registration. The minimal strategy, and the same strategy in Rust. What each of the three types of traders sends. The three modes as one graph with substituted actors at its two edges, the orthogonality of the two choices, and the clock as a property of the data source. Determinism in replay, and the duality of the group that produces it. The console through which a running system is inspected.
*Sources: `arch_substack/draft_v2.md` §6, §7; arXiv:2609.21173 §11; `STRATEGY_SIMULATOR_GUIDE.md`; `mq0/MQ0_CLIENT_GUIDE.md`; `actors/rust/interop/README.md`.*

**14. Passive execution without a model.** What an execution algorithm is asked to do, and the methods in use: scheduled slicing, percentage of volume and its control loop, routing, liquidity seeking, quote matching. The prior patents. The method: on a qualifying addition by another participant, place at that price and venue, bind the two orders by the venue's identifier, and cancel when the followed order leaves, with a grace interval when it is executed rather than cancelled. The placement rate, the quantity, and what information the method retains. Its realisation as actors, and the guards the implementation adds.
*Sources: arXiv:2609.18019 §2–4, §6, §7.1–7.3; `light/SHADOW_ALGORITHM.md`; `arch_substack/draft_v2.md` §5.1–5.2; `~/Downloads/patents/`.*

**15. What the execution layer costs: a year of ES.** The design of the evaluation: the corpus, the windows, the two arms in one actor class, the three delays as independent parameters, and the definitions of the cost. The results at zero delay, and the agreement between the passive and the aggressive arm. The mark-outs. The sensitivity to delay, and the difference in the two rates. The control that runs the same method on information thirty seconds old. Participation and the size of the parent order. What the evaluation establishes and what it does not.
*Sources: arXiv:2609.18019 §8–10; `arch_substack/draft_v2.md` §5.3; `sim/README.md`.*

**16. What a model requires of the system.** The models the literature offers, stated by what each reads from the book and what it produces: order-flow and queue imbalance and the micro-price; the queue and first-passage models, which give the probability that a resting order is executed; the self-exciting point processes; the discriminative networks; and the generative models, which are the only learned models that answer the question a passive order asks. For each, what the system must provide: the representation, the state it must carry between events, and the time it has. The criterion by which any of them is judged, which is the profit of the order conditional on the execution, and the floor set by Chapter 14. How a model enters the system, as one more actor that reads the book and publishes a prediction. The conditions under which two published figures may be compared.
*Sources: Zenodo 24782532 §4–11, §13.1, §15.6, §2.4; `substack/lob_survey_review.md`.*

**17. Market making on the same actors.** What a market maker is exposed to, and the three literatures that solve its problem: the control-theoretic, the queue-based and the reinforcement-learning. What each requires of a system, and what it assumes about executions. A design on the actors of Chapter 9: the quoting actor, its state, the messages it handles, the second light class that quotes at a chosen distance, and the contracts on each handler. Its difference from the method of Chapter 14. The evaluation the design specifies.
*Sources: `sources/industry-and-market-making-literature.md`; Zenodo 24782532 §6.1.4, §7.3.4, §9.5, §11; arXiv:2609.18019 §8 for the form of the evaluation; `light/SHADOW_ALGORITHM.md`.*

**18. The live CME trader.** The process, actor by actor, in the order in which it is constructed. The configuration that selects the channels. The thread map read against the rules of Chapter 7, with the measurement that set each boundary. The measured socket-to-book distribution, and the same path with the decode moved to a second thread. The sessions, and what certification covered. What the measurement does not include.
*Sources: `arch_substack/draft_v2.md` §8; arXiv:2609.21173 §10; `kaspr/src/kaspr.cpp`; `README.md`; `kaspr/perf/*`.*

**19. Replay: a week of ZN.** The procedure: build, obtain a recording, extract the instruments, run the week, read the report. What a correct run prints. The same actors with a reader of recorded data in place of the feed, and time taken from the file. Determinism, and the check that a day replayed twice gives the same executions. The failures a reader will meet.
*Sources: `sim/README.md`; `README.md`; `frame_kaspr/include/frame/mda/act/BFA_USAGE.md`; Zenodo 24782532 §14.2 for the comparison with other replay tools.*

**20. The live crypto simulator.** The process: one group holding the timer, the book, the execution layer, the order manager and the probe, with the feed actor outside it on its own thread, and the console actors that serve a client in Python. The three exchanges and the procedure each requires to maintain a local book. The division of a price level into orders of fixed size. Market time taken from the exchange's event time. What the probe reports.
*Sources: `~/binance_sim_article/article_substack.md`; `sim/BINANCE.md`; `sim/CRYPTO.md`; `arch_substack/draft_v2.md` §9.*

**21. Venue gateways generated from a specification.** What connecting a venue requires: three pieces of software per venue, written against specifications in four forms. The contract each must meet, which the rest of the system fixes. The five properties of the framework that remove classes of decision from the generator. The procedure, in nine steps. Field tables, and the errors their compiler catches. The translation of venue behaviour into the system's events. The five methods by which the output was checked, including three blind builds. What was produced, and the four states a handler passes through.
*Sources: `substack/kaspar_global_connectivity.md`; `arch_substack/draft_v2.md` §10; `docs/CONNECTIVITY_EXAMPLES_PLAN.md`.*

**22. Actors on an FPGA.** High-level synthesis, and what it compiles. Why the card is the answer to the one rule of Chapter 7 that a thread cannot satisfy. The requirements of a hybrid data path. The model on the card: processes as free-running tasks, wiring without stored pointers, delivery through hardware queues, groups and inline calls, actors on raw streams, pipelining, and one message format for both sides. Communication across PCIe: the rings, the addressing, the transport, the end-to-end path, the mailbox that polls without a routing thread, receiver transparency across the link, and where the boundary is placed. Verification from a C++ model to register-transfer level. The measured performance of the framework on the card.
*Sources: Zenodo 24573048 §2, §4–9; `actors/fpga/*`; `~/fpga_actors_article/`; `~/fpga_cpu_article/`.*

**23. The market-data handler on the card.** The tail of the software handler, and its cause. The five actors on the card and the one on the host. Decoding as bytes arrive. The filter, the packing of events into lines, and the three events a line carries. The clock-by-clock model and what it measured. The agreement of the decoder with the venue's own codec. The synthesis result. What is not built, and what the estimate of the wire-to-book latency rests on.
*Sources: Zenodo 24573048 §10; `mdp3_fpga/DESIGN.md`, `MDP3_PLAN.md`; `~/fpga-actors-articles/mdp3.md`; `docs/ILINK_FPGA_PLAN.md`.*

**24. Inference time and where a model can run.** The published inference times of order-book models, and their relation to the period of Chapter 2. The three costs of a model that is too slow. Why recurrence and attention are expensive per event. The audited benchmarks that bound what is achievable. The six placements of a model, with what each costs and what it gives up: off the path, reduced, computed incrementally, on hardware, cascaded, or precomputed. The specification a model must satisfy to occupy a given position, and which of the models of Chapter 16 satisfies it.
*Sources: Zenodo 24782532 §16; `sources/inference-hardware-literature.md`; arXiv:2609.32848 for the period; arXiv:2609.18019 §9 for the cost of delay; `sources/papers/latss.pdf`.*

**25. Constraints and verification when the code is generated.** What a generator of code requires beyond context, which is constraint. Why the actor model supplies it, and the level at which each constraint is enforced. What a design is, written in the framework's vocabulary, and how it is checked for completeness before anything is built. The lifecycle: one design, then one component at a time, then integration, then measurement. The roles, by what each receives, produces and may not change. Why a line-by-line reading of generated code is not the mechanism that establishes correctness, and what replaces it. The worked instances: the nineteen venues of Chapter 21 and the design of Chapter 17.
*Sources: `substack/agentic_sdlc.md`; `substack/agentic_sdlc_literature.md`; `~/update_kaspar/ARTICLE_ai_rust.md`.*

**26. An agent that measures a path and proposes a topology.** The path as the unit of work, and the four paths through the running system. What the probe of Chapter 8 must become to serve any path. The quantities, the seven criteria that compare them, and the verdict each returns. What the framework lacks. The procedure, and the forms a proposal takes. The limits of the method.
*Sources: `substack/kaspar_design_audit_agent.md`; `kaspr/perf/README.md`.*

**27. Open problems.** What the measurements do not settle, what the designs leave unbuilt, and what the literature of Chapter 16 leaves open.
*Sources: the preceding chapters' open items; Zenodo 24782532 §18; arXiv:2609.18019 §8.6, §11; arXiv:2609.32848 §14; Zenodo 24573048 §11.*

## Appendices

- **A. The repository.** The clone, the build, the test suite, the schema step, and the configurations with which the systems of Chapters 18 to 21 are run.
- **B. What the repository implements.** One table: for each component the book describes, whether the repository contains it; for each design, that it does not. The state of the generated handlers and of the card's data path. The only page in the book that states implementation status.
- **C. The formal semantics of synchronous delivery.** The calculus, the three properties and their proofs.
- **D. The actor inventory.**
- **E. The message catalogue.**
- **F. The venue contract and the field-table format.**
- **G. Notation and glossary.**

## Word budget

| Chapters | Subject | Words |
|---|---|---|
| 1–2 | introduction and the feed | 9,000 |
| 3–5 | the actor model and its adaptations | 18,000 |
| 6–8 | topology and measurement | 17,000 |
| 9–13 | the components and the interface | 27,000 |
| 14–17 | execution, models and market making | 24,000 |
| 18–21 | the assembled systems | 22,000 |
| 22–24 | hardware and inference | 20,000 |
| 25–26 | generated code | 12,000 |
| 27 | open problems | 3,000 |
| A–G | appendices | 10,000 |
| | target | 162,000 |

Chapters 7, 10, 15 and 18 take the most room. Chapter 16 may not exceed 7,000 words: it states what a model requires of the system, and the survey remains the place to read about the models themselves.

## Figures

The eleven figures of the architecture article carry over with their Graphviz sources. The measurement study's figures serve Chapters 2 and 7, the actor paper's Chapters 5 and 8, the execution paper's Chapter 15, the FPGA paper's Chapters 22 and 23, the connectivity article's Chapter 21, and the two development articles' Chapters 25 and 26. To draw: the three types of traders of Chapter 1, the ingest chain of Chapter 11, the order state machine and the risk design of Chapter 12, and the six placements of a model in Chapter 24.

## Production notes

- **Register and rules.** `STYLE.md` and `REVIEW.md`, unchanged by this revision.
- **The repository.** Code references are checked against the tag `book-1.0`, which is named only in Appendix A.
- **Ledgers.** `NUMBERS.csv` for every number, `TERMS.md` for every term of the book, a sentence ledger per chapter.
- **Author name.** Cover and title page: Vincent Maciejewski (Mayeski).
- **Superseded.** Revision 4 and the two chapters written under it are in `superseded/`. Chapter 1 as drafted survives this revision; the chapter that was numbered 2 does not, and its material is divided between Chapters 10 and 16.
