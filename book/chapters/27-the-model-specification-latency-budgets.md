# Chapter 27. The model specification: latency budgets and placement

> Status tag: [Reviewed]. Stub, not drafted.

## Brief

The decision procedure, as arithmetic. Signal half-life against inference latency: the fraction of value remaining at the decision. The period against service time: whether the model may sit on the path at all (Chapter 12's rules applied to a model). The specification card from Chapter 26 filled in for each family of Part II: imbalance and micro-price (nanoseconds, on the path), queue models (microseconds, on the path), Hawkes intensities (incremental, on the path), tree models (microseconds on a card, tens on a CPU), small CNNs (tens of microseconds on a card), LSTMs (single-digit microseconds audited on FPGAs), DeepLOB-class and transformers (hundreds of microseconds to milliseconds; beside the path, distilled, or on hardware with unmeasured trading results). Hardware cannot extend a signal's lifetime: a faster evaluation recovers value only up to what the half-life allows. Which of the three types of traders can afford which row. What a reader measures on their own system before placing a model, with Chapter 13's method.

## Sources

Sources: Zenodo 24782532 §13.4, §16.12–16.13, Tables 58–60; `substack/lob_survey_review.md`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
