# Chapter 14. The architecture of Kaspar-HFT

> Status tag: [Implemented]. Stub, not drafted.

## Brief

The map of the repository. One large diagram: ingestion, decoding, book construction, strategy, execution, order management, exchange connectivity, monitoring and recording, with every actor placed and every message named. The actor library by role. The ingest chain's two delivery modes by construction. Fan-out by subscription. The one shared-state defect, `QCoord` and `PCoord`, and its correction. Dynamic actors. What each of the three types of traders of Chapter 1 would add to or remove from this graph.

## Sources

Sources: `arch_substack/draft_v2.md` §1, §4, §11; `ACTORS_INVENTORY.md`; `README.md`; `FILE_STRUCTURE.md`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
