# High-Frequency Trading Systems: From Market Data to Live Order

*Subtitle: Building a Trading System with the Open-Source Kaspar-HFT Repository.*

Vincent Maciejewski (Mayeski), M2 Tech, Montreal

Revision 7, 2026-12-04. One chapter per source, and Chapter 1 carries the outline of the book. The publications are chapters; the articles are the eighth; the design of a second system with agents is the ninth; the strategy-search paper is the tenth. Each chapter's sections are the source's own, and the repository is read in every chapter that describes code.

## Scope

This book is about implementing high-frequency trading systems and their architecture. <!-- author's statement, 2026-12-04 --> Kaspar-HFT is the reference implementation.

## Chapters

### 1. The system

*Source: the repository, `github.com/vincent212/kaspar-hft`, and its seventy-five documents, with the abstracts of the six publications for the closing section.*

The scope of the book, the repository it is the companion to, and the reader it assumes. The outline of the book: what each of the nine chapters that follow contains and which publication it comes from, so that a reader can take any one of them on its own. Then the subject of this chapter, which is the system as it is built and run. The three operating modes and what is substituted between them. The components, by directory: the actor framework, the market-data handlers, the order books, the execution layer, the order managers and venue sessions, the position manager, the trade database, the console and monitoring, the simulator. How it is built and tested. The configuration: the universe file, the channel selection, the instrument parameters. A session run end to end, with the commands and the output. What is certified, what is on a development branch, and what is a design.

The outline of the book closes the chapter: Chapter 2, the actor framework and the measurement of its latency, from the paper on adapting the model to this application; Chapter 3, the same framework on a field-programmable gate array and the market-data handler built there; Chapter 4, the formal semantics of the synchronous primitive the two preceding chapters rest on; Chapter 5, the execution algorithm the system ships and what it cost over a year of futures data; Chapter 6, the measurement of a CME feed over more than a year and the rules for assigning actors to threads that follow from it; Chapter 7, the models the literature offers for the book of orders, the simulators in which they are tested, and the hardware on which they run; Chapter 8, the architecture of the system as a whole and the method by which parts of its code were generated, with the gateway software for nineteen venues as the case; Chapter 9, the design of a second system by agents, which is the step the connectivity work did not test because a handler's design was fixed by the framework; and Chapter 10, the search for a trading strategy with a language model used as the operator that proposes structure, which is the one position for such a model that the measurements of Chapter 7 admit.

*Length: 16,000 words, of which 2,000 are the scope, the reader and the outline. Sources within the repository: `README.md`, `FILE_STRUCTURE.md`, `ACTORS_INVENTORY.md`, `STRATEGY_SIMULATOR_GUIDE.md`, `actors/README.md` and `actors/cpp/BUILD.md`, `frame_kaspr/src/OB_SIMULATION.md`, `light/README.md` and `light/SHADOW_ALGORITHM.md`, `sim/README.md`, `sim/BINANCE.md`, `sim/CRYPTO.md`, `ilink/README.md`, `ttom/README.md`, `positionman/README.md`, `db/README.md`, `mq0/MQ0_CLIENT_GUIDE.md`, `mtd/README.md`, `mdp3/README.md`, `genschema/README.md`, `unit_test/README.md`, `kaspr/perf/*`, `mk_kaspr/*`.*

### 2. The actor model adapted for high-frequency trading

*Source: arXiv:2609.21173, 34 pages.*

The origins of the model and the implementations of it, with what each binds into the type of a receiver. The case for actors in this application and its cost. The requirements an HFT data path places on a runtime. The four adaptations: synchronous delivery, with receiver transparency and the detection of cyclic invocation; actor groups; selectable mailbox queues; the per-type memory pool. A representative architecture built on them. The microbenchmarks, and the selection of a mailbox. The socket-to-book study on live CME data: the setup, the per-message model, the distribution and its tail, latency against queue occupancy, the cost of a hand-off, and the limits of the measurement. The duality that makes one group serve both production and simulation. The limitations the paper states.

*Length: 17,000 words. Supplemented by the five short articles on the mailbox, the allocator, lock-free queues, sharding and batching, and by `actors/cpp/CLAUDE_AGENT_GUIDE.md` and `tech_reports/articles/queue_types/*`.*

### 3. The actor model on an FPGA

*Source: Zenodo 24573048, 45 pages.*

High-level synthesis and what it compiles. Why the card answers a problem a thread cannot. The requirements of a hybrid data path. The model on the card: processes as free-running tasks, wiring without stored pointers, delivery through hardware queues, groups and inline calls, actors on raw streams, pipelining of the process step, and one message format for both sides. Communication between host and card: moving data across PCIe, the links, the addressing, the representation of a message on each side, the transport, the path end to end, a mailbox that polls without a routing thread, receiver transparency across the link, non-blocking communication, where the boundary is placed, and how a hybrid system is tested. Verification from a C++ model to register-transfer level. The performance of the framework on the card. The market-data handler as the case: the tail of the software handler, the five actors on the card and the one on the host, the clock-by-clock model, the agreement with the venue's codec, the synthesis result, and what is not built.

*Length: 16,000 words. Supplemented by the three FPGA articles, `mdp3_fpga/DESIGN.md` and `MDP3_PLAN.md`, `actors/fpga/*`, and `docs/ILINK_FPGA_PLAN.md`.*

### 4. The formal semantics of synchronous delivery

*Source: Zenodo 24572807, 34 pages.*

The extension of the active-object calculus. The three properties proved of it: isolation, determinism relative to replies, and conditional liveness under fair scheduling. Why a send followed by a wait is not the same operation when caller and callee share a thread. The soundness of executing every actor from one queue, and what that buys for deterministic replay and for debugging. The mapping of the extended model onto its substrates: CPU threads, a second language, the FPGA, and a proposed form on a graphics processor.

*Length: 9,000 words, of which the calculus and the proofs are set as an appendix to the chapter.*

### 5. Passive execution without a model

*Source: arXiv:2609.18019, 29 pages.*

The execution methods in use: scheduled slicing, percentage of volume and its control loop, smart order routing, liquidity seeking, quote matching. The related literature and the prior patents. The method: the message model; shadowing a participant by the venue's identifier; the placement rate; the quantity; the information the method retains; cancellation driven by the identifier; venue selection inherited from the flow. The reference implementation: the simulation facilities, the passive arm and the aggressive arm in one actor class. The evaluation: what the experiment is, what is measured, the results, the sensitivity to delay, the control on information thirty seconds old, and the threats to validity. Participation rate against parent-order size. The method as the floor that a placement model must clear.

*Length: 15,000 words. Supplemented by `light/SHADOW_ALGORITHM.md`, `sim/README.md` and the patent specifications.*

### 6. Packets, transactions and queues

*Source: arXiv:2609.32848, 125 pages.*

The analytical framework: the burst-limit throughput result and the exact reduction of a tandem to one server. The measurement: the corpus, the clustering of arrivals, and the simulator. The empirical results: the tails of one thread against a tandem, the effect of grouping packets, and the design equation. The feed itself: the two exchange timestamps, the transactions of the matching engine, and the publisher with its period. The validation of the framework against simulation, and the cross-validation against a live receiver. The rules: where a boundary is made asynchronous, where a stage is cut, where a stateless stage is pooled, and what a cut costs when it does not shorten the slowest stage. Pre-spinning and pre-warming, and why they are not applied. The recommendations the paper closes with.

*Length: 18,000 words, compressed from 125 pages: the theory stated with its results and not its derivations, and about ten of the paper's thirty-six figures. Supplemented by the design-principles article and by `kaspr/perf/*`.*

### 7. Order-book models, simulators and hardware

*Source: Zenodo 24782532, 291 pages.*

What the book of orders carries, and what the models extract from it: imbalance and the micro-price; the queue and first-passage models, which give the probability that a resting order is executed; the self-exciting point processes; the models learned from the book, and the generative models that are the only learned models answering the question a resting order asks. What a simulator must capture: queue position, adverse selection conditional on the execution, and the delay between a forecast and an order. The simulators in use and how each places an order in a queue. The hardware: where the time goes in a model-driven path, why recurrence and attention are expensive per event, the published inference times, the audited benchmarks, and the classes of hardware. What the evidence leaves open.

*Length: 17,000 words, compressed from 291 pages by a factor of seventeen: the models stated by what each reads and produces and what the system must supply it, with the survey named as the place to read the literature itself.*

### 8. Kaspar-HFT architecture and agentic software engineering

*Sources: the architecture article; "Don't Vibe Code. Vibe Architect and Design."; the Binance simulator and global connectivity case studies; and the remaining articles in `substack/`.*

Five sections and twenty-four subsections, as set out in `CHAPTER_PROPOSAL.md`: the architecture; the systems assembled from it, including the live CME trader, replay, and the live simulator on cryptocurrency data; agentic software engineering; venue connectivity for nineteen venues as the case; and what is unresolved in both subjects.

*Length: 14,000 words.*

### 9. Designing a system with agents

*Sources: the two articles on the design of a stock research system, 17,300 words, and the records the process produced: the decision register, the readings, the per-run reports, and the tables of loop and agent runs.*

The case the preceding chapter leaves open. In the connectivity work a handler's design was fixed by the framework and only the venue-specific code was generated; here the design itself was produced by agents, from a specification that was a few hundred words of dictated speech, reproduced verbatim so that a reader can judge what the process was given.

The platform fixed before the design, and why an agent asked to design a system from a sentence can produce anything while an agent given a named language, framework, database and host has a target every proposal can be checked against.

Why a design cannot be produced in one pass: most of it is decisions the operator owns; every decision pulls others behind it; and a defect shows only when a second agent looks. The loop in three nested parts, and the condition under which it terminates.

One standard, one agent: the eleven roles, what each owns, and what each found. The design agent writing down the reading it used wherever the specification was silent, 134 times, so that a guess becomes a decision for the operator rather than an unreviewable choice. The contract agent as the only check that asks what a handler guarantees on exit and assumes on entry, written before any code existed, and the seven defects it found in prose that read correctly. The platform agent reading the framework's source and finding seven facts its documentation did not state, each of which changed the design.

The checks on the process itself. The supervisor, which held the gate three times, twice against the operator, and whose catch-up found six failures in thirteen passes that had skipped it. The alignment review, which asks of each rewritten paragraph whether it says only what the cited decision says, and the script that checks the change table against the actual change before the reviewer's judgment begins. Every finding carrying the name of its owner, so that a review passes when nothing is left for the design agent rather than when nothing is left at all. The plan, checked as one more document that has to agree with the rest, which is how a decision row that said the opposite of the operator's answer was found.

Simplicity as a role. Why a loop of agents rewarded for finding gaps has no pressure towards a smaller design, and what that produced: an administrative page that grew through seven passes and sixteen decisions into a startup state, a timeout, a thread per step, a restart count and an alert, all of which disappeared when the four inserts behind it moved into the database migrations. The razor stated as a rule, placed first in every agent's instructions because halfway down it lost to the rules that reward thoroughness, and the entity defined as anything that must be built, run or explained. The anti-overengineering agent, what it looks for, and the counts: about 1,385 entities estimated at the first audit, about 935 after it, about 740 at the second. The sweep for entities that trace to no decision, and the finding that two thirds of them came from one trusted document.

The order of work as a program rather than a judgment. The loop as a script: six steps, which agents run in parallel and which in sequence, and the eight conditions under which it stops, two of which are convergence rules. What a program exposed that an orchestrator had decided silently.

What the process cost and what it produced: the runs, the rounds, the agent runs, the tokens and the time; and the design, in actors, handlers, contract clauses, messages, specifications, event types and reports, amounting to more words than this book.

What the operator must review at the gate, in the order the gate presents it, and the three judgments no agent can make: the readings, the entries against what was meant, and the decisions against each other.

Changing the design after the code exists: the three paths by which a change is approved, and the rules that were missing until the change agent was added.

*Length: 12,000 words. The numbers are the records', and each is stated with the run it came from.*

### 10. Strategy search with a language model

*Source: the LATSS paper, 11 pages, with its Substack article.*

Why a language model asked for a trading strategy returns a fluent answer that fails under backtest, which the paper attributes to structure rather than to scale: the model has no access to ground truth while it reasons, cannot run a backtest, and cannot separate a durable effect from a pattern that fits the history by chance. The method, which does not ask the model what to trade but uses it as the mutation operator in an evolutionary search over programs. The representation: structure as code over a fixed vocabulary of causal indicators, declared separately from the parameters and their ranges. The vocabulary. The fitting of the parameters. The population and the feedback the model receives. The design of the evaluation, and the adjustment for the breadth of the search, since the best of many trials looks better than it is. The rationale for each choice. Two cases: one in which the holdout detected overfitting, and one in which an in-sample edge did not persist. What the cases establish. The limitations the paper states.

*Length: 9,000 words. The method is off the trading path entirely, which is the one position for a language model that the measurements of Chapter 7 admit.*

## Appendices

- **A. Building and running the system.** The clone, the build, the tests, and the configurations used in Chapters 1 and 8.
- **B. The calculus and the proofs.** From Chapter 4.
- **C. What the repository implements.** One table, and the only statement of implementation status in the book.
- **D. The actor inventory and the message catalogue.**
- **E. Notation and glossary.**

## Word budget

| Chapter | Words |
|---|---|
| 1. The system, with the outline of the book | 16,000 |
| 2. The actor model adapted for HFT | 17,000 |
| 3. The actor model on an FPGA | 16,000 |
| 4. The formal semantics | 9,000 |
| 5. Passive execution without a model | 15,000 |
| 6. Packets, transactions and queues | 18,000 |
| 7. Order-book models, simulators and hardware | 17,000 |
| 8. Architecture and agentic software engineering | 14,000 |
| 9. Designing a system with agents | 12,000 |
| 10. Strategy search with a language model | 9,000 |
| Appendices | 10,000 |
| Total | 153,000 |

## Production notes

- **Register and rules.** `STYLE.md` and `REVIEW.md`.
- **Ledgers.** `NUMBERS.csv`, `TERMS.md`, and a sentence ledger per chapter.
- **The repository.** Code references are checked against a fixed tag, named only in Appendix A.
- **Compression.** Chapters 6 and 7 are the two that compress a long source. Each states its results and its measurements and names the paper as the place to read the derivations.
- **Author name.** Cover and title page: Vincent Maciejewski (Mayeski).
- **Superseded.** Earlier revisions are in `superseded/`.
