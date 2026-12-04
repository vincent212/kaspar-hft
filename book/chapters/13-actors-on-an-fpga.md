# Chapter 13. Actors on an FPGA

## Brief

High-level synthesis and what it compiles. The requirements of a hybrid data path. The model on the card: processes as free-running tasks, wiring without stored pointers, delivery through hardware queues, groups and inline calls, actors on raw streams, pipelining, one message format for both sides. Communication across PCIe: the rings, the addressing, the transport, the path end to end, the mailbox that polls without a routing thread, receiver transparency across the link, and where the boundary is placed. Verification from a C++ model to register-transfer level. The measured performance on the card.

## Sources

Zenodo 24573048 §2, §4–9; `actors/fpga/

## Sections

<!-- draft the section list from the brief -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
