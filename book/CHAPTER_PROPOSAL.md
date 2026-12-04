# One chapter from the articles: Kaspar-HFT

The four proposals are merged into one chapter with five sections. Section lists are the articles' own. The articles total 21,150 words; compressed to their load-bearing content, with the mechanisms deferred to the chapters that come from the papers, the chapter is about 14,000 words.

The table at the end lists the chapters that the remaining articles give, which stay separate.

---

# Chapter N. Kaspar-HFT: the architecture, the systems built on it, and the generation of its code

## N.1 The architecture

*From `arch_substack/draft_v2.md` §1–7, §11.*

**N.1.1 Actors throughout.** Every component, from the socket reader through the feed arbitrator, the decoders, the books, the execution layer, the order manager and the sessions to the strategy, is an actor; none holds a reference to another's state, and no handler can observe which thread invoked it.

**N.1.2 The framework.** Actor, manager, group, timer, the console pair, the cross-process layer, and the fixed set of system messages. One handler registered per message type; dispatch by an integer carried in the message.

**N.1.3 The four adaptations.** Synchronous delivery, actor groups, selectable mailboxes and a per-type memory pool, each with the figure that justifies it, and each treated in full in the chapters from the actor paper.

**N.1.4 Topology deferred.** Which actors share a thread, and whether each boundary is a call or a queued message, are properties of the deployment and are set from measurement after the actors are written and tested. What makes the deferral possible. What a framework that binds the delivery mode into the receiver's type forecloses.

**N.1.5 The actor library.** The actors by role: ingest, books, execution, sessions, services. The two delivery modes the ingest chain fixes by construction. Fan-out by subscription, so that a producer has no compile-time knowledge of its consumers. Actors created at run time for instrument universes that cannot be enumerated. The two coordination objects that are not actors and should be.

**N.1.6 The execution layer and the strategy.** A strategy does not place passive orders; it moves a target and the execution layer works the difference. A strategy is one actor with two handlers, in twenty lines, and the same actor can be written in Rust.

**N.1.7 The three operating modes.** Replay from a recording, simulation on live data, and live execution are one graph of actors with the data source and the path to the venue substituted at its two edges. The two choices are independent. The clock is a property of the data source, which is what makes replay deterministic.

## N.2 The systems assembled from it

*From `arch_substack/draft_v2.md` §8–9 and `binance_sim_article/article_substack.md`.*

**N.2.1 The live CME trader.** The process in the order in which it is constructed. The configuration that selects the channels. The thread map read against the rules of N.1.4, with the measurement that set each boundary: two asynchronous hops where blocking is inadmissible, and one synchronous chain between them. The measured socket-to-book distribution, and the same path with the decode moved to a second thread.

**N.2.2 Replay.** The same actors with a reader of recorded data in place of the feed and time taken from the file. Determinism, and the check that a session replayed twice produces the same executions.

**N.2.3 The live simulator on cryptocurrency data.** Why a backtest that executes an order when the price reaches its level reports what the market would not have given. One group holding the timer, the book, the execution layer, the order manager and the slippage probe, with the feed actor outside it on its own thread because it blocks on a socket, and the console actors that serve a client in Python. The conversion of a feed of price levels into individual orders of fixed size, and the assumption about cancellations that the conversion rests on. Installing, building and running, with the commands and the output. Orders and executions from Python. The same assembly on two further exchanges, each with its own procedure for maintaining a local book.

## N.3 Generating the code of a venue gateway

*From `substack/agentic_sdlc.md` and `substack/kaspar_global_connectivity.md`. The method first, then what it produced.*

**N.3.1 What a generator needs beyond context.** Context is what the generator must know; constraints are what it is allowed to do, and they are what reduce the number of implementations it can produce. A programming language closes few of the paths between an intent and an implementation. A model of computation closes most of them.

**N.3.2 The actor model as the constraints.** Private state, message interfaces, one handler per message type, typed messages, an ownership rule, and topology as configuration; each enforced by the compiler, the runtime or the interfaces rather than by instruction, and each constraint enforced at the earliest level that can enforce it.

**N.3.3 What a design is.** For each actor, the state it owns, the messages it handles, and for each handler what it does, the conditions it requires and guarantees, and what it emits. English under fixed headings. Closure checked before any handler is written: every message emitted has a handler, and every message handled has a source.

**N.3.4 The lifecycle and the roles.** One design and one gate, then one component per generator in parallel, then integration, then measurement. The roles, by what each receives, produces and may not change. Why a line-by-line reading of the generated code is not the mechanism that establishes correctness, which five checks replace it, and where a person's judgment still decides.

**N.3.5 The case: nineteen venues.** What connecting a venue costs, and the fixed contract the rest of the system imposes on all three pieces of software. The five properties of the framework that removed classes of decision. The procedure in nine steps. Field tables, and the errors their compiler catches. The translation of venue behaviour into the system's events, including the three rules of the book that the generator found in testing. Five verification methods, among them three blind builds whose output was hashed before the existing implementation was consulted. What was produced, and the four states a handler passes through. How the written procedure changed after each venue.

## N.4 Measuring a path and changing the topology

*From `substack/kaspar_design_audit_agent.md`.*

**N.4.1 The path as the unit of work.** Four paths through the running system, each a sequence of actors joined by boundaries, and the three terms that make up the latency of one: the work each handler does, the cost of each boundary, and the time a message waits behind others.

**N.4.2 What the measurement requires.** A probe attached to the framework rather than to any actor, a trace identifier that follows causation through both delivery modes, and no cost when compiled out. The quantities, and the criteria that compare them. The forms a proposed change takes, and what the framework lacks before any of it can run.

## N.5 What is unresolved

The two coordination objects. The design step of N.3, which has not been built, since a venue handler's design is fixed by the framework and was not generated. The maintenance of the written procedure. The independence of a review performed by the same kind of system that wrote the code. The certification of what was generated.

---

## The chapters the remaining articles give

| Chapter | Articles | Words |
|---|---|---|
| The feed and the rules it sets | Design Principles for HFT Systems | 4,771 |
| The framework in C++ and in Rust | the two implementation articles | 4,430 |
| Mailboxes and memory | the mailbox, lock-free, CAS-storm, sharding, batching and allocator articles | 8,295 |
| Actors on an FPGA | From C++ Actors to FPGA Circuits; CPU Actors and FPGA Actors across PCIe | 8,649 |
| The market-data handler on the card | A CME Market Data Handler in FPGA Actors | 2,571 |
| Order-book models in brief | From Order-Book Model to Live Order | 1,713 |
| Strategy search with a language model | LATSS, article and paper | 4,434 |
