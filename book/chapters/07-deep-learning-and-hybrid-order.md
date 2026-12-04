# Chapter 7. Deep learning and hybrid order-book models

> Status tag: [Reviewed]. Stub, not drafted.

## Brief

The decision: whether a learned representation of the book predicts direction better than the signal models, and at what cost in latency (deferred to Chapter 26). Meta-models: learning on top of the classical models; inputs matter more than learners; simple averages are hard to beat. Structural hybrids: the deep queue-reactive model; the state-dependent parallel neural Hawkes process. Deep learning for the book: the three input formats; the measured effect of the input choice (Lucchese, Pakkanen and Veraart 2024); DeepLOB and its family; Transformers did not beat them in independent comparisons; scores fall on new data; label construction, horizon and split decide reported accuracy; tokenisation, state-space models, LOBERT. The synthesis: discriminative deep models are learned analogues of the signal models, working on the same information as imbalance.

**Where it is used.** Execution and market making: as a skew or a gate, never as the fill model. Simulation: not at all; a discriminative model generates nothing. The chapter ends by stating each architecture's per-event inference cost as reported, as the hand-off to Chapter 26.

## Sources

Sources: Zenodo 24782532 §8–10, Table 58; literature file.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
