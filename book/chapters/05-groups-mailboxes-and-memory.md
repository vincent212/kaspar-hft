# Chapter 5. Groups, mailboxes and memory.

## Brief

Actor groups: many actors on one thread behind one mailbox, and the measured cost of a round trip within a group against one across cores. The mailbox: the ring buffer with an overflow that preserves order, the flag that reports an empty queue and what an actor does with it, and the five implementations with the conditions under which each is chosen. The memory pool: what a compile-time size removes from an allocator, the three tiers, and the asymmetry between a thread that allocates and a thread that frees. The microbenchmarks, and the C++ and Rust implementations.

## Sources

arXiv:2609.21173 §7.5–7.7, §9; `sources/substack/high-performance-mailbox.md`; `sources/substack/custom-memory-allocator.md`; `~/update_kaspar/ARTICLE_lockfree_tradeoffs.md`; `~/data_between_threads/

## Sections

<!-- draft the section list from the brief -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
