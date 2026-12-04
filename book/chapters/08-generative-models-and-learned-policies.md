# Chapter 8. Generative models and learned policies

> Status tag: [Reviewed]. Stub, not drafted.

## Brief

The decision: whether a model can answer the fill question directly, and whether a policy learned in a simulator survives the market. Generative mechanisms (neural point processes, the deep queue-reactive model, message generators, the neural Hawkes simulator for market making) as the deep counterparts of the queue and Hawkes models, and the only deep models that can state the chance that an order at this queue position fills within the next second. Reinforcement learning for execution and market making: state, action and reward in each; the 22-paper survey in which 9 trained on one replayed path and only 4 of 13 simulators were calibrated; the five problems specific to order books (replay cannot react, agents fit the simulator, fills are estimated, reward design, non-stationarity); recent multi-level and non-stationary RL market makers.

**Where it is used.** Execution: learned placement policies and the fill rule that decides their results. Market making: the RL market makers and what their environments assumed about queues. Simulation: generative models as simulators, and the warning that a policy is only as robust as the simulator is faithful.

## Sources

Sources: Zenodo 24782532 §7.6, §9, §11–12, Table 50; literature file.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
