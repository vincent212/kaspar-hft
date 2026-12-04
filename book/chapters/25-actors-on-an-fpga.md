# Chapter 25. Actors on an FPGA

> Status tag: [Implemented, Measured]. Writer's file; the tag is not printed. Stub, not drafted.

## Brief

The chapter gives the FPGA actor model, the PCIe transport and the MDP3 handler built on them, with the figures measured in RTL co-simulation, in synthesis and against CME's codec, and with the one figure that is an estimate marked as an estimate where it appears. Appendix B records the state of the data path.

The deferral at the hardware boundary. The FPGA model: an actor written in C++ as on the CPU and compiled by high-level synthesis; a process as a free-running `hls::task`; `send` as a write into a single-writer single-reader FIFO; `fast_send` as an inline call the build confines to a group; no pointers, so a reference is a port number plus an id; a pipelined process accepting one message per clock; a round trip in 5 cycles (20 ns at 250 MHz) in RTL co-simulation. The PCIe transport design: 64-byte envelopes; rings where each side writes across the bus and reads only its own memory; sequence number written last; the receiving CPU actor polling from its own mailbox. The MDP3 handler as the answer to rule 5: FeedRx, Igmp, SbeDecoder, Filter, Batcher on the card, FpgaFeed on the CPU; in a clock-by-clock model, work after a packet's last byte never above 8 clocks over 30,044,560 packets. iLink 3 order entry on the card, as a plan. **Measured figures**: placed and routed at 250 MHz under 1% of the XCUX35; decoder output matches CME's codec on 371 million lines; the same source runs in software against a soft card, in C simulation, synthesis and RTL co-simulation. **The unmeasured figure**: the MAC and PCIe DMA are not built, so no wire-to-book latency has been measured; the figure of about 1.5 µs is an estimate and is labelled as one wherever it appears. What the card changes about recovery (Chapter 16): nothing in the rules, everything in where the sequence check runs.

## Sources

Sources: Zenodo 24573048; `mdp3_fpga/DESIGN.md`, `MDP3_PLAN.md`; `actors/fpga/*`; `docs/ILINK_FPGA_PLAN.md`; `~/fpga_actors_article/`, `~/fpga_cpu_article/`, `~/fpga-actors-articles/mdp3.md`; `arch_substack/draft_v2.md` §12.

## Sections

<!-- Draft the section list from the brief. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- -->
