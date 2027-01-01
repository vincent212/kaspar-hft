# High-Frequency Trading Systems: From Market Data to Live Order

*Subtitle: Building a Trading System with the Open-Source Kaspar-HFT Repository.*

Vincent Maciejewski (Mayeski), M2 Tech, Montreal

Revision 8, 2027-01-01. One chapter per source, and Chapter 1 carries the outline of the book. Chapters 2 to 4 form Part I, the actor model of computation; Chapters 5 and 6 form Part II, models; Chapters 7 to 9 form Part III, execution algorithms; Chapters 10 to 12 form Part IV, systems design. The publications are chapters; the articles are the eleventh; the design of a second system with agents is the twelfth; the strategy-search paper is the thirteenth. Three chapters have no source of the author's and are models or designs: the sixth, the seventh and the ninth. Each chapter's sections are the source's own, and the repository is read in every chapter that describes code.

## Scope

This book is about implementing high-frequency trading systems and their architecture. <!-- author's statement, 2026-12-04 --> Kaspar-HFT is the reference implementation.

## Chapters
### 1. Introduction: the Kaspar-HFT trading system and the plan of the book

*Source: the repository, `github.com/vincent212/kaspar-hft`, and its seventy-five documents, with the abstracts of the six publications for the closing section.*

Kaspar-HFT, the system the book describes: an open-source high-frequency trading system and queue-position-accurate order-book simulator, written in C++ on an actor framework, which runs one strategy, one execution algorithm and one order book unchanged through replay of packet captures, paper trading on live market data, and live execution, with a CME MDP3 market-data handler and an iLink 3 order-entry session that have passed CME certification, order routing through Trading Technologies FIX, and live simulation on Binance, Coinbase and Hyperliquid market data. The scope of the book, the implementation and architecture of high-frequency trading systems with Kaspar-HFT as the reference implementation, and the reader it assumes. The three types of traders that operate a high-frequency trading system, the quantity each optimises, and what each requires of the system. Market makers, who quote both sides of the book continuously and earn the spread against adverse selection and inventory, who account for the largest share of high-frequency volume and of limit-order traffic (Hagströmer and Nordén 2013; Menkveld 2013), and who require queue position, fill probability, a skew, inventory control, cancel latency and a risk layer that no order passes around. Proprietary traders, whose directional and arbitrage strategies profit from the trading process itself, measured in the latency races of Aquilina, Budish and O'Neill (2022) and in the aggressive-order direction of Brogaard, Hendershott and Riordan (2014), and who require tick-to-trade latency, a model that fits the latency budget, and a simulator that does not flatter the signal. Execution desks, which execute parent orders for institutional clients and are judged on implementation shortfall (Perold 1988; Almgren and Chriss 2001; Frazzini, Israel and Moskowitz 2018), and which require passive placement that earns the spread without a forecast, participation control, a cost benchmark and connectivity to every venue the client trades on. The requirement common to the three, an order-level book in which a resting order holds a queue position, against the strategy interface in which they differ; Shadow-PPOV of Chapter 8 is written for the execution desk, and the market maker of Chapter 6 for the first type. The outline of the book: what each of the twelve chapters that follow contains and which publication it comes from, so that a reader can take any one of them on its own. Then the system as it is built and run. The three operating modes and what is substituted between them. The components, by directory: the actor framework, the market-data handlers, the order books, the execution layer, the order managers and venue sessions, the position manager, the trade database, the console and monitoring, the simulator. How it is built and tested. The configuration: the universe file, the channel selection, the instrument parameters. A session run end to end, with the commands and the output. What is certified, what is on a development branch, and what is a design.

The outline of the book closes the chapter. Part I, the actor model of computation: Chapter 2, the actor framework and the measurement of its latency, from the paper on adapting the model to this application; Chapter 3, the same framework on a field-programmable gate array and the market-data handler built there; Chapter 4, the formal semantics of the synchronous primitive the two preceding chapters rest on. Part II, models: Chapter 5, the models the literature offers for the book of orders, the simulators in which they are tested, and the hardware on which they run; Chapter 6, the market-making models, each stated by its state, its control and its output, and the design of a market maker on the actors of Chapter 2, which the repository does not contain. Part III, execution algorithms: Chapter 7, the cost of execution and the scheduled and optimal algorithms, each stated by its schedule and what it requires of the system; Chapter 8, the execution algorithm the system ships and what it cost over a year of futures data; Chapter 9, the design of scheduled execution on the actor library, in which the shipped placement layer runs under a schedule. Part IV, systems design: Chapter 10, the measurement of a CME feed over more than a year and the rules for assigning actors to threads that follow from it; Chapter 11, the architecture of the system as a whole and the method by which parts of its code were generated, with the gateway software for nineteen venues as the case; Chapter 12, the design of a second system by agents, which is the step the connectivity work did not test because a handler's design was fixed by the framework. Then Chapter 13, the search for a trading strategy with a language model used as the operator that proposes structure, which is the one position for such a model that the measurements of Chapter 5 admit.

*Length: 17,000 words, of which 3,000 are the scope, the reader, the three types of traders and the outline. Sources for the traders: `sources/industry-and-market-making-literature.md`; Zenodo 24782532 §1.3, §13.1. Sources within the repository: `README.md`, `FILE_STRUCTURE.md`, `ACTORS_INVENTORY.md`, `STRATEGY_SIMULATOR_GUIDE.md`, `actors/README.md` and `actors/cpp/BUILD.md`, `frame_kaspr/src/OB_SIMULATION.md`, `light/README.md` and `light/SHADOW_ALGORITHM.md`, `sim/README.md`, `sim/BINANCE.md`, `sim/CRYPTO.md`, `ilink/README.md`, `ttom/README.md`, `positionman/README.md`, `db/README.md`, `mq0/MQ0_CLIENT_GUIDE.md`, `mtd/README.md`, `mdp3/README.md`, `genschema/README.md`, `unit_test/README.md`, `kaspr/perf/*`, `mk_kaspr/*`.*

**Part I. The actor model of computation.** Chapters 2 to 4: the framework, its extension to an FPGA, and the semantics of its synchronous primitive.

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

**Part II. Models.** Chapters 5 and 6: the order-book models and the market-making models.

### 5. Order-book models, simulators and hardware

*Source: Zenodo 24782532, 291 pages.*

What the book of orders carries, and what the models extract from it: imbalance and the micro-price; the queue and first-passage models, which give the probability that a resting order is executed; the self-exciting point processes; the models learned from the book, and the generative models that are the only learned models answering the question a resting order asks. What a simulator must capture: queue position, adverse selection conditional on the execution, and the delay between a forecast and an order. The simulators in use and how each places an order in a queue. The hardware: where the time goes in a model-driven path, why recurrence and attention are expensive per event, the published inference times, the audited benchmarks, and the classes of hardware. What the evidence leaves open.

*Length: 17,000 words, compressed from 291 pages by a factor of seventeen: the models stated by what each reads and produces and what the system must supply it, with the survey named as the place to read the literature itself.*

### 6. Market-making models and the design of a market maker on the actor library

*Source: the market-making literature recorded in `sources/industry-and-market-making-literature.md`, and Zenodo 24782532 §6.1.4, §7.3.4, §9.5, §11 and §13.1 for the inputs the order-book models supply. The repository contains no market maker; the chapter states the models and designs the component, and nothing in it is measured.*

**6.1 The market maker's problem.** Inventory $q_t$, cash $X_t$ and mid-price $S_t$; a bid and an ask at distances $\delta^b_t$ and $\delta^a_t$ from the mid; fills as counting processes $N^b_t$ and $N^a_t$ with intensities $\lambda^b(\delta^b_t)$ and $\lambda^a(\delta^a_t)$; the objective as the expected utility, or the mean and variance, of terminal wealth $X_T + q_T S_T$ with a penalty on the inventory held. The two costs every model below prices: adverse selection, in which the fill is correlated with the next move of $S$ (Glosten and Milgrom 1985; Kyle 1985), and inventory risk, the variance of $S$ applied to $q_t$ (Ho and Stoll 1981). Menkveld's (2013) decomposition of one market maker's result into the spread earned and the inventory lost.

**6.2 Reservation price and optimal spread.** Avellaneda and Stoikov (2008): arithmetic Brownian mid-price with volatility $\sigma$, exponential utility with risk aversion $\gamma$, fill intensity $\lambda(\delta)=A e^{-k\delta}$. The reservation price $r_t = S_t - q_t\gamma\sigma^2(T-t)$ and the total spread $\delta^a_t+\delta^b_t = \gamma\sigma^2(T-t) + \tfrac{2}{\gamma}\ln(1+\gamma/k)$, from the first-order expansion of the Hamilton–Jacobi–Bellman equation. What the model reads ($S_t$, $q_t$, and $\sigma$, $A$, $k$ estimated offline) and what it outputs (two prices). What it omits: the tick grid, the queue, and the dependence of the fill on the order's position in the queue.

**6.3 Inventory bounds and the closed form.** Guéant, Lehalle and Fernandez-Tapia (2013): inventory confined to $\{-Q,\dots,Q\}$; the Hamilton–Jacobi–Bellman system reduced by a change of variables to a linear system of ordinary differential equations solved by a matrix exponential; the stationary quotes as $T\to\infty$ and their approximation $\delta^{b*}(q) \approx \tfrac{1}{\gamma}\ln(1+\gamma/k) + \tfrac{2q+1}{2}\sqrt{\tfrac{\sigma^2\gamma}{2kA}(1+\gamma/k)^{1+k/\gamma}}$, with the ask symmetric in $-q$. Guéant (2017): general intensity functions and several assets, the quotes in the stationary regime functions of inventory alone. The output in the form of 6.2, bounded, and computable offline as a table indexed by $q$.

**6.4 Order flow, adverse selection and a short-term alpha.** Cartea, Jaimungal and Ricci (2014): buy and sell market orders as mutually exciting Hawkes processes; a short-term alpha $\alpha_t$ on the mid-price moved by the flow; the impact of the market order that fills a quote as the adverse-selection term; the quotes skewed in the direction of $\alpha_t$ and widened when the intensities are high. Cartea, Jaimungal and Penalva (2015) for the general treatment. Fodra and Labadie (2012): directional bets under inventory constraints. The inputs these models take from Chapter 5: the intensity estimates, and the imbalance or the micro-price as $\alpha_t$.

**6.5 Latency, competition and model uncertainty.** Gao and Wang (2018): a quote computed at $t$ applies at $t+\ell$, the loss as a function of $\ell$, and the quotes that minimise it. The formulations in which the fill intensity depends on the quotes of competitors (arXiv:2407.17393) and the robust formulation in which the market maker may withdraw its quote under uncertainty about the intensity (arXiv:2508.16588). Hedging and market impact for a market maker that also trades aggressively (Guéant et al., arXiv:2106.06974).

**6.6 The tick grid and impulse control.** Guilbaud and Pham (2013): the spread as a Markov chain on the tick grid; on each side the choice between quoting at the best and one tick inside it, a limit order whose execution is uncertain; a market order as an impulse control that clears inventory; the value function on the finite grid of spread and inventory, and its numerical solution. The first model in which the placement is a discrete choice on the grid, which is the form the execution class of 6.13 takes.

**6.7 Queue-reactive market making.** Huang, Lehalle and Rosenbaum (2015): arrival, cancellation and market-order intensities as functions of the queue sizes at each level; the book as a Markov process on the queue sizes. Lu and Abergel (2018): market-making strategies by dynamic programming on that state, the market maker's fill as the first passage of its own queue. What the model reads, the order-level book with its queue sizes, and what it outputs, place, keep or cancel per side. The relation to the queue and first-passage models of Chapter 5, which give the probability the same quote is executed.

**6.8 Imbalance, the value of a resting order, and latency.** Lehalle and Mounjid (2017, 2018): the imbalance at the best as the state; the expected gain of a resting order conditional on the imbalance; the optimal stopping problem of keeping or cancelling it; and the erosion of the gain by the latency between the observation of the imbalance and the action. The skew rule that follows, and the latency budget it imposes on the design, against the socket-to-book and publisher measurements of Chapters 2 and 10.

**6.9 Persistent flow.** Jusselin (2021): market making under Hawkes flow with non-Markovian kernels. The quote-placement problem under the state-dependent Hawkes model of the survey's §7.5.1, tested on LOBSTER data against constant-spread benchmarks. Kumar (2024): queue position, fill rate, latency and adverse selection in one intensity model.

**6.10 Reinforcement-learning market makers.** Spooner, Fearnley, Savani and Koukorinis (2018); the twenty-two papers reviewed by Gašperov, Begušić, Posedel Šimović and Kostanjčar (2021), nine trained on one replayed path, thirteen in simulators of which four were calibrated; Gašperov and Kostanjčar (2022) and Lalor and Swishchuk (2025) in Hawkes and neural Hawkes environments; the multi-level formulation with the full book, queue positions and past flow in the state (arXiv:2608.18195); the non-stationary simulator (arXiv:2509.12456). For each: the state, the action, the reward, the environment and the fill rule the environment assumed, in one table. Coletta et al. (2023), in which the agent fitted the generator rather than the market.

**6.11 What the models require of the system.** For each model of 6.2 to 6.10, the inputs ($S_t$, $q_t$, $\sigma$; the intensities; the queue sizes; the imbalance; the queue position of the system's own order), the period at which each input must be refreshed, and the latency each tolerates between observation and quote, in one table against the measurements of Chapters 2, 8 and 10. The models that can run on the path between packet and order, and the models whose output must be precomputed and indexed.

**6.12 The market maker against Shadow-PPOV.** Shadow-PPOV of Chapter 8 follows a displayed order and inherits its price, venue and lifecycle, holds no view of its own and carries no two-sided inventory. A market maker chooses its quote prices from a reservation price and a skew, carries inventory on both sides, and reprices when the book moves rather than when a followed order leaves. The quoting class of 6.13 is therefore a second class and not a parameter of `light22`.

**6.13 The design.** In the form the architecture of Chapter 11 uses for every actor. A `MarketMaker` actor per instrument, whose state is the inventory, the reservation price, the skew and the distance per side, and whose handlers are `EndOfBurst`, which recomputes the reservation price and the skew from the table of 6.3 and the imbalance rule of 6.8 and moves the two position targets held in `PCoord`; `Fill`, which updates the inventory and hedges through an `Order` to `SOM` when an inventory band is breached; and `Timeout`, which decays the skew. A `QuoteLight` execution class, which places on the tick grid as in 6.6, keeps or cancels on its queue position as in 6.7, and quotes under the same `Order`, `Cancel` and `Fill` contract to `SOM` and the same completion and over-hedge guards as `light22`, coordinated per instrument through `QCoord` and `PCoord`. A risk actor through which every order passes, with the limits it holds and the rejections it returns. The contract on each handler as precondition, postcondition and invariant, and the closure check over the message graph that every message sent is handled.

**6.14 The evaluation the design specifies.** The simulator of Chapter 5 with queue position and with adverse selection conditional on the fill; the quantities recorded, spread earned, inventory cost, adverse selection per fill, fill rate and time in queue; the comparison against Shadow-PPOV on the same sessions of Chapter 8; and the position this occupies in the literature, in which no published market maker has been evaluated on a queue-position replay of a full year of exchange data with independent order, cancel and feed latencies.

*Length: 14,000 words, of which 8,000 are the models of 6.1 to 6.11 and 6,000 the design and its evaluation. No number in the chapter is a measurement of the design.*

**Part III. Execution algorithms.** Chapters 7 to 9: the algorithms and the cost of execution, passive execution without a model, and the design of scheduled execution on the actor library.

### 7. Execution algorithms and the cost of execution

*Source: the execution literature, with arXiv:2609.18019 §2 and §3 for the operational account of each method and Zenodo 24782532 §11 for the benchmarks used in the learning literature. No method in the chapter is the author's; Chapter 8 is.*

**7.1 The cost of executing a parent order.** Implementation shortfall (Perold 1988): the difference between the value of the paper portfolio at the decision price and the value realised, decomposed into the delay cost before the first child order, the execution cost of spread and impact on the filled quantity, and the opportunity cost of the quantity not filled. The arrival price as the benchmark that makes the decomposition; the time-weighted and volume-weighted average prices as the benchmarks that do not. The measured magnitude: Frazzini, Israel and Moskowitz (2018) on 1.7 trillion dollars of institutional trades, an order of magnitude below the earlier estimates; the persistence of desk performance (Anand, Irvine, Puckett and Venkataraman 2012).

**7.2 Scheduling and placement.** Every execution algorithm is two decisions: the schedule, which maps the parent quantity $X$ onto a trajectory $X(t)$ of quantity to be done by time $t$, and the placement, which turns the next increment of the schedule into child orders, each at a price, on a side of the book, in a queue. The schedule is where the literature of this chapter sits; the placement is where the fill and queue models of Part II enter and where Chapter 8 operates. The two are separable in the system because the schedule produces a position target and the placement consumes it.

**7.3 Time-weighted average price.** The schedule $X(t)=X\,t/T$; the child order at each slice; the benchmark it tracks and the one it does not. The result of Bertsimas and Lo (1998) that under linear permanent impact and no risk aversion the even schedule minimises expected cost, which is the case in which TWAP is optimal.

**7.4 Volume-weighted average price.** The schedule $X(t)=X\,\hat V(t)/\hat V(T)$ from a forecast $\hat V$ of the cumulative intraday volume; the estimation of the curve from past sessions, its shape, and its error; the benchmark $\sum p_i v_i / \sum v_i$ over the session and the tracking error against it; the requirement to post ahead of where volume will be. Kissell (2013) for the practice.

**7.5 Percentage of volume.** The target participation rate $\rho$; the control loop that compares the executed quantity $x_t$ with $\rho V_t$ for the cumulative market volume $V_t$ and trades more when behind and less when ahead; the lag of the loop, the aggregate statistic it requires and the latency at which the statistic must be known; its cost as a function of $\rho$; the variant in Chapter 8 in which participation emerges from following individual orders at a bounded rate without the loop.

**7.6 Optimal execution under temporary and permanent impact.** Almgren and Chriss (2001): liquidation of $X$ over $[0,T]$ in $N$ steps; permanent impact $g(v)=\gamma v$ and temporary impact $h(v)=\epsilon\,\mathrm{sgn}(v)+\eta v$ on the rate $v$; the mean–variance objective $E[C]+\lambda\,\mathrm{Var}[C]$; the trajectory in closed form, $x_j = X\,\sinh(\kappa(T-t_j))/\sinh(\kappa T)$ with $\kappa^2 \approx \lambda\sigma^2/\tilde\eta$; the efficient frontier of expected cost against its variance; the limits $\lambda\to0$ (the even schedule) and $\lambda\to\infty$ (immediate execution). What the model reads: $\sigma$, $\gamma$, $\eta$ estimated offline, and $\lambda$ chosen; what it outputs: a trajectory computed before trading begins.

**7.7 Transient impact and resilience.** Obizhaeva and Wang (2013): the book as a block of constant density that a trade consumes and that refills at the resilience rate $\rho$; the optimal trajectory as a block at the start, a block at the end and a constant rate between. Gatheral (2010): the propagator model $S_t = S_0 + \int_0^t f(\dot x_s)\,G(t-s)\,ds$ plus noise, and the constraints on $f$ and $G$ under which no round trip has negative expected cost. Cartea and Jaimungal (2015) and Cartea, Jaimungal and Penalva (2015) for execution with limit and market orders, in which the placement decision enters the control.

**7.8 Learned schedulers and the benchmarks they are judged against.** The reinforcement-learning execution agents of the survey's §11, judged against TWAP, VWAP and the Almgren–Chriss schedule; what their environments assumed about fills; the execution agent in ABIDES that converged to TWAP.

**7.9 What each algorithm requires of the system.** For each of 7.3 to 7.7: the inputs (the clock; the volume curve; the cumulative volume statistic; $\sigma$, $\gamma$, $\eta$; the position and the fills), the period at which each must be refreshed, and the latency each tolerates, in one table against the measurements of Chapters 2 and 10; which of them can run as a schedule computed once, and which run a loop on the path.

*Length: 12,000 words. The models stated by their state, their control and their output; the derivations are in the papers cited.*

### 8. Passive execution without a model

*Source: arXiv:2609.18019, 29 pages.*

The execution methods in use against which the method is placed, smart order routing, liquidity seeking and quote matching, with the scheduled methods and the percentage-of-volume control loop as Chapter 7 states them. The related literature and the prior patents. The method: the message model; shadowing a participant by the venue's identifier; the placement rate; the quantity; the information the method retains; cancellation keyed to the identifier; venue selection inherited from the flow. The reference implementation: the simulation facilities, the passive arm and the aggressive arm in one actor class. The evaluation: what the experiment is, what is measured, the results, the sensitivity to delay, the control on information thirty seconds old, and the threats to validity. Participation rate against parent-order size. The method as the floor that a placement model must clear.

*Length: 15,000 words. Supplemented by `light/SHADOW_ALGORITHM.md`, `sim/README.md` and the patent specifications.*

### 9. Design of scheduled execution on the actor library

*Source: Chapters 7 and 8 and the repository's `light/SHADOW_ALGORITHM.md`, `light/src/PCoord.cpp` and `frame_kaspr/include/frame/som/act/SOM.hpp`. The repository contains the placement layer and no scheduler; the chapter is a design, and nothing in it is measured.*

**9.1 The separation the system already makes.** `PCoord` holds the per-instrument position target and `light22` trades toward it, so the shipped passive placement is the child-order layer under any schedule that writes the target. The design adds the schedule and leaves the placement as Chapter 8 measured it.

**9.2 The scheduler actor.** One `Scheduler` per parent order, whose state is the parent quantity $X$, the horizon $[0,T]$, the schedule function $X(t)$, the executed quantity $x_t$ and the catch-up band. Three schedule functions: TWAP, $X\,t/T$; VWAP, $X\,\hat V(t)/\hat V(T)$ from the volume-curve actor of 9.3; and Almgren–Chriss, $X\,\sinh(\kappa(T-t))/\sinh(\kappa T)$ with $\kappa$ from parameters estimated offline. Handlers: `Timeout`, on which the actor evaluates $X(t)$ and writes the new target into `PCoord`; `Fill`, on which it updates $x_t$; and the parent-order messages that start, amend and cancel the schedule.

**9.3 The volume-curve actor.** `VolumeCurve`, one per instrument, which accumulates the trade feed into the intraday curve over past sessions, holds the estimate $\hat V(t)$ and its error, and answers the scheduler's request. The sessions it uses, the binning, and the treatment of the open and the close.

**9.4 Catch-up and the aggressive arm.** When $x_t$ falls behind $X(t)$ by more than the band, the scheduler sends a marketable `Order` through `SOM` for the shortfall, under the same completion and over-hedge guards as the aggressive arm of `light22`; when ahead, it lowers the target and the passive layer stops placing. The band as the one parameter that trades tracking error against spread paid.

**9.5 Percentage of volume as a fourth schedule.** The control loop of 7.5 as a `Scheduler` whose $X(t)$ is $\rho V_t$ read from the cumulative volume statistic rather than from a function of $t$; the latency of the statistic and the lag of the loop; the comparison this design makes possible between the loop and the following rule of Chapter 8 under one placement layer.

**9.6 Risk, contracts and closure.** Every order from the scheduler or the placement layer passes the risk actor of Chapter 6; the contract on each handler as precondition, postcondition and invariant; the closure check over the message graph that every message sent is handled.

**9.7 The evaluation the design specifies.** The protocol of Chapter 8 on the same sessions: each schedule against its own benchmark, TWAP against the time-weighted price, VWAP against the session's volume-weighted price, Almgren–Chriss against the arrival price; the cost separated into the schedule's and the placement layer's; the tracking error against the band; the quantities recorded. Nothing in the chapter is a measurement of the design.

*Length: 9,000 words, of which 2,000 are the evaluation protocol.*

**Part IV. Systems design.** Chapters 10 to 12: the measurement of the feed and the assignment of actors to threads, the architecture of the system and the method by which parts of its code were generated, and the design of a second system by agents.

### 10. Packets, transactions and queues

*Source: arXiv:2609.32848, 125 pages.*

The analytical framework: the burst-limit throughput result and the exact reduction of a tandem to one server. The measurement: the corpus, the clustering of arrivals, and the simulator. The empirical results: the tails of one thread against a tandem, the effect of grouping packets, and the design equation. The feed itself: the two exchange timestamps, the transactions of the matching engine, and the publisher with its period. The validation of the framework against simulation, and the cross-validation against a live receiver. The rules: where a boundary is made asynchronous, where a stage is cut, where a stateless stage is pooled, and what a cut costs when it does not shorten the slowest stage. Pre-spinning and pre-warming, and why they are not applied. The recommendations the paper closes with.

*Length: 18,000 words, compressed from 125 pages: the theory stated with its results and not its derivations, and about ten of the paper's thirty-six figures. Supplemented by the design-principles article and by `kaspr/perf/*`.*

### 11. Kaspar-HFT architecture and agentic software engineering

*Sources: the architecture article; "Don't Vibe Code. Vibe Architect and Design."; the Binance simulator and global connectivity case studies; and the remaining articles in `substack/`.*

Five sections and twenty-four subsections, as set out in `CHAPTER_PROPOSAL.md`: the architecture; the systems assembled from it, including the live CME trader, replay, and the live simulator on cryptocurrency data; agentic software engineering; venue connectivity for nineteen venues as the case; and what is unresolved in both subjects.

*Length: 14,000 words.*

### 12. Designing a system with agents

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

### 13. Strategy search with a language model

*Source: the LATSS paper, 11 pages, with its Substack article.*

Why a language model asked for a trading strategy returns a fluent answer that fails under backtest, which the paper attributes to structure rather than to scale: the model has no access to ground truth while it reasons, cannot run a backtest, and cannot separate a durable effect from a pattern that fits the history by chance. The method, which does not ask the model what to trade but uses it as the mutation operator in an evolutionary search over programs. The representation: structure as code over a fixed vocabulary of causal indicators, declared separately from the parameters and their ranges. The vocabulary. The fitting of the parameters. The population and the feedback the model receives. The design of the evaluation, and the adjustment for the breadth of the search, since the best of many trials looks better than it is. The rationale for each choice. Two cases: one in which the holdout detected overfitting, and one in which an in-sample edge did not persist. What the cases establish. The limitations the paper states.

*Length: 9,000 words. The method is off the trading path entirely, which is the one position for a language model that the measurements of Chapter 5 admit.*

## Appendices

- **A. Building and running the system.** The clone, the build, the tests, and the configurations used in Chapters 1 and 11.
- **B. The calculus and the proofs.** From Chapter 4.
- **C. What the repository implements.** One table, and the only statement of implementation status in the book; the market maker of Chapter 6 appears in it as a design.
- **D. The actor inventory and the message catalogue.**
- **E. Notation and glossary.**

## Word budget

| Chapter | Words |
|---|---|
| 1. Introduction: Kaspar-HFT and the plan of the book | 17,000 |
| 2. The actor model adapted for HFT | 17,000 |
| 3. The actor model on an FPGA | 16,000 |
| 4. The formal semantics | 9,000 |
| 5. Order-book models, simulators and hardware | 17,000 |
| 6. Market-making models and the design of a market maker | 14,000 |
| 7. Execution algorithms and the cost of execution | 12,000 |
| 8. Passive execution without a model | 15,000 |
| 9. Design of scheduled execution on the actor library | 9,000 |
| 10. Packets, transactions and queues | 18,000 |
| 11. Architecture and agentic software engineering | 14,000 |
| 12. Designing a system with agents | 12,000 |
| 13. Strategy search with a language model | 9,000 |
| Appendices | 10,000 |
| Total | 189,000 |

## Production notes

- **Register and rules.** `STYLE.md` and `REVIEW.md`.
- **Ledgers.** `NUMBERS.csv`, `TERMS.md`, and a sentence ledger per chapter.
- **The repository.** Code references are checked against a fixed tag, named only in Appendix A.
- **Compression.** Chapters 5 and 10 are the two that compress a long source. Each states its results and its measurements and names the paper as the place to read the derivations.
- **Author name.** Cover and title page: Vincent Maciejewski (Mayeski).
- **Superseded.** Earlier revisions are in `superseded/`.
