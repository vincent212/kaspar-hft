# Chapter 10. Synchronous delivery: `fast_send`

> Status tag: [Implemented, Measured]. Stub, not drafted.

## Brief

The primitive: the sender's thread takes the receiver's lock, runs the handler inline, returns the reply as a value. Receiver transparency. Cyclic-invocation detection. The family of delivery operations. The three properties, stated and argued informally, proved in Appendix F: isolation, determinism relative to replies, conditional liveness under fair scheduling. The one argument that belongs in the chapter: why send-then-wait cannot replicate `fast_send` when caller and callee share a thread. Soundness of a single global queue, and what it buys for deterministic replay. Mapping onto CPU threads, Rust, FPGAs and (proposed) GPUs. Kept short so a systems reader reaches Part IV without a calculus in the way.

## Sources

Sources: Zenodo 24572807; arXiv:2609.21173 (§7.1–7.4); `actors/cpp/CLAUDE_AGENT_GUIDE.md`; `actors/rust/README.md`.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
