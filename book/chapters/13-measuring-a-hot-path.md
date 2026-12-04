# Chapter 13. Measuring a hot path

> Status tag: [Implemented, Measured]. Stub, not drafted.

## Brief

The methodology the rest of the book relies on, stated once so a reader can apply it to their own system. The quantities: arrival process at the source and its first percentile as the period; service time per stage by number of events per arrival; hop cost of a boundary measured on empty mailboxes; queueing wait regressed on depth as a second estimate of service; cost per event within an arrival; end-to-end median, p99, p99.9 and maximum; decomposition of the tail into service, hop and wait. What to exclude: warm-up, recovery windows. Clocks: the cycle counter, the exchange timestamps, and what each pair can and cannot measure. The probe: timestamps in framework code, not in handlers; a trace identifier that follows causation; compiled out in production; its own cost measured and reported. The present single-path probe in `kaspr/perf` and what it produced (per-message and queue-length results). Operating-system effects: context switches, interrupts, NUMA placement, cache behaviour, allocation, and how each shows up in the tail. Spinning and pinning: measured with and without on the same tape. Reporting: the two tables, and why a median without a tail is not a result.

## Sources

Sources: `substack/kaspar_design_audit_agent.md` §3–4; arXiv:2609.32848 §3, §7, §15; `kaspr/perf/README.md`, `RESULT_per_message.md`, `RESULT_qlen_vs_latency.md`; `tech_reports/articles/md_latency_article.md`; `actors/cpp/perf/*`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
