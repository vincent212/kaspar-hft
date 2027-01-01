# Chapter 6. Market-making models and the design of a market maker on the actor library

## Brief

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

## Source

the market-making literature recorded in `sources/industry-and-market-making-literature.md`, and Zenodo 24782532 §6.1.4, §7.3.4, §9.5, §11 and §13.1 for the inputs the order-book models supply. The repository contains no market maker; the chapter states the models and designs the component, and nothing in it is measured.

<!-- length: 14,000 words, of which 8,000 are the models of 6.1 to 6.11 and 6,000 the design and its evaluation. No number in the chapter is a measurement of the design. -->

## Sections

- 6.1 The market maker's problem
- 6.2 Reservation price and optimal spread
- 6.3 Inventory bounds and the closed form
- 6.4 Order flow, adverse selection and a short-term alpha
- 6.5 Latency, competition and model uncertainty
- 6.6 The tick grid and impulse control
- 6.7 Queue-reactive market making
- 6.8 Imbalance, the value of a resting order, and latency
- 6.9 Persistent flow
- 6.10 Reinforcement-learning market makers
- 6.11 What the models require of the system
- 6.12 The market maker against Shadow-PPOV
- 6.13 The design
- 6.14 The evaluation the design specifies

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
