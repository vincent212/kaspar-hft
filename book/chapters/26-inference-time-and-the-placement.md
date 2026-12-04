# Chapter 26. Inference time and the placement of a model

<!-- status: Reviewed, Designed -->

## Brief

The chapter reviews the published inference times of order-book models and the methods by which they are reduced, and designs the placement of a model in the actor graph.

**Inference time against the publisher period.** Order-book modelling is moving from the signal models of Chapters 4–6 to machine learning models (Chapters 7 and 8), and those models are moving to attention. Published inference times of order-book models run from about 25 µs to about 23 ms: DeepLOB 0.25 ms (as published) to 1.31 ms on an RTX 3090; TLOB 2.24 ms on the GPU and 22.8 ms on a CPU at batch one; MLPLOB 2.1 ms on a CPU. The CME publisher period is 7.5 µs and the socket-to-book median about 1 µs. A 1 ms model on the path of every message is more than a hundred publisher periods; in a train of 100 packets the last waits about 98 ms, and if service exceeds the mean gap the queue grows without bound. **The three costs of a slow model**: missed signals (with a 2 ms half-life, 97% of value remains after 100 µs, 18% after 5 ms); orders picked off while the model is still evaluating, which is adverse selection caused by the system's own latency, and the reading of the Shadow latency curve as evidence; message queues that grow. **Why attention and recurrence are slow per event**: sequential dependence in recurrent layers; attention's quadratic cost in the window; memory-bound execution at batch one; kernel-launch and PCIe overheads of 3–10 µs that exceed the compute. The audited numbers that bound what is possible: STAC-T0 at about 24–29 ns, STAC-T1 tick-to-trade at 115 ns to 0.61 µs with trivial logic, STAC-ML LSTMs at about 2–5 µs on FPGAs and 4.7 µs at p99 on a GH200 with a sliding window. Determinism as a risk-control property: a model that is profitable at its mean latency can lose at its p99.

**Placements of a model and the cost of each.**
1. *Take the model off the path.* The model is an actor beside the hot path, reached by asynchronous `send`; it publishes a slowly varying state (a skew, a regime, a gate) that the strategy reads at its last value; staleness is tracked by the message timestamp and the mailbox's `last` flag (Chapter 11). The hot path never waits. This is where every model slower than the period belongs by default, and the chapter says what a model must look like for this to be enough (a horizon well above its latency).
2. *Shrink the model.* Quantisation to 8-bit and below (INT8 1D-CNN on FI-2010 at 57 µs on a Kintex FPGA; ternary-weight transformers with linear attention; high-granularity quantisation reaching sub-microsecond on physics triggers); pruning (a speech LSTM compressed twentyfold with negligible loss); distillation of a transformer into a small MLP, CNN or tree model that fits the path. The evidence from Chapter 7 that inputs matter more than architecture and that transformers did not beat DeepLOB in independent comparisons is the argument that the distilled model loses little.
3. *Compute incrementally.* Sliding-window reuse (the STAC Tacana suite) so that each event costs one step, not a window; state-space models (Mamba) as the recurrent form with constant per-event cost, and the FPGA state-space direction forecaster reported at 247 µs end to end; linear attention. The actor model's `EndOfBurst` cadence is the natural step.
4. *Move the model to hardware.* FPGA inference flows (hls4ml with multi-head and linear attention: a transformer under 2 µs on a VU13P; sub-microsecond transformers for jet tagging at O(100 ns) with high-granularity quantisation and distributed arithmetic; FINN and the QONNX interchange); the capacity bound of programmable logic; inference on the network card (a 1,000-tree model at 1.55 µs on a SmartNIC); accelerators between FPGA and GPU (LightTrader's FPGA-plus-AI-processor design, reported 7–14× over FPGA and GPU baselines on CME data; d-Matrix Corsair; Positron Atlas). What is and is not published: no measured FPGA implementation of DeepLOB, TransLOB or TLOB; the attention accelerators outside finance run at 0.6–0.94 ms per layer on data-centre FPGAs. The model as an FPGA actor in the Chapter 25 framework: a process per layer, `send` between them, the book's events as input lines, a prediction line out across the ring.
5. *Cascade.* A cheap model on the path (imbalance, a tree) gates whether the expensive model's last output is used, or whether an order is sent at all; the expensive model runs beside the path.
6. *Precompute.* Large language models and large transformers never on the path: offline, for features, regimes, strategy search and code (the author's position in the LATSS and "Why LLMs can't trade" posts); their output enters as parameters, not as per-event inference.

**The design of a model actor.** A `ModelActor` contract: in, `EndOfBurst` (or a batch of them); out, `Prediction` with a timestamp and a horizon; placement by configuration among the three positions the actor model offers (inline by `fast_send` when under the period; beside the path by `send` to its own thread or group; on the card as an FPGA actor), chosen by the measured service time against the measured period, exactly as Chapter 12 chooses a decoder's placement. The specification card for a model, which Chapter 27 turns into the decision procedure: predictive horizon, signal half-life, inference latency at batch one with its p99, feature-update latency, data freshness, jitter, resource cost, and incremental out-of-sample value over the model-free floor of Chapter 18. The worked example's event with a 2 ms model's answer arriving after the fill.

**Placement for the market maker, the proprietary trader and the execution desk.** The market maker's skew must be on the path or incremental. The prop trader's signal is the one case where hardware inference may pay, and the chapter says what evidence would show it. The execution desk's participation model runs beside the path, and Shadow needs none.

## Sources

Sources: Zenodo 24782532 §16 (all subsections, Tables 58–60); arXiv:2609.32848 (publisher period, queueing tail); arXiv:2609.18019 §9 (latency curve); `sources/inference-hardware-literature.md`; `sources/papers/latss.pdf` and `sources/substack/latss.md` for the strategy-search use of a language model off the path; the Substack article "Why LLMs Can't Trade" is not in the local sources.

## Sections

<!-- draft the section list from the brief -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
