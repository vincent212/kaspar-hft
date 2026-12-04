# Chapter 28. Designing systems for generated code

> Status tag: [Reviewed, Implemented]. Stub, not drafted.

## Brief

*Working subtitle, the author's phrase: "Don't vibe code. Vibe architect and design." The chapter title is the sober one; the phrase is the epigraph.*

The traditional lifecycle models and what they assumed about the people performing the phases. What changes when the phases are performed by a generator: context must be written down; cost moves from writing to designing and verifying; the unit of work shrinks to the component. Context against constraints, and why more context can make a wrong implementation more likely. The actor model as the set of constraints; enforce every constraint at the earliest level that can. What a design looks like; closure checking; three levels of correctness. The lifecycle: design, fan out, fan in, measure. The roles (design, contract, implementation, review, test, integration, coverage, performance) and the operator, stated by inputs, outputs and forbidden changes.

**Review, stated carefully.** The claim is not that no one needs to understand a system whose code was generated. It is that line-by-line human review of generated implementation is not a scalable primary correctness mechanism, and that the design gate, the contracts, the tests written from the design, the integration run and the performance measurement answer, separately and mechanically, the questions a reading of the code answered at once. The chapter then says how review works in this lifecycle: what the operator reads (the design, the reports, the acceptance run); what the review role checks against (written rules external to both generator and reviewer); what happens when the mechanical checks are insufficient (a defect that passed every check, or a rule nobody has written, is read by a person, and the remedy is a new rule or test so that case is never read again); and where the residue of human judgment remains (the design, where an error is expensive, and acceptance, where the intent is the only reference). The FORTRAN precedent, with its limits. Prior art and the comparison table. What is still open. The worked examples: Chapter 19's design artifact, Chapter 17's risk design, and Chapter 24's run of the per-actor lifecycle on nineteen venues.

## Sources

Sources: `substack/agentic_sdlc.md`; `substack/agentic_sdlc_outline.md`; `substack/agentic_sdlc_literature.md`; `~/update_kaspar/ARTICLE_ai_rust.md`; figures in `figures/sdlc/`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
