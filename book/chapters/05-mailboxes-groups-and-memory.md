# Chapter 5. Mailboxes, groups and memory

## Brief

Actor groups and the cost of a round trip within one against one across cores. The mailbox: the ring buffer with an ordered overflow, the flag that reports an empty queue, the five implementations and the conditions for each, why the default blocks, and what contention does to a lock-free queue. Batching on the drain side. The memory pool: what a compile-time size removes from an allocator, the three tiers, and the asymmetry between a thread that allocates and one that frees. The microbenchmarks.

## Sources

arXiv:2609.21173 §7.5–7.7, §9; `sources/substack/high-performance-mailbox.md`; `sources/substack/custom-memory-allocator.md`; `~/update_kaspar/ARTICLE_lockfree_tradeoffs.md`; `~/data_between_threads/batching-article.md`, `microsecond-tails-article.md`, `jitter-article.md`; `tech_reports/articles/queue_types/

## Sections

<!-- draft the section list from the brief -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
