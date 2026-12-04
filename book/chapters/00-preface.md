# Preface

<!-- front matter -->

This book is about implementing high-frequency trading systems and their architecture. <!-- author's statement of scope, 2026-12-04, set in print register per rule 1f; the author's words were "implementing HFT systems and their architecture, how to do it" --> It is the companion to Kaspar-HFT [@KasparHFT], an open-source trading system and order-book simulator written in C++ and released under the MIT licence at github.com/vincent212/kaspar-hft. Appendix A gives the clone, the build, the test suite and the configurations with which the systems of Chapters 21 to 24 are run.

## Readers

The book is written for quantitative developers, systems engineers and graduate students who read C++ and understand the mechanics of a limit order book. The actor model, Hawkes processes, stochastic control and high-level synthesis are introduced where the text requires them.

## Reading paths

Few readers need all thirty chapters.

- **Quantitative.** Chapters 1–8, 15, 18–20, 26, 27, 30; Chapter 12 for its six rules.
- **Systems.** Chapters 1, 3, 9–17, 20, 21, 25–27, 29, 30; Chapter 18 for the actor structure of the execution layer; Chapter 5 for the models of queue position.
- **Execution.** Chapters 1, 2, 5, 15–18, 20, 22–24, 30.

## Sources

The sources are six published studies of the system and of the measurements taken on it: the actor framework and its tick-to-book latency [@Maciejewski2026actor]; the formal semantics of synchronous delivery [@Maciejewski2026fastsend]; the arrival process of CME market data [@Maciejewski2026packets]; the execution algorithm of Chapter 18 [@Maciejewski2026shadow]; the extension of the framework to an FPGA [@Maciejewski2026fpga]; and the survey of order-book models, simulators and hardware [@Maciejewski2026survey]. Each chapter names its sources on its first page, and results of other authors are cited where they appear.

## The author's name

Maciejewski, pronounced *mah-cheh-YEF-skee*. The author publishes as Vincent Mayeski on Substack and in the repository licence; the bibliography uses Maciejewski, the name on the papers.
