# Chapter 7. Execution algorithms and the cost of execution

## Brief

**7.1 The cost of executing a parent order.** Implementation shortfall (Perold 1988): the difference between the value of the paper portfolio at the decision price and the value realised, decomposed into the delay cost before the first child order, the execution cost of spread and impact on the filled quantity, and the opportunity cost of the quantity not filled. The arrival price as the benchmark that makes the decomposition; the time-weighted and volume-weighted average prices as the benchmarks that do not. The measured magnitude: Frazzini, Israel and Moskowitz (2018) on 1.7 trillion dollars of institutional trades, an order of magnitude below the earlier estimates; the persistence of desk performance (Anand, Irvine, Puckett and Venkataraman 2012).

**7.2 Scheduling and placement.** Every execution algorithm is two decisions: the schedule, which maps the parent quantity $X$ onto a trajectory $X(t)$ of quantity to be done by time $t$, and the placement, which turns the next increment of the schedule into child orders, each at a price, on a side of the book, in a queue. The schedule is where the literature of this chapter sits; the placement is where the fill and queue models of Part II enter and where Chapter 8 operates. The two are separable in the system because the schedule produces a position target and the placement consumes it.

**7.3 Time-weighted average price.** The schedule $X(t)=X\,t/T$; the child order at each slice; the benchmark it tracks and the one it does not. The result of Bertsimas and Lo (1998) that under linear permanent impact and no risk aversion the even schedule minimises expected cost, which is the case in which TWAP is optimal.

**7.4 Volume-weighted average price.** The schedule $X(t)=X\,\hat V(t)/\hat V(T)$ from a forecast $\hat V$ of the cumulative intraday volume; the estimation of the curve from past sessions, its shape, and its error; the benchmark $\sum p_i v_i / \sum v_i$ over the session and the tracking error against it; the requirement to post ahead of where volume will be. Kissell (2013) for the practice.

**7.5 Percentage of volume.** The target participation rate $\rho$; the control loop that compares the executed quantity $x_t$ with $\rho V_t$ for the cumulative market volume $V_t$ and trades more when behind and less when ahead; the lag of the loop, the aggregate statistic it requires and the latency at which the statistic must be known; its cost as a function of $\rho$; the variant in Chapter 8 in which participation emerges from following individual orders at a bounded rate without the loop.

**7.6 Optimal execution under temporary and permanent impact.** Almgren and Chriss (2001): liquidation of $X$ over $[0,T]$ in $N$ steps; permanent impact $g(v)=\gamma v$ and temporary impact $h(v)=\epsilon\,\mathrm{sgn}(v)+\eta v$ on the rate $v$; the mean–variance objective $E[C]+\lambda\,\mathrm{Var}[C]$; the trajectory in closed form, $x_j = X\,\sinh(\kappa(T-t_j))/\sinh(\kappa T)$ with $\kappa^2 \approx \lambda\sigma^2/\tilde\eta$; the efficient frontier of expected cost against its variance; the limits $\lambda\to0$ (the even schedule) and $\lambda\to\infty$ (immediate execution). What the model reads: $\sigma$, $\gamma$, $\eta$ estimated offline, and $\lambda$ chosen; what it outputs: a trajectory computed before trading begins.

**7.7 Transient impact and resilience.** Obizhaeva and Wang (2013): the book as a block of constant density that a trade consumes and that refills at the resilience rate $\rho$; the optimal trajectory as a block at the start, a block at the end and a constant rate between. Gatheral (2010): the propagator model $S_t = S_0 + \int_0^t f(\dot x_s)\,G(t-s)\,ds$ plus noise, and the constraints on $f$ and $G$ under which no round trip has negative expected cost. Cartea and Jaimungal (2015) and Cartea, Jaimungal and Penalva (2015) for execution with limit and market orders, in which the placement decision enters the control.

**7.8 Learned schedulers and the benchmarks they are judged against.** The reinforcement-learning execution agents of the survey's §11, judged against TWAP, VWAP and the Almgren–Chriss schedule; what their environments assumed about fills; the execution agent in ABIDES that converged to TWAP.

**7.9 What each algorithm requires of the system.** For each of 7.3 to 7.7: the inputs (the clock; the volume curve; the cumulative volume statistic; $\sigma$, $\gamma$, $\eta$; the position and the fills), the period at which each must be refreshed, and the latency each tolerates, in one table against the measurements of Chapters 2 and 10; which of them can run as a schedule computed once, and which run a loop on the path.

## Source

the execution literature, with arXiv:2609.18019 §2 and §3 for the operational account of each method and Zenodo 24782532 §11 for the benchmarks used in the learning literature. No method in the chapter is the author's; Chapter 8 is.

<!-- length: 12,000 words. The models stated by their state, their control and their output; the derivations are in the papers cited. -->

## Sections

- 7.1 The cost of executing a parent order
- 7.2 Scheduling and placement
- 7.3 Time-weighted average price
- 7.4 Volume-weighted average price
- 7.5 Percentage of volume
- 7.6 Optimal execution under temporary and permanent impact
- 7.7 Transient impact and resilience
- 7.8 Learned schedulers and the benchmarks they are judged against
- 7.9 What each algorithm requires of the system

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
