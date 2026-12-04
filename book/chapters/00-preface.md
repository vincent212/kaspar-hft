# Preface

> Front matter. Draft 9.

This book is about implementing high-frequency trading systems and their architecture. <!-- author's statement of scope, 2026-12-04, set in print register per rule 1f; the author's words were "implementing HFT systems and their architecture, how to do it" --> It is the companion to Kaspar-HFT [@KasparHFT], an open-source trading system and order-book simulator written in C++ and released under the MIT licence at github.com/vincent212/kaspar-hft. Chapters tagged [Implemented] describe code in that repository; chapters tagged [Designed] describe architectures that are not in it.

Part I states which businesses operate systems of this kind, electronic market makers, proprietary traders and institutional execution desks, and what each requires of such a system; the criterion by which an order-book model is evaluated, fill probability and mark-out conditional on queue position; and the arrival process of the CME market-data feed, measured over a year of NQ packet captures. Part II states what the system is built to compute: the order-book models, from order-flow imbalance and the micro-price through queue and Hawkes models to learned models, each placed by the decision in which it is used, in execution, market making or simulation. Part III gives the computational model: an actor framework with four adaptations for latency, the formal semantics of its synchronous delivery, the rules for assigning actors to threads derived from the measured feed, and the method by which a path through the system is measured. Part IV gives the components of the market-data and order paths: the market-by-order book and the rule by which it decides a simulated order's fills from recorded executions, feed arbitration and recovery, the order lifecycle and venue sessions, and a risk layer as a design. Part V gives the execution algorithm the system ships, Shadow-PPOV, with its evaluation on a year of ES in replay; a market maker designed on the same actors and not built; and the strategy interface. Part VI assembles the actors as a live CME trader, a replay simulator, a live Binance simulator and a generator of venue gateways, each as a case study the reader can run. Part VII carries the actor model onto an FPGA by high-level synthesis and places the inference times of order-book models against the time between consecutive packets of the feed. Part VIII states the constraints under which the system's code is generated and the checks by which it is verified. Part IX lists what remains open.

## Readers

Quantitative developers, systems engineers and graduate students who can read C++ and have met a limit order book. The actor model, Hawkes processes, stochastic control and high-level synthesis are introduced where the text requires them.

## The repository

Appendix A gives the clone, the build, the test suite, the configurations used in Part VI, and the release against which the commands of Part VI were run.

## Status of statements

Each chapter carries one or more of four *status tags* in its title and first paragraph; a section whose status differs from its chapter's repeats the tag.

- **[Measured]** Numbers from the papers or from the repository, with source, section or table, and the conditions of measurement.
- **[Implemented]** Code present in the repository; numbers, where given, are the repository's own.
- **[Designed]** An architecture proposed on the shipped components and not built; no section so tagged contains a measurement.
- **[Reviewed]** Published work, each claim graded as established result, empirical synthesis, methodological recommendation or open hypothesis [@Maciejewski2026survey, §2.3].

Italics mark a term at its definition; Appendix E lists the defined terms.

## Reading paths

- **Quantitative.** Chapters 1–8, 15, 18–20, 26, 27, 30; Chapter 12 for its six rules.
- **Systems.** Chapters 1, 3, 9–17, 20, 21, 25–27, 29, 30; Chapter 18 for the actor structure of the execution layer; Chapter 5 for the models of queue position.
- **Execution.** Chapters 1, 2, 5, 15–18, 20, 22–24, 30.
- **Complete.** All chapters in order, Part VIII last.

## Sources

The actor-model paper and its tick-to-book study [@Maciejewski2026actor]; the formal semantics of synchronous delivery [@Maciejewski2026fastsend]; the measurement study of CME NQ market data [@Maciejewski2026packets]; the execution paper [@Maciejewski2026shadow]; the hybrid CPU/FPGA paper [@Maciejewski2026fpga]; the survey of order-book models, simulators and hardware [@Maciejewski2026survey]; the repository's documentation; and the author's articles on the architecture, venue connectivity, the latency-audit agent and development with generated code. Each chapter names its sources on its first page; results of other authors are cited where they appear, with the grade of their evidence.

## The author's name

Maciejewski, pronounced *mah-cheh-YEF-skee*. The author publishes as Vincent Mayeski on Substack and in the repository licence; the bibliography uses Maciejewski, the name on the papers.
