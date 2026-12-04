# One chapter from the articles: Kaspar-HFT

The proposals are merged into one chapter with five sections. Section lists are the articles' own, and each section names the repository documents and source files behind it, because the articles describe the system and the repository is the system: a section written from an article alone summarises an account of the code, while a section written against the code describes something a reader can open at the same time as the book. The articles total 22,250 words; compressed to their load-bearing content, with the mechanisms deferred to the chapters that come from the papers, the chapter is about 14,000 words.

The table at the end lists the chapters that the remaining articles give, which stay separate.

---

# Chapter N. Kaspar-HFT: the architecture, the systems built on it, and the generation of its code

## N.1 The architecture

*From `arch_substack/draft_v2.md` §1–7, §11, and from the repository: `ACTORS_INVENTORY.md`, `FILE_STRUCTURE.md`, `interface/README.md`, `actors/cpp/CLAUDE_AGENT_GUIDE.md` and `actors/README.md` for the framework; `frame_kaspr/include/frame/mtim/act/TIMER_USAGE.md` and `mq0/MQ0_CLIENT_GUIDE.md` for the timer and the console; `light/README.md` and `light/SHADOW_ALGORITHM.md` for the execution layer; `STRATEGY_SIMULATOR_GUIDE.md` and `actors/rust/interop/README.md` for the strategy; `actors/cpp/include/actors/act/GROUP_SIM.md` for the determinism of the group.*

**N.1.1 Actors throughout.** Every component, from the socket reader through the feed arbitrator, the decoders, the books, the execution layer, the order manager and the sessions to the strategy, is an actor; none holds a reference to another's state, and no handler can observe which thread invoked it.

**N.1.2 The framework.** Actor, manager, group, timer, the console pair, the cross-process layer, and the fixed set of system messages. One handler registered per message type; dispatch by an integer carried in the message.

**N.1.3 The four adaptations.** Synchronous delivery, actor groups, selectable mailboxes and a per-type memory pool, each with the figure that justifies it, and each treated in full in the chapters from the actor paper.

**N.1.4 Topology deferred.** Which actors share a thread, and whether each boundary is a call or a queued message, are properties of the deployment and are set from measurement after the actors are written and tested. What makes the deferral possible. What a framework that binds the delivery mode into the receiver's type forecloses.

**N.1.5 The actor library.** The actors by role: ingest, books, execution, sessions, services. The two delivery modes the ingest chain fixes by construction. Fan-out by subscription, so that a producer has no compile-time knowledge of its consumers. Actors created at run time for instrument universes that cannot be enumerated. The two coordination objects that are not actors and should be.

**N.1.6 The execution layer and the strategy.** A strategy does not place passive orders; it moves a target and the execution layer works the difference. A strategy is one actor with two handlers, in twenty lines, and the same actor can be written in Rust.

**N.1.7 The three operating modes.** Replay from a recording, simulation on live data, and live execution are one graph of actors with the data source and the path to the venue substituted at its two edges. The two choices are independent. The clock is a property of the data source, which is what makes replay deterministic.

## N.2 The systems assembled from it

*From `arch_substack/draft_v2.md` §8–9 and `binance_sim_article/article_substack.md`, and from the repository: `kaspr/README.md` and `kaspr/src/kaspr.cpp` for the live process, with `kaspr/perf/README.md`, `RESULT_per_message.md` and `RESULT_qlen_vs_latency.md` for its measurements; `sim/README.md` and `frame_kaspr/include/frame/mda/act/BFA_USAGE.md` for replay; `sim/BINANCE.md` and `sim/CRYPTO.md` for the crypto simulator; `frame_kaspr/src/OB_SIMULATION.md` for the rule by which a simulated order is executed; `ilink/README.md` and `ttom/README.md` for the sessions.*

**N.2.1 The live CME trader.** The process in the order in which it is constructed. The configuration that selects the channels. The thread map read against the rules of N.1.4, with the measurement that set each boundary: two asynchronous hops where blocking is inadmissible, and one synchronous chain between them. The measured socket-to-book distribution, and the same path with the decode moved to a second thread.

**N.2.2 Replay.** The same actors with a reader of recorded data in place of the feed and time taken from the file. Determinism, and the check that a session replayed twice produces the same executions.

**N.2.3 The live simulator on cryptocurrency data.** Why a backtest that executes an order when the price reaches its level reports what the market would not have given. One group holding the timer, the book, the execution layer, the order manager and the slippage probe, with the feed actor outside it on its own thread because it blocks on a socket, and the console actors that serve a client in Python. The conversion of a feed of price levels into individual orders of fixed size, and the assumption about cancellations that the conversion rests on. Installing, building and running, with the commands and the output. Orders and executions from Python. The same assembly on two further exchanges, each with its own procedure for maintaining a local book.

## N.3 Agentic software engineering

*From `substack/agentic_sdlc.md` (8,424 words) and `~/update_kaspar/ARTICLE_ai_rust.md` (1,101 words), and from the repository: `CLAUDE.md` and `actors/cpp/CLAUDE_AGENT_GUIDE.md`, which are the written constraints a generator is given, and `actors/rust/DEVELOPER_GUIDE.md` for the second implementation.*

**N.3.1 Generation at the design stage.** A model given an intent in English produces a design, which is checked for completeness before anything is built, and the components are then generated one at a time from sections of it. Two runs of code generation produce two systems; two runs of design generation produce one.

**N.3.2 What the lifecycle models assumed.** Every process model schedules the same four activities on a different timeline and assumes that the people performing them share context, exercise judgment and remember what the last iteration taught. A generator satisfies none of the three, so each hand-off becomes a document.

**N.3.3 Context against constraints.** Context is what the generator must know, and is heavily studied. Constraints are what it is permitted to do, and are what reduce the number of implementations it can produce. More context leaves the invalid paths open and can widen the set of plausible implementations. A programming language closes few of the paths between an intent and an implementation; a model of computation closes most of them.

**N.3.4 The actor model as the constraints.** Private state, message interfaces, one handler per message type, typed messages, an ownership rule, and topology as configuration. Each is enforced by the compiler, the runtime or the interfaces rather than by instruction, and each constraint is enforced at the earliest level that can enforce it. What the framework cannot enforce, which is what a generator may modify, is enforced by the environment it is given.

**N.3.5 The language as a second filter.** The same argument applied one level down: the value of a language for generated code is how much of the generator's mistakes another machine can reject before a person has to trust it. A compiled language makes that check total rather than dependent on test coverage, and a compiler that rejects aliasing, lifetime and concurrency errors rejects the classes a generator produces most often. The limit, stated as the article states it: the compiler accepts a program that is wrong about what it was asked to do.

**N.3.6 What a design is.** For each actor, the state it owns, the messages it handles, and for each handler what it does, the conditions it requires and guarantees, and what it emits. English under fixed headings, so that the structure is checkable and free prose appears only inside one handler. Closure checked before any handler is written: every message emitted has a handler, and every message handled has a source. The three levels of correctness, and what establishes each.

**N.3.7 The lifecycle and the roles.** One design and one gate, then one component per generator in parallel, then integration, then measurement. The roles, by what each receives, produces and may not change. Why a line-by-line reading of generated code is not the mechanism that establishes correctness, which five checks replace it, and where a person's judgment still decides.

## N.4 The case: venue connectivity for nineteen venues

*From `substack/kaspar_global_connectivity.md` (4,229 words), which reports what the method of N.3 produced, and from the repository: `docs/CONNECTIVITY_EXAMPLES_PLAN.md`, and on the `global_connectivity` branch the generator's own written procedure under `.claude/skills/build-feed-handler` with its reference documents, the field-table compiler, and the per-venue directories with their statements of what was built and checked.*

**N.4.1 What connecting a venue costs.** Three pieces of software per venue, written against specifications that arrive as tables in a document, a FIX dictionary, a binary schema or a web interface. A misread field offset produces nonsense; a misread rule about which order keeps its place produces a book that looks right and is wrong.

**N.4.2 The contract the rest of the system imposes.** The record types a handler emits to a book, the five replies an order manager returns, and the normalised trade record a post-trade client produces. The book, the order manager, the execution layer and the record format do not change for a venue.

**N.4.3 The five properties of the framework that removed decisions.** A fixed output contract, threading solved once, shared components for order state and trade capture, an independently developed book to test against, and templates.

**N.4.4 The procedure, in nine steps.** From an inventory of the documents to a report of what the procedure lacked, with a checklist of errors seen on earlier venues answered for each new one.

**N.4.5 Field tables and generated decoders.** One row per field, and the errors the compiler catches: an offset that does not follow from the previous field, a size that disagrees with the specification's own figure, an integer of a width that does not exist, two messages sharing a type code.

**N.4.6 Translating venue behaviour.** Priority on a modification, an execution at a price other than the order's own, instrument-level resets, identifiers, fractional quantities, trading states; and the three rules of the book that the generator found in testing and that were then verified against its source.

**N.4.7 Five verification methods.** Answer keys, recorded sample data, live public data against the venue's own snapshots, fault injection, and three blind builds whose output was hashed before the existing implementation was consulted.

**N.4.8 What was produced.** The counts, the four states a handler passes through, and how the written procedure changed after each venue.

## N.5 What is unresolved

The two coordination objects. The design step of N.3, which has not been built, since a venue handler's design is fixed by the framework and was not generated. The maintenance of the written procedure. The independence of a review performed by the same kind of system that wrote the code. The certification of what was generated.

---

## The chapters the remaining articles give

| Chapter | Articles | Words |
|---|---|---|
| The feed and the rules it sets | Design Principles for HFT Systems | 4,771 |
| Measuring and optimising a path | An Agent That Optimizes Latency on Any Path | 4,620 |
| The framework in C++ and in Rust | the two implementation articles | 4,430 |
| Mailboxes and memory | the mailbox, lock-free, CAS-storm, sharding, batching and allocator articles | 8,295 |
| Actors on an FPGA | From C++ Actors to FPGA Circuits; CPU Actors and FPGA Actors across PCIe | 8,649 |
| The market-data handler on the card | A CME Market Data Handler in FPGA Actors | 2,571 |
| Order-book models in brief | From Order-Book Model to Live Order | 1,713 |
| Strategy search with a language model | LATSS, article and paper | 4,434 |
