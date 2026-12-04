# Preface

> Status tag: none; front matter. Draft 1, 2026-12-04.

## What this book is about

A trading signal is worth only what survives the chain from the exchange's packet to a filled order. The chain has six links: the state of the limit order book, the representation a model reads from it, the prediction the model makes, the decision that turns the prediction into an order, the place that order takes in a queue, and the execution that follows or does not. Latency acts between the prediction and the execution, and every link can lose information or add uncertainty. The book follows that chain end to end on one open-source system, Kaspar-HFT [@KasparHFT], and backs every design decision with a measurement.

One question organises every chapter: what happens between observing an event in the market and getting a fill. The order-book models of Part II say what can be inferred from the event. The actor model of Part III says how the computation that acts on it is organised, and the threading rules of Chapter 12 say how that computation meets the exchange's timing. The order book of Chapter 15 says whether the order would have filled. Shadow-PPOV, in Chapter 18, is a concrete execution algorithm with a measured answer on a year of data. The market maker of Chapter 19 shows the same architecture serving a different business. The hardware chapters of Part VII show how far the architecture carries onto a card, and where a model is too slow to be on the path at all. Part VIII says how such a system is built and verified when the code is generated rather than written.

## Who it is for

The book is written for quantitative developers, systems engineers and graduate students who can read C++ and have met a limit order book. No prior exposure to the actor model, Hawkes processes, stochastic control or high-level synthesis is assumed; each is introduced where it is first needed, and Appendix E collects the terms. Chapter 1 names the three businesses that run systems of this kind, market makers, proprietary traders and execution desks, and says what each needs from the system. The three recur through the book, and the reading paths below are keyed to them.

## The reference release

Every path, component, number and command that refers to the repository refers to the tag `book-1.0` of Kaspar-HFT. The tag is fixed; the repository is not. Fixes that the text requires are made on the main branch by pull request, and when enough have accumulated the book re-tags and every reference is checked again. Appendix A gives the tag, the clone and the build. A reader who checks out the tag has the system the book describes.

## Status of what is said

The book contains measured results, descriptions of running code, designs that have not been built, and reviews of published work, and it does not let a reader confuse them. Every chapter carries one or more of four tags in its title and its first paragraph, and any section whose status differs from its chapter's repeats the tag.

- **[Measured]** The chapter reports numbers from the papers or from the repository, with the source, the section or table, and the conditions under which they were taken.
- **[Implemented]** The code exists at `book-1.0` and runs. The chapter describes it, and the numbers it gives, where it gives any, are the repository's own.
- **[Designed]** The chapter proposes an architecture on the shipped components, written as a design artifact in the form of Chapter 28. Nothing in it is measured, and its first paragraph says so.
- **[Reviewed]** The chapter reviews published work and states, for each claim, the strength of the evidence behind it, in the four grades the survey uses [@Maciejewski2026survey, §2.3]: an established result, supported directly by a cited study or true by mathematics; an empirical synthesis, drawn by comparing studies none of which tested it directly; a methodological recommendation, argued for rather than proved; and an open hypothesis, plausible on incomplete or conflicting evidence.

Two conventions follow. Every number carries its unit, its source and the conditions that bear on comparing it with another; a number is stated in full once, in the chapter that owns it, and referred to elsewhere by chapter. Every term is defined in one sentence at its first appearance in the book, not in the source it came from; the definition is set in italics and the term is listed in Appendix E.

## A worked example that recurs

One event is followed through the book and made more exact at each return. It is a resting buy order in the E-mini S&P 500 future: the book state when the order is decided, the imbalance and the micro-price read from that state, the prediction they support, the queue position the order takes, the next events in the market, whether the order fills, and what the fill is worth a moment later. Chapter 2 states it first. Chapter 3 shows the packets that carried the events. Chapters 4 and 5 recompute the signal and the fill probability. Chapter 12 times the packet through each topology of the receiving system. Chapter 15 shows the simulator's fill inference on the same order. Chapters 18 and 19 show what a shadow and what the designed market maker would have done at the same moment. Chapter 26 shows how late a model that takes two milliseconds answers relative to the fill. The example is one figure, redrawn in each chapter that returns to it. In the first draft of the book the example uses the stylised values of the survey's running example [@Maciejewski2026survey, §1.2], chosen so that the arithmetic is visible; the production text replaces them with one recorded event from the 2025 ES corpus, extracted once from the replay and used in every return.

## How to read this book

Few readers need all thirty chapters. Four paths through the book serve the three businesses of Chapter 1 and the two kinds of reader. Each path lists its chapters in order; a chapter not on a path is not needed to follow the ones that are.

**The quant path.** Chapters 1, 2, 3, 4 to 8, 15, 18, 19, 20, 26, 27, 30. The reader on this path wants to know what the book tells a model, what the model's output is worth once the order is in a queue, and whether the model can run in time. Chapter 12 is read for its six rules only.

**The systems path.** Chapters 1, 3, 9 to 17, 20, 21, 25, 26, 27, 29, 30. The reader on this path wants the actor model, the measurement method, the threading rules, the market-data and order paths, the live assembly and the card. Chapter 18 is read for the actor structure of the execution layer, and Chapter 5 for what queue position means to the book.

**The execution-desk path.** Chapters 1, 2, 5, 15, 16, 17, 18, 20, 22, 23, 24, 30. The minimum needed to run Shadow-PPOV on a venue, read its slippage report, and connect a new venue.

**Builders of the system.** Everything, in order, with Part VIII last.

## Sources

The book is assembled from the author's publications on the system and the measurements behind it: the actor-model paper and its tick-to-book study [@Maciejewski2026actor]; the formal semantics of synchronous delivery [@Maciejewski2026fastsend]; the measurement study of a year of CME market data and the design principles drawn from it [@Maciejewski2026packets]; the execution paper [@Maciejewski2026shadow]; the hybrid CPU/FPGA paper [@Maciejewski2026fpga]; the survey of order-book models, simulators and hardware [@Maciejewski2026survey]; the repository's documentation at `book-1.0`; and the author's shorter articles on the architecture, on venue connectivity, on the latency-audit agent and on development with generated code. Where a chapter rests on one of these, its first page says which. Numbers and claims that come from other authors' work are cited where they appear, with the strength of their evidence.

## A note on the author's name

The author's name is Maciejewski, pronounced *mah-cheh-YEF-skee*. He writes as Vincent Mayeski on Substack and in the repository's licence, and the cover carries both. The bibliography uses Maciejewski, which is the name on the papers.
