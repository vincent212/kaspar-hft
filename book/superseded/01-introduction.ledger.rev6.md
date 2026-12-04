# Sentence ledger: Chapter 1, draft 2

Sections 1.0 (the task and its constraints), 1.6 (Kaspar-HFT) and 1.7 (the plan of the book) were added in draft 2. Their rows follow the three trader sections.

Grades follow the survey's four: established result (E), empirical synthesis (S), methodological recommendation (M), open hypothesis (H). A row marked "abstract" or "via survey" names a source read at second hand.

## 1.1 Three types of traders

| # | Asserts | Source | Grade | Noun phrases (class) |
|---|---|---|---|---|
| 1 | Three types of traders operate systems with microsecond response times; each is named and its activity stated | taxonomy of Hagströmer and Nordén 2013 (market-making against opportunistic) extended with the institutional execution desk, which that literature does not treat | S | electronic market maker, proprietary trader, execution desk, spread, book (1) |
| 2 | Each maximises a different quantity, and the requirements on the system follow from the quantity | the three sections below, each with its own sources | S | objective (1) |
| 3 | The three are not exclusive: one firm may operate in more than one of them | Hagströmer and Nordén 2013 classify firms, not strategies, and report firms doing both (abstract) | S | none |

## 1.2 Electronic market makers

| # | Asserts | Source | Grade | Noun phrases (class) |
|---|---|---|---|---|
| 4 | A market maker quotes both sides continuously and earns the spread | Glosten and Milgrom 1985; Ho and Stoll 1981 | E | spread, quote (1) |
| 5 | Its two risks are adverse selection and inventory | Glosten and Milgrom 1985 (adverse selection); Ho and Stoll 1981 (inventory) | E | adverse selection, inventory (1) |
| 6 | Market-making strategies account for 63 to 72% of high-frequency volume and 81 to 86% of high-frequency limit-order traffic, with higher order-to-trade ratios and lower latency than opportunistic strategies | Hagströmer and Nordén 2013, abstract only; the market is Swedish equities per Baron et al. 2019, footnote 3 | S (abstract only) | order-to-trade ratio, latency (1) |
| 7 | One market maker traded passively in about four of five trades, earning the spread and losing on inventory | Menkveld 2013, as reported in Zenodo 24782532 §13.1 | E (via survey) | none |
| 8 | Relative latency, not nominal latency, accounts for differences in performance between high-frequency firms | Baron et al. 2019, abstract and §5 | E | relative latency, nominal latency (1) |
| 9 | Firms whose latency rank improved through either of two colocation upgrades performed better afterwards | Baron et al. 2019, abstract and §4; sample is the 25 largest Swedish stocks, January 2010 to December 2014 | E | colocation upgrade (1) |
| 10 | Revenue is concentrated among the fastest firms rather than dispersed by competition | Baron et al. 2019, §6 | E | none |
| 11 | What a market maker requires of the system: queue position, fill probability, inventory state, cancel latency, and risk limits outside the strategy | the requirements follow from sentences 4 to 10; the components are Chapters 15, 17 and 20 | M | queue position, fill probability, cancel latency (1) |

## 1.3 Proprietary traders

| # | Asserts | Source | Grade | Noun phrases (class) |
|---|---|---|---|---|
| 12 | Proprietary traders take positions on short-horizon forecasts or on price differences between related instruments | Brogaard et al. 2014 §1; Budish et al. 2015 §1 | E | none |
| 13 | High-frequency aggressive orders trade in the direction of permanent price changes and against transitory pricing errors; high-frequency passive orders are adversely selected | Brogaard et al. 2014, abstract and §1 | E | aggressive order, passive order, permanent price change, transitory pricing error (1) |
| 14 | Races for a stale quote are frequent, brief and account for a large share of volume: 537 per symbol per day on FTSE 100, modal duration 5 to 10 µs, about 20% of volume, top six firms taking over 80% of wins and losses | Aquilina et al. 2022, abstract and §IV.A | E | race (1, that literature's term) |
| 15 | Races account for about one-third of price impact and of the effective spread, impose about 0.5 basis points on trading, and are worth about 5 billion USD a year in global equities; a design that removed them would reduce the cost of liquidity by 17% | Aquilina et al. 2022, abstract | E | price impact, effective spread, cost of liquidity (1) |
| 16 | The competition is in relative speed, so expenditure on it does not fall as the technology improves | Budish et al. 2015, §1 and §5 | E | none |
| 17 | What a proprietary trader requires: tick-to-trade time, a forecast available before the rest of the market acts on the same data, a model whose evaluation fits the time between events, and a simulator whose fills are not optimistic | follows from sentences 12 to 16; the components are Chapters 21, 26 and 15 | M | tick-to-trade (1) |

## 1.4 Execution desks

| # | Asserts | Source | Grade | Noun phrases (class) |
|---|---|---|---|---|
| 18 | An execution desk completes a client's parent order and is judged on implementation shortfall against the decision price | Perold 1988 | E | parent order, implementation shortfall, decision price (1; implementation shortfall defined here) |
| 19 | The scheduling problem trades price impact against the risk of delay | Almgren and Chriss 2001 | E | price impact (1) |
| 20 | Measured costs on 1.7 trillion USD of live executions across 21 markets over 19 years are an order of magnitude below the estimates of the earlier literature | Frazzini et al. 2018, abstract and §1 | E | none |
| 21 | Execution cost persists across adjacent periods at the level of the desk | Anand et al. 2012, abstract | E | none |
| 22 | What a desk requires: passive placement that does not rest on a forecast, control of participation, a cost benchmark computed from the recorded market, and connectivity to the venues the client trades | follows from sentences 18 to 21; the components are Chapters 18, 15 and 24 | M | participation (1) |

## 1.5 Common and divergent requirements

| # | Asserts | Source | Grade | Noun phrases (class) |
|---|---|---|---|---|
| 23 | All three require an order book holding individual orders, because fill probability, adverse selection and a cost benchmark are each a function of the position of an order in its queue | Zenodo 24782532 §13.2, §14.1; Chapter 15 | E | order book, queue (1) |
| 24 | The three differ in what the strategy sends to the order-management components: a pair of quotes and an inventory bound, a signed order on a forecast, or a position target and a participation rate | Chapter 20; arXiv:2609.18019 §7 for the target form | S | position target, participation rate (1) |
| 25 | Latency enters the three objectives differently, and the difference decides which parts of the book serve which reader | sentences 8, 15 and 20; the figure | S | none |

## 1.0 The task and its constraints

| # | Asserts | Source | Grade | Noun phrases (class) |
|---|---|---|---|---|
| 26 | What such a system does: receives the publication stream, reconstructs books, decides, sends orders, records executions and positions | arch_substack/draft_v2.md §1; ACTORS_INVENTORY.md | E | order book, execution, position (1) |
| 27 | A stage whose service time exceeds the interval between messages accumulates a queue bounded only by the arrival sequence | arXiv:2609.32848 §2 (burst-limit throughput), §4 | E | stage, service time (2, defined here) |
| 28 | The matching engine processes consecutive transactions within fractions of a microsecond; the publishing process emits at most one packet per publisher period, about 7.5 µs on the instrument measured | arXiv:2609.32848 abstract, §5.4 | E | publisher period (2, defined here) |
| 29 | A stage below the period never queues on arrivals; above it the wait at p99.99 is about twice the service time at 16 µs and four to five times at 32 µs | arXiv:2609.32848 §4, Corollary 2 | E | none |
| 30 | A book built from incremental messages is wrong in every subsequent level if one message is lost or misordered, with no error raised | arch_substack/draft_v2.md §4; sources/substack/high-performance-mailbox.md | E | none |
| 31 | The value of a resting order is a function of its queue position | Zenodo 24782532 §13.2 | E | queue position (2, defined here) |

## 1.6 Kaspar-HFT

| # | Asserts | Source | Grade | Noun phrases (class) |
|---|---|---|---|---|
| 32 | Language and licence | README.md and LICENSE in the repository | I | none |
| 33 | Every component is an actor in Hewitt's sense, with the definition | Hewitt Bishop Steiger 1973; arch_substack/draft_v2.md §1 | E | actor (1) |
| 34 | A strategy runs unchanged in replay, simulation on live data and live execution; the modes differ in the actors at the two edges of the graph | arch_substack/draft_v2.md §7, Table 3 | I | actor graph (1) |
| 35 | Books are reconstructed order by order; a simulated order is executed when recorded executions reach an order behind it | frame_kaspr/src/OB_SIMULATION.md §3.4 | I | none |
| 36 | Thread mapping and per-boundary delivery mode are configuration | arch_substack/draft_v2.md §3 | I | none |
| 37 | Synchronous dispatch about 9 ns; grouped round trip about 90 ns; cross-core round trip about 3.4 µs, on an AMD EPYC 9374F | arXiv:2609.21173 §9, Table 5 | E | none |
| 38 | Socket-to-book median 0.8 to 1.1 µs on ES, NQ and ZN with decode and book update on the reader thread | arXiv:2609.21173 §10, Table 8 | E | none |
| 39 | 246 ES sessions of 2025; passive +0.0955 and aggressive +0.0952 ticks per contract at zero latency; 0.011 and 0.042 ticks per contract per millisecond of delay | arXiv:2609.18019 Table 3, Table 5 | E | none |
| 40 | KU5P placed and routed at 250 MHz; 20 ns on-card round trip in RTL co-simulation; work after a packet's last byte never above 8 clocks in the clock-by-clock model | Zenodo 24573048 abstract, Table 7, Table 9 | E | none |
| 41 | Gateways for 19 venues generated; Appendix B records what the repository contains | substack/kaspar_global_connectivity.md; Appendix B | I | none |

## 1.7 Plan of the book

| # | Asserts | Source | Grade | Noun phrases (class) |
|---|---|---|---|---|
| 42-50 | The subject of each part and chapter | OUTLINE.md revision 3, part and chapter briefs | M | the terms of each chapter's own subject, each used here only where TERMS.md permits |
