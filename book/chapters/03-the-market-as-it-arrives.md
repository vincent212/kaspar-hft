# Chapter 3. The market as it arrives: packets, transactions and queues

> Status tag: [Measured]. Stub, not drafted.

## Brief

How a CME feed reaches a receiver. The two exchange timestamps and what each measures. Matching-engine bursts at sub-microsecond spacing; the publisher that emits at most one packet per period, about 7.5 µs on NQ; a burst arriving as a train of one-message packets one period apart. The Hawkes-clustered arrival process, its branching ratio, and why the mean gap says nothing about the load under which a tail forms. The burst-limit throughput theorem and the exact reduction of a tandem to one server, stated informally here and proved in Chapter 12. Cross-validation of the corpus against a live production receiver. **Stated as a property of this feed and this corpus**: the publisher period is a measured property of CME's MDP3 publisher on NQ in the year studied, not a law of matching engines; the chapter says what would have to be re-measured on another venue, and Chapter 16 says how. The worked example's packets.

## Sources

Sources: arXiv:2609.32848 (§1, Part II §3–5, §7, Appendices A–B); `~/rules/design-principles-for-hft-systems.md`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
