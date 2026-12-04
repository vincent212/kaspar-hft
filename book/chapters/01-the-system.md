# Chapter 1. The system

## Brief

The scope of the book, the repository it is the companion to, and the reader it assumes. The outline of the book: what each of the eight chapters that follow contains and which publication it comes from, so that a reader can take any one of them on its own. Then the subject of this chapter, which is the system as it is built and run. The three operating modes and what is substituted between them. The components, by directory: the actor framework, the market-data handlers, the order books, the execution layer, the order managers and venue sessions, the position manager, the trade database, the console and monitoring, the simulator. How it is built and tested. The configuration: the universe file, the channel selection, the instrument parameters. A session run end to end, with the commands and the output. What is certified, what is on a development branch, and what is a design.

The outline of the book closes the chapter: Chapter 2, the actor framework and the measurement of its latency, from the paper on adapting the model to this application; Chapter 3, the same framework on a field-programmable gate array and the market-data handler built there; Chapter 4, the formal semantics of the synchronous primitive the two preceding chapters rest on; Chapter 5, the execution algorithm the system ships and what it cost over a year of futures data; Chapter 6, the measurement of a CME feed over more than a year and the rules for assigning actors to threads that follow from it; Chapter 7, the models the literature offers for the book of orders, the simulators in which they are tested, and the hardware on which they run; Chapter 8, the architecture of the system as a whole and the method by which parts of its code were generated, with the gateway software for nineteen venues as the case.

## Source

the repository, `github.com/vincent212/kaspar-hft`, and its seventy-five documents, with the abstracts of the six publications for the closing section.

<!-- length: 16,000 words, of which 2,000 are the scope, the reader and the outline. Sources within the repository: `README.md`, `FILE_STRUCTURE.md`, `ACTORS_INVENTORY.md`, `STRATEGY_SIMULATOR_GUIDE.md`, `actors/README.md` and `actors/cpp/BUILD.md`, `frame_kaspr/src/OB_SIMULATION.md`, `light/README.md` and `light/SHADOW_ALGORITHM.md`, `sim/README.md`, `sim/BINANCE.md`, `sim/CRYPTO.md`, `ilink/README.md`, `ttom/README.md`, `positionman/README.md`, `db/README.md`, `mq0/MQ0_CLIENT_GUIDE.md`, `mtd/README.md`, `mdp3/README.md`, `genschema/README.md`, `unit_test/README.md`, `kaspr/perf/ -->

## Sections

<!-- 1.1 scope, the repository, the reader; 1.2-1.n the system; closing section: the outline of the book -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
