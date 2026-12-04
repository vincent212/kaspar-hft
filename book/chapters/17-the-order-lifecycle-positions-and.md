# Chapter 17. The order lifecycle, positions and risk

> Status tag: [Implemented, Designed]. Writer's file; the tag is not printed. Stub, not drafted.

## Brief

**The lifecycle [Implemented].** `SOM` and the venue order managers; the message set (`Order`, `Cancel` in; `Ack`, `Fill`, `Reject`, `CancAck`, `CancReject` out); client order identifiers unique for the day across restarts; every identifier an order has used; the state machine; partial fills and outstanding quantity. The races, each a scenario in the scripted session because an earlier venue produced it: a fill before its acknowledgement, a fill racing a cancel, a fill after the cancel was confirmed, a venue-initiated cancel, a replay of reports after reconnect, duplicate reports, reports for unknown orders. The iLink 3 and TT FIX sessions; sequence numbers and recovery on the order-entry side; drop copy and the idempotent trade ledger. Position: `PositionManager`, `AddToPos`, `PCoord`, and reconciliation between the internal position and the exchange's.

**Risk [Designed].** The controls a trading system requires: pre-trade order limits, position limits enforced outside the strategy, message-rate limits, self-trade prevention, a kill switch, behaviour on exchange disconnect and reconciliation alarms. The design, as a Chapter 28 artifact: a `RiskGate` actor between every order source and `SOM`, reached by `fast_send` so it costs nanoseconds, holding the limits and the kill state, rejecting rather than forwarding; a `Reconciler` actor fed by drop copy and `PositionManager`; the principle that a strategy cannot bypass the gate because the only path to `SOM` is through it. Contracts in Meyer's form. The distinction between strategy-level controls (guards in the lights) and system-level controls (the gate), and why the second must not be configurable by the first. How it would be tested: fault injection on the order path, as Chapter 16 does on the data path.

## Sources

Sources: `substack/kaspar_global_connectivity.md` (order-entry requirements and test list); `arch_substack/draft_v2.md` §4, §10; `positionman/README.md`; `ilink/README.md`; `ttom/README.md`; `light/SHADOW_ALGORITHM.md` (guards, throttle); `STRATEGY_SIMULATOR_GUIDE.md`.

## Sections

<!-- Draft the section list from the brief. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- -->
