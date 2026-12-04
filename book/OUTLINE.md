# High-Frequency Trading Systems: From Market Data to Live Order

*Subtitle: "Building a Trading System with the Open-Source Kaspar-HFT Repository". Alternatives with the same content: "A Working System, Built on the Open-Source Kaspar-HFT Code"; "Design, Measurement and Deployment with Kaspar-HFT". The subtitle must name the repository and say the book builds with it. The word "agents" stays out of the title, subtitle and part titles, where it would read as reinforcement-learning trading agents.*

Vincent Maciejewski (Mayeski), M2 Tech, Montreal

Revision 2, 2026-12-04: order-book models split into their own part; a chapter on who needs low-latency systems; a market-making design chapter; every model chapter ends by naming where the model is used.
Revision 2.1, 2026-12-04, after two external reviews: title fixed; preface with reading paths; the active-object calculus moved to an appendix; Chapters 28 and 29 reframed around constraints and verification; editorial notes on voice and terminology.
Revision 3, 2026-12-04, after a third review and the author's direction on hardware (a fourth review confirmed the structure; its three small notes are folded in): a status tag on every chapter; Chapter 7 split; new chapters on market-data integrity and recovery, on the order lifecycle and risk, and on measuring a hot path; Chapters 25 to 27 expanded to three chapters with a new chapter on inference on the hot path (the transformer latency tension); the recurring worked example; a frozen reference release; a word budget per part; FPGA deployment language corrected throughout.
Revision 4, 2026-12-04: the nine parts are dropped; the book is thirty chapters, and every reference to a part is now a range of chapters. The word budget is stated by group of chapters.


## The book in one paragraph

The book describes the architecture and implementation of a high-frequency trading system and the measurements on which its design decisions rest, with Kaspar-HFT as the reference implementation at the tag `book-1.0`. It gives the computational model, the actor framework with four adaptations for latency, and the rules for assigning actors to threads derived from a year of CME packet captures; the components of the market-data and order paths, the market-by-order book with queue-position fill inference, feed arbitration and recovery, the order lifecycle and venue sessions, and a risk layer as a design; the execution layer, Shadow-PPOV, with its measured cost on a year of ES in replay, and a market maker designed on the same actors; the assembled systems, a live CME trader, a replay simulator, a live Binance simulator and gateways generated from venue specifications; the extension of the actor model onto an FPGA as a placed-and-routed market-data handler, and the placement of order-book models against the inference-time bound the feed imposes; and the constraints and checks under which the system's code is generated. The order-book models enter as what the system is built to compute and as the source of two requirements on it, an order-level book and a bound on inference time. Who runs high-frequency trading systems, and what each requires of one, is stated first.

## Audience and prerequisites

Quantitative developers, systems engineers and graduate students who can read C++ and have met a limit order book. No prior exposure to the actor model, Hawkes processes, stochastic control or high-level synthesis is assumed; each is introduced where it is first needed. Every chapter that describes code points at the file in the repository at the reference release (see Production notes).

## Four claims the book defends

1. **Three types of traders need microsecond systems, and they need different things.** Market makers need fill probability, queue position and inventory control at the speed of the feed. Proprietary traders need the signal before the market has it. Execution desks need to minimise the cost of a large trade for a client, which is passive placement and participation, not speed for its own sake. The book serves all three and says which chapter serves whom, and the three recur in the architecture, the execution chapters, the case studies and the hardware chapters.
2. **The actor model is the right model of computation for an HFT system**, once synchronous delivery, actor groups, selectable mailboxes and a memory pool are added. The cost is nanoseconds; the gain is that topology, operating mode, venue, hardware target, model placement and implementation language become configuration.
3. **Threading and placement decisions are measured, not guessed.** The exchange's publisher period is the threshold; a stage below it never queues; a stage above it is cut at the boundary that shortens the slowest stage, or moved off the path, or moved to hardware. The rules come from data and are cross-validated on a live receiver, and they apply to a model as much as to a decoder.
4. **Replay, simulation on live data and live trading are one graph of actors with substituted edges.** Because the production actors run in the replay, parity between a backtest and a live run is a checkable property; because the replay places a simulated order in the recorded queue, its fills are those the market would have given; and the cost of a model-free passive execution method on a year of ES in that replay is the reference against which any predictive placement is evaluated.

## Status legend

Every chapter file carries one of four tags in its title, for the writer and the reviewer. The tags are not printed: a chapter that describes an architecture the repository does not contain, or a result whose conditions limit it, says so in a sentence of its first paragraph.

- **[Measured]** The chapter reports numbers from the papers or the repository, with the source and conditions stated.
- **[Implemented]** The code exists in the reference release and runs; the chapter describes it; numbers, where given, are the repository's own.
- **[Designed]** The chapter proposes an architecture on the actors the repository contains, written as a design artifact. Nothing in it is measured, and the chapter says so in its first paragraph.
- **[Reviewed]** The chapter reviews published work and states the strength of evidence for each claim, following the survey's evidence codes.

A chapter can carry two tags when its sections differ; the tag is then repeated per section.

## Preface

A short preface, before Chapter 1, with four reading paths keyed to the three types of traders of Chapter 1 and the two kinds of reader. Each path lists the chapters in order and names the chapters it skips and why. The preface also carries the status legend, the two conventions (every number cites its source and section; every term is defined at first appearance), and the recurring worked example's first statement.

- **The quant path.** Chapters 1, 2, 3, 4–8, 15, 18, 19, 20, 26, 27, 30. Reads Chapter 12 only for the six rules.
- **The systems path.** Chapters 1, 3, 9–17, 20, 21, 25, 26, 27, 29, 30. Reads Chapter 18 for the execution layer's actor structure and Chapter 5 for what queue position means to the book.
- **The execution-desk path.** Chapters 1, 2, 5, 15, 16, 17, 18, 20, 22, 23, 24, 30. The minimum needed to run Shadow-PPOV on a new venue and read its slippage report.
- **Builders of the system.** Everything, in order; Chapters 28 and 29 last.

## The recurring worked example

One event, followed through the book and made more exact at each return. A particular ES book state at a stated time in the 2025 corpus. Chapter 2 states the imbalance, the micro-price, a predicted move, a decision to rest a buy, the queue position obtained, the next market event, the fill or non-fill, and the P&L against the mid. Chapter 3 shows the packets that carried those events and their spacing. Chapter 4 recomputes the imbalance and micro-price from the levels. Chapter 5 gives the fill probability from the queue model and compares it with what happened. Chapter 12 shows the socket-to-decision time for that packet in each topology. Chapter 15 shows the simulator's fill inference on the same order. Chapter 18 shows what a shadow would have done at that add. Chapter 19 shows what the market maker of Chapter 19 would have quoted. Chapter 26 shows how late a 2 ms model's answer arrives relative to the fill. The example is one figure, redrawn per chapter.

## Structure

Preface, thirty chapters, seven appendices. Target length 160,000 to 175,000 words plus about ninety figures. The word budget per group of chapters is in Production notes and is binding on the drafting.

---

## Chapter 1. Introduction [Reviewed]

Seven sections. The task of a high-frequency trading system and the three constraints under which it is performed: the budget set by the interval between the exchange's packets, the exactness required of the reconstructed book, and the dependence of a resting order's value on its queue position. The three types of traders that operate such systems, the quantity each optimises, and what each requires of the system. The requirement common to the three, an order-level book, against the strategy interface in which they differ. Kaspar-HFT: the actor model, the three operating modes, the order-level reconstruction, the configurable topology, and the four studies that measure the system. The plan of the book, part by part, with the chapters named.

**Market makers.** Continuously quoting both sides to earn the spread against adverse selection and inventory risk. The largest share of HFT volume (63–72%) and of limit-order traffic (81–86%), with the highest order-to-trade ratios and the lowest latency (Hagströmer and Nordén 2013). Menkveld's (2013) case study: passive in about four of five trades, earning the spread, losing on inventory. Relative latency rank explains large differences in performance, and colocation upgrades change it (Baron, Brogaard, Hagströmer and Kirilenko 2019). What a market maker needs from the system: queue position, fill probability, a skew signal, inventory control, cancel latency, and a risk layer that cannot be bypassed.

**Proprietary traders.** Directional and arbitrage strategies that profit from the trading process. Latency arbitrage quantified: races about once a minute per FTSE 100 symbol, modal duration 5–10 µs, about 20% of volume, a 0.5 basis-point tax, about $5 billion a year in global equities (Aquilina, Budish and O'Neill 2022); the arms race as a prisoner's dilemma and the frequent-batch-auction proposal (Budish, Cramton and Shim 2015). HFTs trade in the direction of permanent price changes with their aggressive orders and are adversely selected on their passive ones (Brogaard, Hendershott and Riordan 2014). What a prop trader needs: tick-to-trade, the signal before the market, a model that fits the latency budget (Chapter 26), and a simulator that does not flatter the signal.

**Execution desks.** Brokers and asset managers executing large parent orders for hedge funds, pension funds and other institutional clients, judged on implementation shortfall (Perold 1988). Optimal scheduling (Almgren and Chriss 2001); measured costs an order of magnitude below the earlier literature on $1.7 trillion of live institutional trades (Frazzini, Israel and Moskowitz 2018); persistence of desk performance (Anand, Irvine, Puckett and Venkataraman 2012). Best-execution obligations, and the market in execution algorithms that brokers sell. What a desk needs: passive placement that captures the spread without forecasting, participation control, a cost benchmark, and connectivity to every venue the client trades on. Shadow-PPOV (Chapter 18) is written for the execution desk.

A closing figure gives, for each of the three, the chapters that serve it. All three require a market-by-order book in which an order holds a queue position (Chapter 15); they differ in the strategy interface each requires of the same order-management components (Chapter 20).

Sources: `sources/industry-and-market-making-literature.md`; Zenodo 24782532 §1.3, §13.1.

## Chapter 2. Evaluation of an order-book model [Reviewed]

The chain: book state, representation, prediction, decision, queue, execution, out-of-sample P&L, with latency acting between prediction and execution. The three problems (prediction, simulation, execution) and the three principles the book applies: the market is observed, not generated; complexity must earn its place by out-of-sample economic value; representations are compared before architectures. Signal value against execution value: the expected profit of a passive order is the probability of a fill times the expected profit given the fill, and a forecast is most confident exactly when a fill is most likely to be adverse. **The worked example, first statement**: one ES book state, an imbalance, a prediction, a resting buy, its queue position, the next event, the fill, the P&L. Why fill probability at a queue position is the question a trader asks. The reader's checklist for comparing two order-book studies. Position relative to the prior surveys.

Sources: Zenodo 24782532 (§1–3, §13.1, Chapters 14 to 17); `substack/lob_survey_review.md`.

## Chapter 3. Packets, transactions and queues in a CME market-data feed [Measured]

How a CME feed reaches a receiver. The two exchange timestamps and what each measures. Matching-engine bursts at sub-microsecond spacing; the publisher that emits at most one packet per period, about 7.5 µs on NQ; a burst arriving as a train of one-message packets one period apart. The Hawkes-clustered arrival process, its branching ratio, and why the mean gap says nothing about the load under which a tail forms. The burst-limit throughput theorem and the exact reduction of a tandem to one server, stated informally here and proved in Chapter 12. Cross-validation of the corpus against a live production receiver. **Stated as a property of this feed and this corpus**: the publisher period is a measured property of CME's MDP3 publisher on NQ in the year studied, not a law of matching engines; the chapter says what would have to be re-measured on another venue, and Chapter 16 says how. The worked example's packets.

Sources: arXiv:2609.32848 (§1, Chapters 4 to 8 §3–5, §7, Appendices A–B); `~/rules/design-principles-for-hft-systems.md`.

---

The survey is the source; the book is not the survey. Each chapter takes the models under the survey's questions (what the model reads, what it predicts, how it is fitted, what the evidence shows, what a trader does with it) but is organised around the **Where it is used** material: the chapter opens with the decision the model informs, reviews the model to the depth that decision needs, and closes by placing the model in execution (Chapter 18), market making (Chapter 19) and simulation (Chapters 15, 22, 23). Model cards from the survey appear as sidebars. Chapters 4 to 8 is budgeted at 26,000 words and the budget is binding.

## Chapter 4. Imbalance and the micro-price [Reviewed]

The decision: which side to lean on, and when to time a child order or skew a quote. Order-flow imbalance: the price change over an interval is roughly linear in the net change of the best queues, slope falling with depth (Cont, Kukanov and Stoikov 2014); depth-integrated imbalance raises out-of-sample R² from about 65% to about 84%. Queue imbalance and richer book features; the shape of the book; the micro-price. Order flow across instruments: nothing for the same-minute fit, help one minute ahead, decay within minutes; futures lead cash by milliseconds. Stylised facts a model should reproduce. The worked example's imbalance and micro-price recomputed from the levels.

**Where it is used.** Execution: timing and side; the Lehalle–Mounjid result that the imbalance edge of a resting order is eroded by latency. Market making: the skew of quotes. Simulation: imbalance as the state most simulators condition on.

Sources: Zenodo 24782532 §3–5; Lehalle and Mounjid (2017); literature file.

## Chapter 5. Queues and first passage [Reviewed]

The decision: whether a resting order will fill before the price moves, and what the fill means. The Cont–Stoikov–Talreja model and the three probabilities a trader needs; reduction to the two best queues; estimation; stylised facts; limitations and descendants. The Cont–de Larrard model. The queue-reactive model (Huang, Lehalle and Rosenbaum 2015) and its use as a simulator for mixed limit and market order tactics. The thin side breaks first; a fill and an adverse move are often the same event; a place at the front of the queue is worth an amount comparable to the spread on large-tick US stocks. The worked example's fill probability from the queue model against what happened.

**Where it is used.** Execution: these are the models a passive algorithm actually runs on. Market making: Guilbaud and Pham (2013), Fodra and Pham, the queue-reactive environment; residual queue position as an information variable. Simulation: queue-position fill inference in a replay simulator (Chapter 15) is the empirical counterpart of these models.

Sources: Zenodo 24782532 §6, §13.2–13.3; literature file.

## Chapter 6. Hawkes processes [Reviewed]

The decision: how much of the next second's flow is the market's reaction to itself, and what that does to arrival rates, fills and queues. Why Poisson order flow fails. One event type; the branching ratio; several types and the branching matrix. Connecting Hawkes models to the order-book models: intensities as the queue models' arrival rates; from events to prices; forecasting imbalance; execution and market making with exponential kernels and the Markov property; synthetic flow for testing and training; measuring the market by its branching ratio; what a Hawkes model does not answer. Fitting and findings: branching ratios on ES from about 0.7–0.8 to about 1, the background-rate confound, near-criticality. Extensions: state dependence, marks, regimes, kernels. Neural point processes, briefly; the rest in Chapter 8.

**Where it is used.** Execution: Alfonsi and Blanc (2016). Market making: Cartea, Jaimungal and Ricci (2014); Jusselin (2021); the state-dependent quote-placement problem; RL market makers with Hawkes memory. Simulation: Hawkes-driven simulators reproduce the clustering Poisson ones do not; Chapter 3's arrival process is the measured instance.

Sources: Zenodo 24782532 §7; arXiv:2609.32848 §3; literature file.

## Chapter 7. Deep networks and structural hybrids [Reviewed]

The decision: whether a learned representation of the book predicts direction better than the signal models, and at what cost in latency (deferred to Chapter 26). Meta-models: learning on top of the classical models; inputs matter more than learners; simple averages are hard to beat. Structural hybrids: the deep queue-reactive model; the state-dependent parallel neural Hawkes process. Deep learning for the book: the three input formats; the measured effect of the input choice (Lucchese, Pakkanen and Veraart 2024); DeepLOB and its family; Transformers did not beat them in independent comparisons; scores fall on new data; label construction, horizon and split decide reported accuracy; tokenisation, state-space models, LOBERT. The synthesis: discriminative deep models are learned analogues of the signal models, working on the same information as imbalance.

**Where it is used.** Execution and market making: as a skew or a gate, never as the fill model. Simulation: not at all; a discriminative model generates nothing. The chapter ends by stating each architecture's per-event inference cost as reported, as the hand-off to Chapter 26.

Sources: Zenodo 24782532 §8–10, Table 58; literature file.

## Chapter 8. Generative models and learned policies [Reviewed]

The decision: whether a model can answer the fill question directly, and whether a policy learned in a simulator survives the market. Generative mechanisms (neural point processes, the deep queue-reactive model, message generators, the neural Hawkes simulator for market making) as the deep counterparts of the queue and Hawkes models, and the only deep models that can state the chance that an order at this queue position fills within the next second. Reinforcement learning for execution and market making: state, action and reward in each; the 22-paper survey in which 9 trained on one replayed path and only 4 of 13 simulators were calibrated; the five problems specific to order books (replay cannot react, agents fit the simulator, fills are estimated, reward design, non-stationarity); recent multi-level and non-stationary RL market makers.

**Where it is used.** Execution: learned placement policies and the fill rule that decides their results. Market making: the RL market makers and what their environments assumed about queues. Simulation: generative models as simulators, and the warning that a policy is only as robust as the simulator is faithful.

Sources: Zenodo 24782532 §7.6, §9, §11–12, Table 50; literature file.

---

## Chapter 9. The actor model and the requirements of a trading system [Implemented]

Hewitt's model of 1973; the implementations (Erlang, Akka, CAF, Orleans) and what each binds into the receiver's type; the requirements of an HFT data path and where a mailbox-per-hop runtime fails them. The Kaspar framework: `Actor`, `Manager`, `Group`, `Timer`, the console pair, the registry, the system messages. One handler per message type; dispatch by integer id. The minimal actor.

Sources: arXiv:2609.21173 (§2–6, §8); `arch_substack/draft_v2.md` §2.1; `actors/cpp/CLAUDE_AGENT_GUIDE.md`; `ACTORS_INVENTORY.md`.

## Chapter 10. Synchronous delivery: `fast_send` [Implemented, Measured]

The primitive: the sender's thread takes the receiver's lock, runs the handler inline, returns the reply as a value. Receiver transparency. Cyclic-invocation detection. The family of delivery operations. The three properties, stated and argued informally, proved in Appendix G: isolation, determinism relative to replies, conditional liveness under fair scheduling. The one argument that belongs in the chapter: why send-then-wait cannot replicate `fast_send` when caller and callee share a thread. Soundness of a single global queue, and what it buys for deterministic replay. Mapping onto CPU threads, Rust, FPGAs and (proposed) GPUs. Kept short so a systems reader reaches Chapters 14 to 17 without a calculus in the way.

Sources: Zenodo 24572807; arXiv:2609.21173 (§7.1–7.4); `actors/cpp/CLAUDE_AGENT_GUIDE.md`; `actors/rust/README.md`.

## Chapter 11. Asynchronous delivery: groups, mailboxes, batching and memory pools [Implemented, Measured]

Actor groups: N actors, one thread, one mailbox; a round trip at about 90 ns against about 3.4 µs across threads. The mailbox: graceful degradation as the design goal; ring buffer with deque overflow; the ordering predicate; the `last` flag as batching under normal load and recovery under stress; the staleness responsibility split between queue, book and strategy. The mailbox family and the selection criteria; why Kaspar blocks by default; cache pollution and CAS storms; medians against tails. The memory pool: compile-time size deletes size classes, free-list search, splitting, coalescing and fragmentation; three tiers; cache-line alignment; LIFO; the `hasAllocated` asymmetry. Drain-side batching (1.63×) and the pool (2.46× combined; 13.6 M msg/s). The microbenchmark tables on the EPYC 9374F. The C++ and Rust ports and the bridge.

Sources: arXiv:2609.21173 (§7.5–7.7, §9); `sources/substack/high-performance-mailbox.md`; `sources/substack/custom-memory-allocator.md`; `~/update_kaspar/ARTICLE_lockfree_tradeoffs.md`; `~/data_between_threads/*.md`; `~/update_kaspar/ARTICLE_actor_systems_cpp_and_rust.md`, `ARTICLE_actors_cpp_rust_merged.md`; `tech_reports/articles/queue_types/*`; `actors/cpp/perf/*`.

## Chapter 12. Topology is a deployment decision [Measured]

A centrepiece chapter. The statement: actor-to-thread mapping and per-boundary delivery mode are properties of the deployment, not the code. The theory: burst-limit throughput, tandem-to-one-server reduction, single thread against tandem under Poisson and under Hawkes arrivals (p99.99 about 2× service at 16 µs, 4–5× at 32 µs). The six rules. **The numerical example**: a measured five-stage pipeline (socket read, decode, book update, strategy, order generation) with its service-time distributions from the repository's probe; then the same pipeline as one thread, as a tandem cut at each of the four boundaries, and with grouped actors; median, p99, p99.9 and throughput for each, from the measurement study's simulator driven by the recorded arrivals. The table is large and self-contained, with the rules restated beside it, so the reader applies the six rules to it without turning back and gets the paper's answer. The design flow: write actors, test by message, wire conveniently, measure, flip one boundary, keep it if the pair improves. Why frameworks that bind delivery mode into the receiver's type push operators to commit early. The worked example's packet timed through each topology.

Sources: arXiv:2609.32848 (Chapters 1 to 3 §2, Chapters 4 to 8 §4, §6, Chapters 9 to 13 §9–12, §13); `arch_substack/draft_v2.md` §3; arXiv:2609.21173 §10–11; `~/rules/design-principles-for-hft-systems.md`; `kaspr/perf/*`.

## Chapter 13. Measurement of a path through the system [Implemented, Measured]

The methodology the rest of the book relies on, stated once so a reader can apply it to their own system. The quantities: arrival process at the source and its first percentile as the period; service time per stage by number of events per arrival; hop cost of a boundary measured on empty mailboxes; queueing wait regressed on depth as a second estimate of service; cost per event within an arrival; end-to-end median, p99, p99.9 and maximum; decomposition of the tail into service, hop and wait. What to exclude: warm-up, recovery windows. Clocks: the cycle counter, the exchange timestamps, and what each pair can and cannot measure. The probe: timestamps in framework code, not in handlers; a trace identifier that follows causation; compiled out in production; its own cost measured and reported. The present single-path probe in `kaspr/perf` and what it produced (per-message and queue-length results). Operating-system effects: context switches, interrupts, NUMA placement, cache behaviour, allocation, and how each shows up in the tail. Spinning and pinning: measured with and without on the same tape. Reporting: the two tables, and why a median without a tail is not a result.

Sources: `substack/kaspar_design_audit_agent.md` §3–4; arXiv:2609.32848 §3, §7, §15; `kaspr/perf/README.md`, `RESULT_per_message.md`, `RESULT_qlen_vs_latency.md`; `tech_reports/articles/md_latency_article.md`; `actors/cpp/perf/*`.

---

## Chapter 14. The architecture of Kaspar-HFT [Implemented]

The map of the repository. One large diagram: ingestion, decoding, book construction, strategy, execution, order management, exchange connectivity, monitoring and recording, with every actor placed and every message named. The actor library by role. The ingest chain's two delivery modes by construction. Fan-out by subscription. The one shared-state defect, `QCoord` and `PCoord`, and its correction. Dynamic actors. What each of the three types of traders of Chapter 1 would add to or remove from this graph.

Sources: `arch_substack/draft_v2.md` §1, §4, §11; `ACTORS_INVENTORY.md`; `README.md`; `FILE_STRUCTURE.md`.

## Chapter 15. The order book and the queue [Implemented]

Market-by-order books: a FIFO of individual orders per price level. Queue position as a defined quantity, and the link to Chapter 5. Fill inference in simulation, with the worked example given room: the three cases, a simulated order arriving at a price, a real order trading at that price, and a real order behind the simulated order trading, and why only the third fills the simulated order. **What the simulator knows and what it infers**: known, every real order's position and every recorded execution; inferred, that the simulated order would have been ahead of the executed real order and that the aggressor would have continued into it; not modelled, the aggressor's reaction to the simulated order's presence. The latency model. Price-level feeds and `Mbp2Mbo`. The rules every handler must respect. Where Kaspar sits among replay simulators and why agent-based and generative simulators answer a different question. Market impact and what a replay can and cannot answer.

Sources: `frame_kaspr/src/OB_SIMULATION.md`; `arch_substack/draft_v2.md` §4, §9; `sim/BINANCE.md`; Zenodo 24782532 §13–15; `substack/kaspar_global_connectivity.md`.

## Chapter 16. Market-data integrity and recovery [Implemented]

A system that processes market data quickly but cannot recover from a missing message is not a trading system. The CME MDP3 path as the worked instance: two feeds (A and B), the `SocketReader` pair, `MsgBuf` as the merge point, arbitration and gap detection in `MessageProcessor`, `RecoveryProcessor`, the snapshot channel, and how a recovered book is timestamped before the live stream that follows it. Sequence numbers: what each counts (per channel, per instrument, per connection), and the venue differences the connectivity work catalogued. The rules the book enforces on every handler: recovery before live, reset before a second recovery, crossed-book checks on transaction time. Fault injection as the test: dropped, duplicated and reordered messages, restarts, joining mid-day; the recovered book must equal the uninterrupted book level by level and in queue order. Stale data: the mailbox's `last` flag and the strategy's clock check (Chapter 11) as the two halves of the answer. Recording and replay as the integrity check of last resort. What the FPGA handler changes and does not change about recovery (Chapter 25).

Sources: `arch_substack/draft_v2.md` §4, §8; `kaspr/README.md`; `mdp3/README.md`; `substack/kaspar_global_connectivity.md` (sequence rules, translation rules, fault injection); `sources/substack/high-performance-mailbox.md`; `mdp3_fpga/DESIGN.md`.

## Chapter 17. The order lifecycle, positions and risk [Implemented, Designed]

**The lifecycle [Implemented].** `SOM` and the venue order managers; the message set (`Order`, `Cancel` in; `Ack`, `Fill`, `Reject`, `CancAck`, `CancReject` out); client order identifiers unique for the day across restarts; every identifier an order has used; the state machine; partial fills and outstanding quantity. The races, each a scenario in the scripted session because an earlier venue produced it: a fill before its acknowledgement, a fill racing a cancel, a fill after the cancel was confirmed, a venue-initiated cancel, a replay of reports after reconnect, duplicate reports, reports for unknown orders. The iLink 3 and TT FIX sessions; sequence numbers and recovery on the order-entry side; drop copy and the idempotent trade ledger. Position: `PositionManager`, `AddToPos`, `PCoord`, and reconciliation between the internal position and the exchange's.

**Risk [Designed].** The controls a trading system requires: pre-trade order limits, position limits enforced outside the strategy, message-rate limits, self-trade prevention, a kill switch, behaviour on exchange disconnect and reconciliation alarms. The design, as a Chapter 28 artifact: a `RiskGate` actor between every order source and `SOM`, reached by `fast_send` so it costs nanoseconds, holding the limits and the kill state, rejecting rather than forwarding; a `Reconciler` actor fed by drop copy and `PositionManager`; the principle that a strategy cannot bypass the gate because the only path to `SOM` is through it. Contracts in Meyer's form. The distinction between strategy-level controls (guards in the lights) and system-level controls (the gate), and why the second must not be configurable by the first. How it would be tested: fault injection on the order path, as Chapter 16 does on the data path.

Sources: `substack/kaspar_global_connectivity.md` (order-entry requirements and test list); `arch_substack/draft_v2.md` §4, §10; `positionman/README.md`; `ilink/README.md`; `ttom/README.md`; `light/SHADOW_ALGORITHM.md` (guards, throttle); `STRATEGY_SIMULATOR_GUIDE.md`.

---

This part is where the models of Chapters 4 to 8 meet the system of Chapters 14 to 17. Chapter 18 is the execution algorithm the system ships, built for the execution-desk type of trader of Chapter 1, with a measured evaluation. Chapter 19 is a market maker the system does not ship, designed on paper from the literature of Chapters 4 to 8 on the same actors. Chapter 20 is the interface both use.

## Chapter 18. Model-free passive execution: Shadow-PPOV [Implemented, Measured]

Prior art: scheduled slicing, POV and its control loop, smart order routing, liquidity seeking, quote matching; optimal-execution theory; queue position and adverse selection; the patents. The method: on a qualifying third-party add, place at the same price and venue and bind by exchange identifier; rest just behind in FIFO; cancel on the followed order's delete; hold through a grace window of B end-of-burst events on a trade. Placement rate as a fixed probability or every N-th add over observed flow. Realisation as eight `light22` actors per instrument with the guards. **The evaluation, made independently reproducible**: parent-order and participation constraints; construction of the passive and aggressive arms in the same actor class; the three latency dials; fill inference (Chapter 15); the slippage definitions (relative to mid, relative to immediate execution, mark-outs); treatment of incomplete windows; clustering of intervals by session; sensitivity to placement probability; the stale-information control. The results: 246 ES sessions of 2025, 9,592 windows, passive and aggressive matched to the fourth decimal at zero latency (+0.0955 vs +0.0952 ticks), passive degrading at 0.011 ticks/ms against 0.042 for aggressive, the 30-second control (3.9× slippage, participation to a third). What the evaluation establishes and what it does not: no market impact, one instrument, one year. **Queue position against prediction**: a sophisticated predictive model is not necessarily a better execution algorithm than a simple rule that obtains good queue position; Shadow computes nothing, so it is the floor, and a placement model from Chapters 4 to 8 enters as one more actor that gates or skews the lights and must beat the floor out of sample. The worked example's add, shadowed.

Sources: arXiv:2609.18019 (all); `light/SHADOW_ALGORITHM.md`; `arch_substack/draft_v2.md` §5; `~/Downloads/patents/shadow algo/`, `~/Downloads/follow order patent/`.

## Chapter 19. Design of a market maker on the actor library [Reviewed, Designed]

The chapter reviews the literature of market making and then designs a market maker on the actors of Chapter 14: the actors, their state, the messages they handle, the contracts on each handler, and the evaluation the design specifies. Appendix B records which of the components named here the repository contains.

**Adverse selection and inventory.** Earning the spread against adverse selection (Glosten and Milgrom 1985; Kyle 1985) and inventory (Ho and Stoll 1981). Menkveld's market maker.

**The control-theoretic literature.** Avellaneda and Stoikov (2008); Guéant, Lehalle and Fernandez-Tapia (2013); Guéant (2017); Cartea, Jaimungal and Ricci (2014) and Cartea, Jaimungal and Penalva (2015); Fodra and Labadie (2012); latency in the control problem; competition; robustness.

**The queue-based literature.** Guilbaud and Pham (2013); the queue-reactive environment; Lehalle and Mounjid (2017); Hawkes-flow market making.

**The reinforcement-learning literature.** Spooner et al. (2018); the 22-paper survey; Hawkes-driven environments; multi-level and non-stationary RL market makers; the deep Hawkes market maker. What every one of them assumed about fills.

**The inputs a market maker takes from Chapters 4 to 8.** Skew from Chapter 4; fill probability and the value of queue position from Chapter 5; intensities and bursts from Chapter 6; the simulator-fitting warning from Chapter 8.

**Differences between a market maker and Shadow-PPOV.** Both quote passively; they solve different problems. Shadow follows displayed liquidity and inherits price, venue and lifecycle from a followed order; it has no view of its own and no two-sided inventory to manage. A market maker chooses its own quote prices from a reservation price and a skew, manages two-sided inventory, and must reprice when the book moves rather than when a followed order leaves. This is why `QuoteLight` is a second class and not a parameter of `light22`.

**The design of a model actor.** Written as a Chapter 28 artifact, one entry per actor. `MarketMaker`, one per instrument: state is inventory, reservation price, skew and per-side distance; handles `EndOfBurst` (recompute reservation price and skew; move the two targets in `PCoord`; set the per-side distance), `Fill` (update inventory; hedge through `Order` to `SOM` when a band is breached), `Timeout` (decay the skew). `QuoteLight`: quotes at a chosen distance from the inside, same `Order`/`Cancel`/`Fill` contract to `SOM`, same completion and over-hedge guards. Every order passes the `RiskGate` of Chapter 17. Contracts in Meyer's form; closure check over the graph.

**The evaluation protocol.** The same 246 ES sessions; P&L decomposed into spread earned and inventory lost (the Menkveld decomposition); against a fixed-spread quoter and against Shadow quoting both sides at zero skew; cancel latency as the exposure dial. The protocol is the deliverable.

Sources: `sources/industry-and-market-making-literature.md`; Zenodo 24782532 §6.1.4, §7.3.4, §9.5, §11, §13; arXiv:2609.18019 §8–9; `light/SHADOW_ALGORITHM.md`.

## Chapter 20. The strategy interface and the three operating modes [Implemented]

A strategy is one actor per instrument: in, `EndOfBurst`, `Fill`, `Timeout`; out, a change to the position target, or a direct `Order` to cross the spread; registration by `Subscribe` and `FillSub`. The twenty-line strategy. The same actor in Rust. What each of the three types of traders puts in this actor: a target and a participation rate (desk), two targets and a skew (market maker), a signal and a direct order (prop). A model from Chapters 4 to 8 as one more actor that reads the book and sends predictions to the strategy, by `send` or by `fast_send` according to Chapter 26. The three placements of the strategy. Operating modes as one graph with substituted edges; the two choices are orthogonal; the clock is a property of the data source. **Parity** as a checkable property, stated here and used again in Chapters 22 and 23: the same tape through replay and through live-simulation yields the same fills. The console and monitoring over ZMQ.

Sources: `arch_substack/draft_v2.md` §6–7; `STRATEGY_SIMULATOR_GUIDE.md`; `README.md`; `mq0/MQ0_CLIENT_GUIDE.md`; `actors/rust/interop/README.md`.

---

Every case-study chapter follows one template, so a reader can run it without reconstructing the author's environment: prerequisites; build at the reference release; configuration; execution; expected output, quoted; how to read the output; common failure modes.

## Chapter 21. The live CME trader [Implemented, Measured]

`kaspr::Kaspr`'s constructor in dependency order. The configuration block. The thread map read against Chapter 12: two asynchronous hops, everything between on the reader's thread. The tick-to-book study: 0.8–1.1 µs median socket-to-book on ES, NQ, ZN, with p99 and p99.9; the same path through a decoder thread at about 7 µs. iLink 3 and TT FIX sessions; what CME and TT certification covered. What the probe measured and what it could not see (the NIC, the kernel or Onload path, the wire).

Sources: `arch_substack/draft_v2.md` §8; arXiv:2609.21173 §10; `README.md`; `kaspr/perf/*`; `tech_reports/articles/md_latency_article.md`; `ilink/README.md`; `ttom/README.md`.

## Chapter 22. Replay of a week of ZN in the simulator [Implemented]

Template applied. Build, download a recording, extract the universe, run the week, read the slippage report. What a successful run prints. The deterministic sibling of the crypto simulator. How the Chapter 18 evaluation was run on this configuration. Parity check: the same day through replay twice. When it goes wrong.

Sources: `sim/README.md`; `README.md`; `arch_substack/draft_v2.md` §9; `frame_kaspr/include/frame/mda/act/BFA_USAGE.md`.

## Chapter 23. The live Binance simulator [Implemented]

Template applied. The claim: most backtests fill a limit order when the market touches its price, ignoring the queue, and the queue is where adverse selection comes from. `BnSimKaspr`: one `Group`, the feed actor outside it, console actors for a Python client over ZMQ. Orders from Python. Chunks and the ladder. Sync and reconnects for Binance, Coinbase and Hyperliquid as instances of Chapter 16. Market time as the exchange's event time. What the slippage probe reports.

Sources: `~/binance_sim_article/article_substack.md` (+ `images/`); `sim/BINANCE.md`; `sim/CRYPTO.md`; `arch_substack/draft_v2.md` §9.

## Chapter 24. Generated venue gateways [Implemented]

The chapter distinguishes four states of a generated handler in every table, generated, tested on sample data, blind-verified against an existing implementation, and certified by the venue, because generation is not verification. Appendix B records the state of each handler.

The cost of connectivity. The fixed contract. Five properties of the framework that remove classes of decisions from the generator. The nine-step skill. Field tables and generated decoders. Translating venue behaviour. Five verification methods. Accuracy of extraction. The order-manager scenarios of Chapter 17 as the test list. The skill as the record of everything that went wrong. The four conditions for certification. Why this matters to the execution desk of Chapter 1.

Sources: `substack/kaspar_global_connectivity.md`; `arch_substack/draft_v2.md` §10; `docs/CONNECTIVITY_EXAMPLES_PLAN.md`; the `global_connectivity` branch.

---

Hardware is where the second principle of Chapter 2 becomes arithmetic: model complexity raises inference latency, and inference latency lowers the value of the signal at execution. This part carries the actor model onto a card, then confronts the fact that the models the field is moving toward, transformers and their relatives, evaluate in milliseconds while the path they would sit on is measured in microseconds, and says what the options are and how to choose among them. Budgeted at 24,000 words.

## Chapter 25. Actors on an FPGA [Implemented, Measured]

The chapter gives the FPGA actor model, the PCIe transport and the MDP3 handler built on them, with the figures measured in RTL co-simulation, in synthesis and against CME's codec, and with the one figure that is an estimate marked as an estimate where it appears. Appendix B records the state of the data path.

The deferral at the hardware boundary. The FPGA model: an actor written in C++ as on the CPU and compiled by high-level synthesis; a process as a free-running `hls::task`; `send` as a write into a single-writer single-reader FIFO; `fast_send` as an inline call the build confines to a group; no pointers, so a reference is a port number plus an id; a pipelined process accepting one message per clock; a round trip in 5 cycles (20 ns at 250 MHz) in RTL co-simulation. The PCIe transport design: 64-byte envelopes; rings where each side writes across the bus and reads only its own memory; sequence number written last; the receiving CPU actor polling from its own mailbox. The MDP3 handler as the answer to rule 5: FeedRx, Igmp, SbeDecoder, Filter, Batcher on the card, FpgaFeed on the CPU; in a clock-by-clock model, work after a packet's last byte never above 8 clocks over 30,044,560 packets. iLink 3 order entry on the card, as a plan. **Measured figures**: placed and routed at 250 MHz under 1% of the XCUX35; decoder output matches CME's codec on 371 million lines; the same source runs in software against a soft card, in C simulation, synthesis and RTL co-simulation. **The unmeasured figure**: the MAC and PCIe DMA are not built, so no wire-to-book latency has been measured; the figure of about 1.5 µs is an estimate and is labelled as one wherever it appears. What the card changes about recovery (Chapter 16): nothing in the rules, everything in where the sequence check runs.

Sources: Zenodo 24573048; `mdp3_fpga/DESIGN.md`, `MDP3_PLAN.md`; `actors/fpga/*`; `docs/ILINK_FPGA_PLAN.md`; `~/fpga_actors_article/`, `~/fpga_cpu_article/`, `~/fpga-actors-articles/mdp3.md`; `arch_substack/draft_v2.md` §12.

## Chapter 26. Inference time and the placement of a model [Reviewed, Designed]

The chapter reviews the published inference times of order-book models and the methods by which they are reduced, and designs the placement of a model in the actor graph.

**Inference time against the publisher period.** Order-book modelling is moving from the signal models of Chapters 4–6 to machine learning models (Chapters 7 and 8), and those models are moving to attention. Published inference times of order-book models run from about 25 µs to about 23 ms: DeepLOB 0.25 ms (as published) to 1.31 ms on an RTX 3090; TLOB 2.24 ms on the GPU and 22.8 ms on a CPU at batch one; MLPLOB 2.1 ms on a CPU. The CME publisher period is 7.5 µs and the socket-to-book median about 1 µs. A 1 ms model on the path of every message is more than a hundred publisher periods; in a train of 100 packets the last waits about 98 ms, and if service exceeds the mean gap the queue grows without bound. **The three costs of a slow model**: missed signals (with a 2 ms half-life, 97% of value remains after 100 µs, 18% after 5 ms); orders picked off while the model is still evaluating, which is adverse selection caused by the system's own latency, and the reading of the Shadow latency curve as evidence; message queues that grow. **Why attention and recurrence are slow per event**: sequential dependence in recurrent layers; attention's quadratic cost in the window; memory-bound execution at batch one; kernel-launch and PCIe overheads of 3–10 µs that exceed the compute. The audited numbers that bound what is possible: STAC-T0 at about 24–29 ns, STAC-T1 tick-to-trade at 115 ns to 0.61 µs with trivial logic, STAC-ML LSTMs at about 2–5 µs on FPGAs and 4.7 µs at p99 on a GH200 with a sliding window. Determinism as a risk-control property: a model that is profitable at its mean latency can lose at its p99.

**Placements of a model and the cost of each.**
1. *Take the model off the path.* The model is an actor beside the hot path, reached by asynchronous `send`; it publishes a slowly varying state (a skew, a regime, a gate) that the strategy reads at its last value; staleness is tracked by the message timestamp and the mailbox's `last` flag (Chapter 11). The hot path never waits. This is where every model slower than the period belongs by default, and the chapter says what a model must look like for this to be enough (a horizon well above its latency).
2. *Shrink the model.* Quantisation to 8-bit and below (INT8 1D-CNN on FI-2010 at 57 µs on a Kintex FPGA; ternary-weight transformers with linear attention; high-granularity quantisation reaching sub-microsecond on physics triggers); pruning (a speech LSTM compressed twentyfold with negligible loss); distillation of a transformer into a small MLP, CNN or tree model that fits the path. The evidence from Chapter 7 that inputs matter more than architecture and that transformers did not beat DeepLOB in independent comparisons is the argument that the distilled model loses little.
3. *Compute incrementally.* Sliding-window reuse (the STAC Tacana suite) so that each event costs one step, not a window; state-space models (Mamba) as the recurrent form with constant per-event cost, and the FPGA state-space direction forecaster reported at 247 µs end to end; linear attention. The actor model's `EndOfBurst` cadence is the natural step.
4. *Move the model to hardware.* FPGA inference flows (hls4ml with multi-head and linear attention: a transformer under 2 µs on a VU13P; sub-microsecond transformers for jet tagging at O(100 ns) with high-granularity quantisation and distributed arithmetic; FINN and the QONNX interchange); the capacity bound of programmable logic; inference on the network card (a 1,000-tree model at 1.55 µs on a SmartNIC); accelerators between FPGA and GPU (LightTrader's FPGA-plus-AI-processor design, reported 7–14× over FPGA and GPU baselines on CME data; d-Matrix Corsair; Positron Atlas). What is and is not published: no measured FPGA implementation of DeepLOB, TransLOB or TLOB; the attention accelerators outside finance run at 0.6–0.94 ms per layer on data-centre FPGAs. The model as an FPGA actor in the Chapter 25 framework: a process per layer, `send` between them, the book's events as input lines, a prediction line out across the ring.
5. *Cascade.* A cheap model on the path (imbalance, a tree) gates whether the expensive model's last output is used, or whether an order is sent at all; the expensive model runs beside the path.
6. *Precompute.* Large language models and large transformers never on the path: offline, for features, regimes, strategy search and code (the author's position in the LATSS and "Why LLMs can't trade" posts); their output enters as parameters, not as per-event inference.

**The design of a model actor.** A `ModelActor` contract: in, `EndOfBurst` (or a batch of them); out, `Prediction` with a timestamp and a horizon; placement by configuration among the three positions the actor model offers (inline by `fast_send` when under the period; beside the path by `send` to its own thread or group; on the card as an FPGA actor), chosen by the measured service time against the measured period, exactly as Chapter 12 chooses a decoder's placement. The specification card for a model, which Chapter 27 turns into the decision procedure: predictive horizon, signal half-life, inference latency at batch one with its p99, feature-update latency, data freshness, jitter, resource cost, and incremental out-of-sample value over the model-free floor of Chapter 18. The worked example's event with a 2 ms model's answer arriving after the fill.

**Placement for the market maker, the proprietary trader and the execution desk.** The market maker's skew must be on the path or incremental. The prop trader's signal is the one case where hardware inference may pay, and the chapter says what evidence would show it. The execution desk's participation model runs beside the path, and Shadow needs none.

Sources: Zenodo 24782532 §16 (all subsections, Tables 58–60); arXiv:2609.32848 (publisher period, queueing tail); arXiv:2609.18019 §9 (latency curve); `sources/inference-hardware-literature.md`; Substack "Why LLMs Can't Trade" and "LLM-Assisted Trading Strategy Search (LATSS)" (author's copies to locate).

## Chapter 27. The model specification: latency budgets and placement [Reviewed]

The decision procedure, as arithmetic. Signal half-life against inference latency: the fraction of value remaining at the decision. The period against service time: whether the model may sit on the path at all (Chapter 12's rules applied to a model). The specification card from Chapter 26 filled in for each family of Chapters 4 to 8: imbalance and micro-price (nanoseconds, on the path), queue models (microseconds, on the path), Hawkes intensities (incremental, on the path), tree models (microseconds on a card, tens on a CPU), small CNNs (tens of microseconds on a card), LSTMs (single-digit microseconds audited on FPGAs), DeepLOB-class and transformers (hundreds of microseconds to milliseconds; beside the path, distilled, or on hardware with unmeasured trading results). Hardware cannot extend a signal's lifetime: a faster evaluation recovers value only up to what the half-life allows. Which of the three types of traders can afford which row. What a reader measures on their own system before placing a model, with Chapter 13's method.

Sources: Zenodo 24782532 §13.4, §16.12–16.13, Tables 58–60; `substack/lob_survey_review.md`.

---

The framing is structural, not tool-specific. Coding tools change every few months; the claim does not: generated code is safe in a low-latency system only when the architecture closes the paths a generator could take, and the checks that replace human reading of the code are mechanical. The actor model, typed messages, closure-checked designs, contracts compiled into handlers, and probes that attach to the framework are those constraints and checks. Current tools appear only in the prior-art and worked-example sections.

## Chapter 28. Designing systems for generated code [Reviewed, Implemented]

The author's phrase "Don't vibe code. Vibe architect and design." stands as the chapter's epigraph.

The traditional lifecycle models and what they assumed about the people performing the phases. What changes when the phases are performed by a generator: context must be written down; cost moves from writing to designing and verifying; the unit of work shrinks to the component. Context against constraints, and why more context can make a wrong implementation more likely. The actor model as the set of constraints; enforce every constraint at the earliest level that can. What a design looks like; closure checking; three levels of correctness. The lifecycle: design, fan out, fan in, measure. The roles (design, contract, implementation, review, test, integration, coverage, performance) and the operator, stated by inputs, outputs and forbidden changes.

**The place of human review.** The claim is not that no one needs to understand a system whose code was generated. It is that line-by-line human review of generated implementation is not a scalable primary correctness mechanism, and that the design gate, the contracts, the tests written from the design, the integration run and the performance measurement answer, separately and mechanically, the questions a reading of the code answered at once. The chapter then says how review works in this lifecycle: what the operator reads (the design, the reports, the acceptance run); what the review role checks against (written rules external to both generator and reviewer); what happens when the mechanical checks are insufficient (a defect that passed every check, or a rule nobody has written, is read by a person, and the remedy is a new rule or test so that case is never read again); and where the residue of human judgment remains (the design, where an error is expensive, and acceptance, where the intent is the only reference). The FORTRAN precedent, with its limits. Prior art and the comparison table. What is still open. The worked examples: Chapter 19's design artifact, Chapter 17's risk design, and Chapter 24's run of the per-actor lifecycle on nineteen venues.

Sources: `substack/agentic_sdlc.md`; `substack/agentic_sdlc_outline.md`; `substack/agentic_sdlc_literature.md`; `~/update_kaspar/ARTICLE_ai_rust.md`; figures in `figures/sdlc/`.

## Chapter 29. Design of an agent that measures and optimises a path [Designed]

Chapter 28 is the methodology; this chapter applies it to one task. The path as the unit of work; four paths through the production system. The generic probe (Chapter 13's method made attachable to any path). The seven criteria, each a comparison between measured quantities. The ten things the framework lacks. The procedure: declare, inventory, probe, measure, compare, propose, trial, report. The proposal forms. Limitations. The chapter is a design; Appendix B records which of the ten framework changes the repository contains.

Sources: `substack/kaspar_design_audit_agent.md`; figures in `figures/design-audit/`; `kaspr/perf/README.md`.

---

## Chapter 30. Open problems [Reviewed]

A research and engineering agenda, not a summary. From the survey: execution-aware objectives in place of direction labels; queue position as a first-class state variable; no published comparison of replay simulators against live fills; machine learning models on near-critical, long-memory flow; a structural hybrid evaluated on price direction; marked against unmarked Hawkes out of sample. From inference: no measured FPGA implementation of an order-book transformer; no published trading result for any accelerated deep model; whether distillation preserves the little a transformer adds. From market making: no published market maker evaluated on a queue-position replay of a full year; the evaluation protocol of Chapter 19. From the system: the `QCoord`/`PCoord` correction; the risk layer of Chapter 17; the Ethernet MAC and PCIe DMA of the card; certification of the generated venues; the design role that does not yet exist; the skill as a maintained process document; independence of review. Market impact and the single-instrument corpus in the execution study.

Sources: Zenodo 24782532 Chapters 14 to 17, §16.9; arXiv:2609.18019 §9, §12; arXiv:2609.32848 §14; Zenodo 24573048 status; `substack/agentic_sdlc.md` §11; `arch_substack/draft_v2.md` §4, §12.

---

## Appendices

- **A. The repository.** The clone, the build, the test suite, the schema step, the simulator quickstart, the configurations with which the systems of Chapters 21 to 24 are run, and the release on which the commands were run. From `README.md`, `actors/cpp/BUILD.md`, `mk_kaspr/*`.
- **B. What the repository implements.** One table: for each component the book treats, whether the repository contains it, and for each design the book gives, that the repository does not. The certification state of the venue handlers and the state of the FPGA data path belong here. This is the only place in the book where implementation status is stated, and the only page revised when the repository changes.
- **C. The actor inventory.** From `ACTORS_INVENTORY.md`, `interface/README.md`.
- **D. The message catalogue.** From `actors/cpp/include/actors/msg/README.md` and the frame headers.
- **E. The venue contract and the field-table format.** From the `build-feed-handler` skill's reference documents.
- **F. Notation and glossary.** Publisher period, transaction, burst, end-of-burst, L3/MBO/MBP, hop, stage, service time, branching ratio, implementation shortfall, reservation price, skew, inventory penalty, half-life, batch one, quantisation.
- **G. The formal semantics of `fast_send`.** The active-object calculus extension and the proofs, from Zenodo 24572807. Referenced from Chapter 10.
- **Bibliography.** The seven primary publications, the Substack posts, the market-making and industry literature, the inference and hardware literature, and the literature cited by the survey and the SDLC article.

## Figures

About ninety. Already drawn: eleven architecture figures (`figures/arch/`), seven SDLC figures, seven design-audit figures, six connectivity figures plus four tables, the Binance and FPGA article images, the FPGA paper's figures, the measurement study's 36 figures and 31 tables (select about ten), the execution paper's six figures, the survey's figures, model cards and hardware tables (select about twenty for Chapters 4 to 27). To draw: the three-types of traders map (Ch. 1); the recurring worked example in its first form (Ch. 2) and its redrawings; the publisher-period timeline (Ch. 3); the single-thread-versus-tandem schematic and the numerical-example table (Ch. 12); the probe record and the two tables (Ch. 13); the full-repository map (Ch. 14); the fill-inference worked example and the known/inferred/not-modelled diagram (Ch. 15); the A/B/recovery path (Ch. 16); the order state machine and the `RiskGate` design (Ch. 17); the market-maker design (Ch. 19); the inference-latency ladder against the period and the half-life curve, and the three placements of a `ModelActor` (Ch. 26); the specification card as a filled table (Ch. 27).

## Next steps, in order

1. Done 2026-12-04: author name decided; `book-1.0` tagged on `main` at `ea7355fb` and pushed.
2. Draft the preface, Chapter 1 and the first form of the recurring worked example figure; they fix the voice and the through-line.
3. Pull the full texts still listed in `SOURCES.md` and complete the open citations.
4. Draft the centrepiece chapters next (12, 15, 18, 21, 26), then the rest in order.
5. Hold the per-part word budgets and the status tags through the first full draft; run the voice and terminology passes after it.

## Production notes

- **Reference release, tagged.** `book-1.0` is an annotated tag on `main` at commit `ea7355fb` (the 2026-11-30 merge of PR #229), pushed to origin on 2026-12-04. Every code reference, path, number and command in the book is to that tag. No book branch: fixes the text needs go to `main` by pull request like any other change, and when enough have landed the book re-tags (`book-1.1`, and so on) and every reference is re-checked against the new tag. Example configurations and the runnable experiments of Chapters 21 to 24 live under a `book/` directory on `main`, added by PR. The current tag is recorded in Appendix A and in `sources/kaspar-hft-docs/COMMIT.txt`.
- **Word budget**, binding on the drafting, by group of chapters:

  | Chapters | Subject | Words |
  |---|---|---|
  | 1–3 | introduction, the evaluation criterion, the feed | 13,000 |
  | 4–8 | order-book models | 26,000 |
  | 9–13 | the actor model and the measurement of latency | 28,000 |
  | 14–17 | the market-data and order paths | 24,000 |
  | 18–20 | execution and market making | 21,000 |
  | 21–24 | the assembled systems | 20,000 |
  | 25–27 | hardware acceleration | 24,000 |
  | 28–29 | generated code | 12,000 |
  | 30 | open problems | 3,000 |
  | A–G | appendices | 10,000 |
  | | ceiling | 181,000 |
  | | target | 165,000 |

  Chapters 12, 15, 18, 21 and 26 take the most room within their groups; Chapter 30 the least. The group of Chapters 4 to 8 may not exceed its budget to admit more of the survey.
- **Status tags.** Every chapter file carries its tag from the legend, for the writer and the reviewer; the tags are not printed. The copy-edit checks that no number appears in a section tagged [Designed], and that no sentence of the body states whether something is implemented, built, shipped or certified, which Appendix B alone does.
- **Voice.** The sources are papers, Substack essays and README guides. One editorial pass after the draft, chapter by chapter, for a single voice: declarative, no second person outside the case studies, no rhetorical questions, no marketing. The Substack essays (Chapters 11, 23, 25) need the most work; the papers (Chapters 3, 10, 12, 18) the least.
- **Terminology and ownership.** Every term is defined at first appearance in the book. `TERMS.md` holds the ledger: term, chapter of first use, owning chapter for each repeated fact, one-line definition, glossary entry. Each fact is stated in full once, in its owning chapter, and referred to by chapter number elsewhere.
- **Measured numbers.** Every number cites the paper, section and table or the repository file it comes from, and the conditions (host, batch size, data) where they bear on the comparison. The `[VERIFY]` items in `arch_substack/draft_v2.md` carry over.
- **Author name, decided.** Cover and title page: **Vincent Maciejewski (Mayeski)**. The parenthesis is the pronunciation for English-speaking readers, and the front matter carries one line: "Maciejewski is pronounced *mah-cheh-YEF-skee*; the author writes as Vincent Mayeski on Substack and in the repository licence." The bibliography uses Maciejewski, matching arXiv and Zenodo; the bio states both forms.
- Out of scope, from the local folders: the equity-valuation article, the gold/bitcoin sentiment note, and the Poland piece.
Revision 4, 2026-12-04: the nine parts are dropped; the book is thirty chapters, and every reference to a part is now a range of chapters. The word budget is stated by group of chapters.
