# Where each source's own sections go

Built from the sources' own tables of contents, not from a plan imposed on them. The spine is the architecture article, which is the author's organisation of the system; the four papers supply the mechanisms and the measurements; the survey supplies what the system must provide to a model, in one chapter rather than five.

## The architecture article, `arch_substack/draft_v2.md`

| Its section | Chapter |
|---|---|
| 1. Introduction | 1 |
| 2.1 Primitives | 4 |
| 2.2 Adaptations for low latency | 5, 6 |
| 3.1–3.2 Topology as a deployment decision; receiver transparency | 5, 7 |
| 3.3–3.4 Rules applied at deployment; design flow | 7 |
| 4. The actor library | 9 |
| 5.1–5.2 The execution layer: algorithm, realisation as actors | 14 |
| 5.3 Evaluation | 15 |
| 6. The strategy interface | 13 |
| 7. Operating modes | 13 |
| 8. Assembly I: the live CME trader | 18 |
| 9. Assembly II: the live crypto simulator | 20 |
| 10. Assembly III: a venue gateway from its specification | 21 |
| 11. Dynamic actors | 9 |
| 12. Assembly IV: actors on the FPGA | 22, 23 |
| 13. Summary | 1, 25 |

## The actor-framework paper, arXiv:2609.21173

| Its section | Chapter |
|---|---|
| 2. Origins and history of the actor model | 3 |
| 3. A survey of actor-model implementations | 3 |
| 4. Why actors: the design case and its cost | 3 |
| 6. Requirements of an HFT data path | 3 |
| 7.1 Synchronous delivery | 4 |
| 7.2 Receiver transparency | 4 |
| 7.3 Cyclic-invocation detection | 4 |
| 7.4 A family of delivery operations | 4 |
| 7.5 Actor groups | 5 |
| 7.6 Selectable mailbox queues | 5 |
| 7.7 Memory pool | 5 |
| 8. A representative architecture with fast_send | 9 |
| 9.1 Microbenchmarks | 5 |
| 9.2 Mailbox queue types and their selection | 5 |
| 10.1–10.8 Tick-to-book case study: setup, per-message model, distribution and tail, latency against queue occupancy, per-hop cost and hand-off, limits | 8, 18 |
| 11. Production and simulation: a duality of the group | 13 |
| 12. Discussion and limitations | 8, 25 |

## The measurement study, arXiv:2609.32848

| Its section | Chapter |
|---|---|
| 1. Introduction; single thread against tandem; prior recommendations | 2, 7 |
| 2. Analytical framework: burst-limit throughput, tandem reduction | 7 |
| 3. Experiment setup: corpus, Hawkes clustering, simulator | 2 |
| 4. Empirical results: tails, grouping, the design equation | 7 |
| 5. Feed analysis: timestamps, transactions, publisher queue | 2 |
| 6. Validation of the framework against simulation | 7 |
| 7. Cross-validation against a live receiver | 2, 8 |
| 9. The reference implementation | 9 |
| 10. Setting send mode at stage boundaries | 7 |
| 11. Pre-spinning and pre-warming | 7 |
| 12–13. Recommendations; design implications | 7 |

## The formal-semantics paper, Zenodo 24572807

Its whole content is the calculus, the three properties and the mapping onto substrates: Chapter 4 states the properties and their consequences; Appendix C carries the calculus and the proofs.

## The execution paper, arXiv:2609.18019

| Its section | Chapter |
|---|---|
| 2. Prior art: scheduled slicing, POV, routing, liquidity seeking, quote matching | 14 |
| 3. Related literature | 14 |
| 4. Prior patents | 14 |
| 6.1–6.7 The method: message model, shadowing by identifier, placement rate, quantity, retained information, cancel mirroring, venue selection | 14 |
| 7.1–7.3 Reference implementation: simulation facilities, passive and aggressive arms | 14, 15 |
| 8.1–8.6 Evaluation: design, measurements, results, latency, the stale-information control, threats | 15 |
| 9. Participation rate and parent-order size | 15 |
| 10. A benchmark for passive placement | 15, 16 |

## The FPGA paper, Zenodo 24573048

| Its section | Chapter |
|---|---|
| 2. FPGAs and high-level synthesis | 22 |
| 4. Motivation for actors on the card | 22 |
| 5. Requirements of a hybrid data path | 22 |
| 6.1–6.7 Adapting the actor model: free-running tasks, static wiring, FIFO delivery, groups and fast_send, actors on raw streams, pipelining, the common message format | 22 |
| 7.1–7.11 CPU–FPGA communication: PCIe, links, addressing, representation, windows and lanes, the end-to-end path, the lane mailbox, receiver transparency across the link, non-blocking communication, placement of the boundary, testing | 22 |
| 8. Verification from C++ models to RTL | 22 |
| 9. Performance of the framework on the card | 22 |
| 10. The CME MDP3 handler | 23 |

## The survey, Zenodo 24782532

The survey's subject is the literature of models, simulators and hardware, which is not the subject of this book. It enters in three places and nowhere else.

| Its material | Chapter |
|---|---|
| §13.2–13.3 Queue position, fill probability, adverse selection conditional on the fill | 10, as the reason the book is reconstructed order by order |
| §14.1–14.2 Touch-fill backtests against queue-exact replay; the comparison of simulators | 10, 19 |
| §4–11 The models themselves, compressed: what each reads, what it predicts, and what the system must provide it | 16 |
| §15.6 Adding a model to the system as an actor | 16 |
| §16 Inference time, the hardware classes and the audited benchmarks | 24 |
| §1.4, §13.1 Signal value against execution value | 16, in two paragraphs, as the criterion a model is judged by |
| §1.5–1.6, §2 Three problems, three principles, the comparison checklist | not used as chapters; the comparison conditions appear in 16 where a published figure is cited |

## The Substack articles

| Article | Chapter |
|---|---|
| Design principles for HFT systems | 2, 7 |
| The mailbox; the memory allocator; lock-free is not free; message batching; medians lie, tails kill | 5 |
| Low-latency actor systems in C++ and Rust; the benchmarks and the bridge | 5 |
| From C++ actors to FPGA circuits; CPU and FPGA actors across PCIe; removing latency tails with FPGAs | 22, 23 |
| Build a live trading simulator for Binance | 20 |
| Global connectivity: agent-generated gateways | 21 |
| Don't vibe code. Vibe architect and design. | 26 |
| An agent that optimises latency on any path | 27 |
| If a machine is going to write the code, make it Rust | 26 |
| LATSS, and the strategy-search use of a language model | 24 |

## The repository

Read throughout. The documents that are chapter-grade on their own: `frame_kaspr/src/OB_SIMULATION.md` (10), `mdp3_fpga/DESIGN.md` (23), `sim/README.md` (19), `STRATEGY_SIMULATOR_GUIDE.md` (13), `actors/cpp/CLAUDE_AGENT_GUIDE.md` (4, 5), `kaspr/perf/*` (8), `ACTORS_INVENTORY.md` (9), `light/SHADOW_ALGORITHM.md` (14), `sim/BINANCE.md` and `sim/CRYPTO.md` (20), `ilink/README.md` and `ttom/README.md` (12).

## The design of a second system with agents (added 2027-01-01)

`~/stock_screaner/docs/articles/part1-designing-with-agents.md` (10,007 words) and `part2-it-started-like-this.md` (7,281 words), with `SERIES_OUTLINE.md`, the diagrams under `~/stock_screaner/docs/diagrams/`, and the records the process produced in that repository: the numbered decisions, the agents' readings, the per-run reports, and the tables of loop and agent runs. All of it is Chapter 9.

The two articles are the case that Chapter 8 leaves open. In the venue work a handler's design was fixed by the framework and only the venue-specific code was generated; in this one the design itself was produced by agents from a dictated specification, which is the step the earlier case did not test.


## Literature for Chapters 6 and 7 (`sources/papers/lit/`)

Fetched 2027-01-01, open-access versions, each verified by its first page. arXiv ids: 1105.3115 Guéant–Lehalle–Fernandez-Tapia; 1605.01862 Guéant 2017; 1206.4810 Fodra–Labadie; 1806.05849 Gao–Wang; 1106.5040 Guilbaud–Pham; 1312.0563 Huang–Lehalle–Rosenbaum; 1806.05101 Lu–Abergel; 1610.00261 Lehalle–Mounjid 2017; 1803.05690 Lehalle–Mounjid–Rosenbaum 2018; 2307.15599 Pulido et al. 2023; 1804.04216 Spooner et al.; 2003.05958 Jusselin; 2109.15110 Kumar; 2207.09951 Gašperov–Kostanjčar 2022; 2502.17417 Lalor–Swishchuk; 2608.18195 Cheridito–Weiss; 2509.12456; 2407.17393 Boyce–Herdegen–Sánchez-Betancourt; 2508.16588 Wang et al.; 2106.06974 Guéant et al.; 2305.15821; 2609.22785; 2610.16524 Acero et al. (this is the survey's 'Acero et al. 2026'). Non-arXiv: avellaneda_stoikov_2008 (Quantitative Finance version), almgren_chriss_2001 (Journal of Risk preprint), gasperov_2021_survey (MDPI). Not obtained: Obizhaeva–Wang 2013 (SSRN refused the download), Gatheral 2010, Bertsimas–Lo 1998, Perold 1988, Cartea–Jaimungal–Ricci 2014, Cartea–Jaimungal 2015, Kissell 2013, Chávez Casillas and Gan 2026, Albers et al.; these are cited from their published versions and their equations are not reproduced until a copy is in hand.
- `sources/papers/lob_survey_notes.md`: working notes on the survey (facts by survey section) from which Chapter 5 was compressed.
- `sources/papers/mm_notes.md` — fact notes on the 24 market-making papers of Chapter 6 (model, results, numbers, data, system requirements, stated limitations), by paper.
