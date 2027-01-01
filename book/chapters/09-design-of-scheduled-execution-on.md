# Chapter 9. Design of scheduled execution on the actor library

## Brief

**9.1 The separation the system already makes.** `PCoord` holds the per-instrument position target and `light22` trades toward it, so the shipped passive placement is the child-order layer under any schedule that writes the target. The design adds the schedule and leaves the placement as Chapter 8 measured it.

**9.2 The scheduler actor.** One `Scheduler` per parent order, whose state is the parent quantity $X$, the horizon $[0,T]$, the schedule function $X(t)$, the executed quantity $x_t$ and the catch-up band. Three schedule functions: TWAP, $X\,t/T$; VWAP, $X\,\hat V(t)/\hat V(T)$ from the volume-curve actor of 9.3; and Almgren–Chriss, $X\,\sinh(\kappa(T-t))/\sinh(\kappa T)$ with $\kappa$ from parameters estimated offline. Handlers: `Timeout`, on which the actor evaluates $X(t)$ and writes the new target into `PCoord`; `Fill`, on which it updates $x_t$; and the parent-order messages that start, amend and cancel the schedule.

**9.3 The volume-curve actor.** `VolumeCurve`, one per instrument, which accumulates the trade feed into the intraday curve over past sessions, holds the estimate $\hat V(t)$ and its error, and answers the scheduler's request. The sessions it uses, the binning, and the treatment of the open and the close.

**9.4 Catch-up and the aggressive arm.** When $x_t$ falls behind $X(t)$ by more than the band, the scheduler sends a marketable `Order` through `SOM` for the shortfall, under the same completion and over-hedge guards as the aggressive arm of `light22`; when ahead, it lowers the target and the passive layer stops placing. The band as the one parameter that trades tracking error against spread paid.

**9.5 Percentage of volume as a fourth schedule.** The control loop of 7.5 as a `Scheduler` whose $X(t)$ is $\rho V_t$ read from the cumulative volume statistic rather than from a function of $t$; the latency of the statistic and the lag of the loop; the comparison this design makes possible between the loop and the following rule of Chapter 8 under one placement layer.

**9.6 Risk, contracts and closure.** Every order from the scheduler or the placement layer passes the risk actor of Chapter 6; the contract on each handler as precondition, postcondition and invariant; the closure check over the message graph that every message sent is handled.

**9.7 The evaluation the design specifies.** The protocol of Chapter 8 on the same sessions: each schedule against its own benchmark, TWAP against the time-weighted price, VWAP against the session's volume-weighted price, Almgren–Chriss against the arrival price; the cost separated into the schedule's and the placement layer's; the tracking error against the band; the quantities recorded. Nothing in the chapter is a measurement of the design.

## Source

Chapters 7 and 8 and the repository's `light/SHADOW_ALGORITHM.md`, `light/src/PCoord.cpp` and `frame_kaspr/include/frame/som/act/SOM.hpp`. The repository contains the placement layer and no scheduler; the chapter is a design, and nothing in it is measured.

<!-- length: 9,000 words, of which 2,000 are the evaluation protocol. -->

## Sections

- 9.1 The separation the system already makes
- 9.2 The scheduler actor
- 9.3 The volume-curve actor
- 9.4 Catch-up and the aggressive arm
- 9.5 Percentage of volume as a fourth schedule
- 9.6 Risk, contracts and closure
- 9.7 The evaluation the design specifies

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
