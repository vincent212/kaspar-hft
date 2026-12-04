# Chapter 11. Market data in: readers, arbitration, decode and recovery.

## Brief

The ingest chain of the CME handler, actor by actor. Two feeds and their arbitration. Detection of a gap, and recovery from the retransmission and snapshot services. How a recovered book is timestamped so that recovered and live records interleave correctly. What a sequence number counts, and how that differs between venues. Fault injection as the test: dropped, duplicated and reordered messages, a restart, and a join in the middle of a session.

## Sources

`arch_substack/draft_v2.md` §4, §8; `kaspr/README.md`; `mdp3/README.md`; `substack/kaspar_global_connectivity.md`; `sources/substack/high-performance-mailbox.md`.

## Sections

<!-- draft the section list from the brief -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
