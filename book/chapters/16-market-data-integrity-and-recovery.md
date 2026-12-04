# Chapter 16. Market-data integrity and recovery

> Status tag: [Implemented]. Stub, not drafted.

## Brief

A system that processes market data quickly but cannot recover from a missing message is not a trading system. The CME MDP3 path as the worked instance: two feeds (A and B), the `SocketReader` pair, `MsgBuf` as the merge point, arbitration and gap detection in `MessageProcessor`, `RecoveryProcessor`, the snapshot channel, and how a recovered book is timestamped before the live stream that follows it. Sequence numbers: what each counts (per channel, per instrument, per connection), and the venue differences the connectivity work catalogued. The rules the book enforces on every handler: recovery before live, reset before a second recovery, crossed-book checks on transaction time. Fault injection as the test: dropped, duplicated and reordered messages, restarts, joining mid-day; the recovered book must equal the uninterrupted book level by level and in queue order. Stale data: the mailbox's `last` flag and the strategy's clock check (Chapter 11) as the two halves of the answer. Recording and replay as the integrity check of last resort. What the FPGA handler changes and does not change about recovery (Chapter 25).

## Sources

Sources: `arch_substack/draft_v2.md` §4, §8; `kaspr/README.md`; `mdp3/README.md`; `substack/kaspar_global_connectivity.md` (sequence rules, translation rules, fault injection); `sources/substack/high-performance-mailbox.md`; `mdp3_fpga/DESIGN.md`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
