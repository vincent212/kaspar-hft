# Chapter 21. Assembly I: the live CME trader

> Status tag: [Implemented, Measured]. Stub, not drafted.

## Brief

`kaspr::Kaspr`'s constructor in dependency order. The configuration block. The thread map read against Chapter 12: two asynchronous hops, everything between on the reader's thread. The tick-to-book study: 0.8–1.1 µs median socket-to-book on ES, NQ, ZN, with p99 and p99.9; the same path through a decoder thread at about 7 µs. iLink 3 and TT FIX sessions; what CME and TT certification covered. What the probe measured and what it could not see (the NIC, the kernel or Onload path, the wire).

## Sources

Sources: `arch_substack/draft_v2.md` §8; arXiv:2609.21173 §10; `README.md`; `kaspr/perf/*`; `tech_reports/articles/md_latency_article.md`; `ilink/README.md`; `ttom/README.md`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
