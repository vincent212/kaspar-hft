# Delays in the simulator: how they work, how to set them, how they are tested

This file is for anyone, person or agent, who runs `sim` and has to choose the
latency settings, or who changes the delay code in `frame_kaspr` and has to prove
it still works. The options are listed by `sim/src/sim --help`; this explains
what they do together.

## 1. The clocks

Every CME MDP 3.0 record carries two exchange timestamps:

| clock | field | what it is |
|---|---|---|
| engine time | `transactTime` | when the matching engine processed the event |
| send time | `sendingTime` | when CME's publisher put the packet on the wire |

The gap between them is CME's publishing delay. It is small when the market is
quiet and grows in bursts (measured below, section 5). The simulator uses both:

- **Queue position and matching run on engine time.** Our order races the
  recorded market on `transactTime`, so it gets in front of, or behind, the real
  flow that the engine would have put there.
- **What the strategy sees runs on send time** (`--ob-feed-clock sending`, the
  `sim` default). A light cannot react to a record before CME has published it.

For each record *i* the simulator computes:

```
visible_i = sendingTime_i                      (--ob-feed-clock sending; never before transactTime_i)
          = transactTime_i                     (--ob-feed-clock transact)
seen_i    = max(visible_i + feed, seen_{i-1}) + service      once per packet (one sendingTime)
```

- `feed` is `--ob-feed-delay-us`: the wire from CME to us.
- `service` is `--ob-service-us`: our own feed handler and strategy, reading a
  packet and deciding on it. Our system is a queue after CME's publisher. A burst
  of packets closer together than `service` waits in it. Records of one packet
  (one `sendingTime`) pay the service time once.

Then:

| event | reaches its destination at |
|---|---|
| market data to the lights | `seen_i` |
| our new order at the matching engine | `seen(record it reacted to) + max(40 µs, --ob-delay-us)` |
| our cancel at the matching engine | `seen(record it reacted to) + --ob-cancel-delay-us` |
| our fills, acks and rejects back to us | engine time of the event + `feed` (they come over order entry, not the market-data publisher, and do not pay `service`) |

A cancel can lose the race to a fill. If the order traded before the cancel
arrived, the book answers `CancReject(NOTFOUND)`, and that reject pays the same
`feed` delay as the fill, so it cannot overtake it.

Guards:
- A `sendingTime` more than 1 s after its `transactTime` is a bad stamp. It is
  ignored and the record is visible at its `transactTime`.
- A record time the simulator did not see (for example a timer-driven order
  stamped with a time that is not a record) falls back to `time + feed + service`.
  The first such miss is reported on stderr.

## 2. The options

| option | default in `sim` | meaning |
|---|---|---|
| `--ob-delay-us` | -1 = 1000 µs | one-way wire to the matching engine for new orders. Floor 40 µs |
| `--ob-cancel-delay-us` | -1 = same as `--ob-delay-us` | wire for cancels. Must be >= `--ob-delay-us` |
| `--ob-feed-delay-us` | 1 | wire from CME to us. 0 is allowed (see below) |
| `--ob-feed-clock` | `sending` | `sending`: the lights see a record at its send time. `transact`: at its engine time, the behaviour before this option |
| `--ob-service-us` | 0 | our own per-packet processing time |

The order book's own default clock is `transact`. Only `sim` defaults to
`sending`.

**The feed delay defaults to 1 µs, everywhere.** With 0 our own fill is due at
the same instant as the record that fills it, and it can reach the strategy
ahead of the previous record's market data: the book ends a record's burst only
when the next record arrives, and that record releases our order first
(`OwnFillOrderTest`). Any delay above 0 puts the fill after that record. The
order book's own default is 1 µs as well, so this applies to live and paper
books too: the delay is held on market time, so market data, trade prints,
fills and rejects are released when the next market record at least 1 µs later
arrives. 0 is still allowed and publishes immediately, as before.

With a 0 µs feed delay, `--ob-feed-clock transact` and `--ob-service-us 0`
reproduce the simulator as it was before these options, bit for bit. With the
1 µs default, results differ from builds before this change.

## 3. How to set them

Take each number from a measurement of the setup being simulated, not from a
guess:

- `--ob-feed-delay-us`: one-way latency from CME's publisher to your feed
  handler's socket, for example from your capture timestamps minus `sendingTime`.
- `--ob-service-us`: socket read to decision, per packet, for your feed handler
  and strategy. `kaspr/perf/README.md` measures socket read to book update on
  live CME (ES book p50 1.1 µs, p99 9.9 µs on 2026-10-02). Add your strategy's
  own decision time.
- `--ob-delay-us`: one-way latency from your order gateway to the matching
  engine.
- `--ob-cancel-delay-us`: leave at -1 unless you have measured cancels to be
  slower.

Always keep `--ob-feed-clock sending` for research runs. `transact` lets the
strategy react to a record before CME published it. It exists only to compare
with older results.

### Crossed books and `SIM_UNCROSS`

After each complete transaction the book checks that best bid <= best ask.
- **Not checked inside CME's 17:00–18:00 ET break.** The pre-open book is
  legitimately crossed. Recordings that start at 16:30 ET Sunday hit it on the
  first evening.
- **Elsewhere, logged and counted, never fatal.** A cross there means the
  rebuilt book disagrees with the exchange. It is logged (first 20, then every
  1000th) and the count is printed at shutdown. Check it before trusting a run.
- **`SIM_UNCROSS=1`** (environment variable) runs the books as live does: a book
  still crossed at the end of a transaction is repaired by cancelling the real
  contra orders, and counted. Use it for recordings with a feed or recovery
  fault. The repair waits for the end of the transaction, because CME lists an
  aggressor's resting remainder before the deletes of the orders it filled.

## 4. How it is tested

### Unit tests

```bash
eval "$(mk_kaspr/detect_paths.sh)"
./build.sh -C unit_test/src && cd unit_test/src && ./run_tests --gtest_filter='*Delay*:*OBBook*:*OBLiveBook*'
```

Every test runs on both price-ladder types (`Full`, `Ring1024`). In
`test_ob_delay_queue.cpp`:

| what | tests |
|---|---|
| order and cancel delays | `OurOrderIsWithheldUntilTheDelayHasElapsed`, `OurCancelIsWithheldForTheSameDelay`, `DelayHasAFortyMicrosecondFloor`, `CancelDelayCanBeMadeAsymmetric`, `ACancelFasterThanAnOrderIsRejected`, `TheRoundTripIsFeedPlusOrder` |
| feed delay | `MarketDataIsWithheldThenReleased`, `ReleaseIsKeyedToMarketTimeNotWallClock`, `ACancelAckPaysTheFeedDelay`, `AnExchangeRejectPaysTheSameDelayAsAFill` |
| send-time clock | `VisibleTimeIsTheSendTimeAndNeverEarlier`, `SendingClockWithholdsMarketDataUntilItsSendTime`, `AnOrderLeavesWhenTheLightCouldSeeTheRecord`, `ACancelLeavesWhenTheLightCouldSeeTheRecord`, `ABadSendTimeDoesNotHoldBackEverythingAfterIt`, and the controls `UnderTransactTheSameOrderArrivesOnEngineTime`, `UnderTransactTheSameCancelArrivesOnEngineTime` |
| service queue | `ServiceTimeIsPaidOnceWhenPacketsAreSpacedOut`, `ServiceTimeQueuesInABurst`, `ServiceTimeIsChargedOncePerPacketNotPerRecord`, `AnOrderLeavesWhenOurSystemHasDecided`, `MarketDataIsReleasedWhenOurSystemHasSeenIt` |
| own fills | `OurFillArrivesBeforeThePublicBurstOfTheSameRecord`, `OurFillPaysTheNetworkHopButNotOurServiceTime` |
| defaults and limits | `FeedClockDefaultsToTransact`, `ServiceTimeDefaultsToZero`, `FeedDelayDefaultsToOneMicrosecond`, `SetFeedDelayRejectsNegative`, `ZeroFeedDelayPublishesInlineAndNonZeroDoesNot` |
| order of what the strategy receives | `WithServiceTimeOurFillDoesNotOvertakeOlderMarketData`, `OnTheSendingClockOurFillDoesNotOvertakeOlderMarketData` (`OwnFillOrderTest`) |

`test_ob_book.cpp` covers the crossed-book rules: counted not fatal, not
counted while halted or inside the 17:00–18:00 ET break, and (`OBLiveBookTest`)
the end-of-transaction uncross, and (`NoCrossedQuoteReachesTheStrategiesMidTransaction`)
that no crossed or locked BBO is published while a live book is crossed
mid-transaction.

A new delay test should be shown to fail on broken code. Change the formula it
guards (for example, add `service` to the own-fill release time in
`OB::publish_delayed`), run the test, see it fail, then restore the code.

### Replays on recorded data

The check is the shadow slippage probe (`sim/README.md`, steps 3–5) on real
recordings, with the same seed, one arm at a time:

| arm | `lights.ini` changes from `config_a` (`config_zn` for ZN) |
|---|---|
| passive | `place_rate_bp 50`, `aggr_participation_bp 0` |
| aggressive | `place_rate_bp -1` (passive lights off), `aggr_participation_bp 200` |

```bash
SIM_UNCROSS=1 sim/src/sim --datafile 318.20261227....bin --universe universe.json \
  --contract NQH7 --config cfg/nq_A --probe-size 100 --probe-date 20261228 \
  --probe-out probe.csv --rng-seed 1 --quiet --ob-feed-clock sending   # or transact, --ob-service-us N
sim/scripts/slippage_report.py probe.csv
```

Required before merging a change to the delay code:
1. `--ob-feed-clock transact` gives a `probe.csv` byte-identical to the previous
   build's, with the same `--ob-feed-delay-us`.
2. The crossed-book count is in the pre-open only.
3. Report slippage per arm and build. The aggressive arm's windows line up
   across builds, so compare it window by window. The passive arm's windows
   close when both sides fill, so they shift between builds and need many days.

## 5. Results (ES, NQ, ZN, 2026-12-28)

**CME publishing delay**, `sendingTime - transactTime` per transaction, MBO book
records, 2026-12-29 regular session:

| | transactions | p50 | p90 | p99 | p99.9 |
|---|---:|---:|---:|---:|---:|
| ESH7 | 4.06M | 81 µs | 200 µs | 0.53 ms | 1.8 ms |
| NQH7 | 9.62M | 84 µs | 333 µs | 2.3 ms | 9.6 ms |
| ZNH7 | 1.57M | 145 µs | 2.2 ms | 6.7 ms | 21.7 ms |

It grows with activity. With 89 or more transactions in the same 10 ms, p99 is
about 2 ms on ES and 12–13 ms on NQ and ZN.

**Shadow probe, 2026-12-28, 100 lots a side per 10-minute window**, paired
slippage in ticks (+ = cost). These runs used a 0 µs feed delay, before the
1 µs default. `transact` was byte-identical to the build before these options
on all three contracts, both arms.

| | transact | sending | sending + 50 µs service |
|---|---:|---:|---:|
| NQ aggressive | +0.62 | +1.40 | +1.47 |
| ES aggressive | −0.01 | +0.08 | +0.15 |
| ZN passive | +0.008 | +0.012 | +0.002 |

- NQ aggressive is 0.77 ± 0.45 ticks worse under `sending`, window by window,
  worse in 23 of 39 windows.
- Service time of 5–50 µs adds little next to publishing delays of hundreds of
  µs to ms.
- ZN passive does not move.
- Passive NQ and ES are within noise on one day.
- ZN aggressive filled only 3–5 windows before 12:00, too few to read.
