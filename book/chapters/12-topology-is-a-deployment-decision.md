# Chapter 12. Topology is a deployment decision

> Status tag: [Measured]. Stub, not drafted.

## Brief

A centrepiece chapter. The statement: actor-to-thread mapping and per-boundary delivery mode are properties of the deployment, not the code. The theory: burst-limit throughput, tandem-to-one-server reduction, single thread against tandem under Poisson and under Hawkes arrivals (p99.99 about 2× service at 16 µs, 4–5× at 32 µs). The six rules. **The numerical example**: a measured five-stage pipeline (socket read, decode, book update, strategy, order generation) with its service-time distributions from the repository's probe; then the same pipeline as one thread, as a tandem cut at each of the four boundaries, and with grouped actors; median, p99, p99.9 and throughput for each, from the measurement study's simulator driven by the recorded arrivals. The reader applies the six rules to the table and gets the paper's answer. The design flow: write actors, test by message, wire conveniently, measure, flip one boundary, keep it if the pair improves. Why frameworks that bind delivery mode into the receiver's type push operators to commit early. The worked example's packet timed through each topology.

## Sources

Sources: arXiv:2609.32848 (Part I §2, Part II §4, §6, Part III §9–12, §13); `arch_substack/draft_v2.md` §3; arXiv:2609.21173 §10–11; `~/rules/design-principles-for-hft-systems.md`; `kaspr/perf/*`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
