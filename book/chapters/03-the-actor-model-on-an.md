# Chapter 3. The actor model on an FPGA

## Brief

High-level synthesis and what it compiles. Why the card answers a problem a thread cannot. The requirements of a hybrid data path. The model on the card: processes as free-running tasks, wiring without stored pointers, delivery through hardware queues, groups and inline calls, actors on raw streams, pipelining of the process step, and one message format for both sides. Communication between host and card: moving data across PCIe, the links, the addressing, the representation of a message on each side, the transport, the path end to end, a mailbox that polls without a routing thread, receiver transparency across the link, non-blocking communication, where the boundary is placed, and how a hybrid system is tested. Verification from a C++ model to register-transfer level. The performance of the framework on the card. The market-data handler as the case: the tail of the software handler, the five actors on the card and the one on the host, the clock-by-clock model, the agreement with the venue's codec, the synthesis result, and what is not built.

## Source

Zenodo 24573048, 45 pages.

<!-- length: 16,000 words. Supplemented by the three FPGA articles, `mdp3_fpga/DESIGN.md` and `MDP3_PLAN.md`, `actors/fpga/ -->

## Sections

<!-- draft the section list from the source's own table of contents -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
