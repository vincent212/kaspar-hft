# Chapter 22. Actors on an FPGA.

## Brief

High-level synthesis, and what it compiles. Why the card is the answer to the one rule of Chapter 7 that a thread cannot satisfy. The requirements of a hybrid data path. The model on the card: processes as free-running tasks, wiring without stored pointers, delivery through hardware queues, groups and inline calls, actors on raw streams, pipelining, and one message format for both sides. Communication across PCIe: the rings, the addressing, the transport, the end-to-end path, the mailbox that polls without a routing thread, receiver transparency across the link, and where the boundary is placed. Verification from a C++ model to register-transfer level. The measured performance of the framework on the card.

## Sources

Zenodo 24573048 §2, §4–9; `actors/fpga/

## Sections

<!-- draft the section list from the brief -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
