# Chapter 11. The asynchronous path: groups, mailboxes, batching, pools

> Status tag: [Implemented, Measured]. Stub, not drafted.

## Brief

Actor groups: N actors, one thread, one mailbox; a round trip at about 90 ns against about 3.4 µs across threads. The mailbox: graceful degradation as the design goal; ring buffer with deque overflow; the ordering predicate; the `last` flag as batching under normal load and recovery under stress; the staleness responsibility split between queue, book and strategy. The mailbox family and the selection criteria; why Kaspar blocks by default; cache pollution and CAS storms; medians against tails. The memory pool: compile-time size deletes size classes, free-list search, splitting, coalescing and fragmentation; three tiers; cache-line alignment; LIFO; the `hasAllocated` asymmetry. Drain-side batching (1.63×) and the pool (2.46× combined; 13.6 M msg/s). The microbenchmark tables on the EPYC 9374F. The C++ and Rust ports and the bridge.

## Sources

Sources: arXiv:2609.21173 (§7.5–7.7, §9); `sources/substack/high-performance-mailbox.md`; `sources/substack/custom-memory-allocator.md`; `~/update_kaspar/ARTICLE_lockfree_tradeoffs.md`; `~/data_between_threads/*.md`; `~/update_kaspar/ARTICLE_actor_systems_cpp_and_rust.md`, `ARTICLE_actors_cpp_rust_merged.md`; `tech_reports/articles/queue_types/*`; `actors/cpp/perf/*`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
