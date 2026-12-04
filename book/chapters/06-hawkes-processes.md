# Chapter 6. Hawkes processes

> Status tag: [Reviewed]. Stub, not drafted.

## Brief

The decision: how much of the next second's flow is the market's reaction to itself, and what that does to arrival rates, fills and queues. Why Poisson order flow fails. One event type; the branching ratio; several types and the branching matrix. Connecting Hawkes models to the order-book models: intensities as the queue models' arrival rates; from events to prices; forecasting imbalance; execution and market making with exponential kernels and the Markov property; synthetic flow for testing and training; measuring the market by its branching ratio; what a Hawkes model does not answer. Fitting and findings: branching ratios on ES from about 0.7–0.8 to about 1, the background-rate confound, near-criticality. Extensions: state dependence, marks, regimes, kernels. Neural point processes, briefly; the rest in Chapter 8.

**Where it is used.** Execution: Alfonsi and Blanc (2016). Market making: Cartea, Jaimungal and Ricci (2014); Jusselin (2021); the state-dependent quote-placement problem; RL market makers with Hawkes memory. Simulation: Hawkes-driven simulators reproduce the clustering Poisson ones do not; Chapter 3's arrival process is the measured instance.

## Sources

Sources: Zenodo 24782532 §7; arXiv:2609.32848 §3; literature file.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
