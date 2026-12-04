# Chapter 1. Who needs a microsecond

> Status tag: [Reviewed]. Stub, not drafted.

## Brief

The three businesses that run low-latency systems and what each is optimising.

**Market makers.** Continuously quoting both sides to earn the spread against adverse selection and inventory risk. The largest share of HFT volume (63–72%) and of limit-order traffic (81–86%), with the highest order-to-trade ratios and the lowest latency (Hagströmer and Nordén 2013). Menkveld's (2013) case study: passive in about four of five trades, earning the spread, losing on inventory. Relative latency rank explains large differences in performance, and colocation upgrades change it (Baron, Brogaard, Hagströmer and Kirilenko 2019). What a market maker needs from the system: queue position, fill probability, a skew signal, inventory control, cancel latency, and a risk layer that cannot be bypassed.

**Proprietary traders.** Directional and arbitrage strategies that profit from the trading process. Latency arbitrage quantified: races about once a minute per FTSE 100 symbol, modal duration 5–10 µs, about 20% of volume, a 0.5 basis-point tax, about $5 billion a year in global equities (Aquilina, Budish and O'Neill 2022); the arms race as a prisoner's dilemma and the frequent-batch-auction proposal (Budish, Cramton and Shim 2015). HFTs trade in the direction of permanent price changes with their aggressive orders and are adversely selected on their passive ones (Brogaard, Hendershott and Riordan 2014). What a prop trader needs: tick-to-trade, the signal before the market, a model that fits the latency budget (Chapter 26), and a simulator that does not flatter the signal.

**Execution desks.** Brokers and asset managers executing large parent orders for hedge funds, pension funds and other institutional clients, judged on implementation shortfall (Perold 1988). Optimal scheduling (Almgren and Chriss 2001); measured costs an order of magnitude below the earlier literature on $1.7 trillion of live institutional trades (Frazzini, Israel and Moskowitz 2018); persistence of desk performance (Anand, Irvine, Puckett and Venkataraman 2012). Best-execution obligations and the broker algorithm business. What a desk needs: passive placement that captures the spread without forecasting, participation control, a cost benchmark, and connectivity to every venue the client trades on. This is the business Shadow-PPOV (Chapter 18) is for.

The chapter closes with a map: which parts of the book each reader needs; the one thing all three share, a market-by-order book with queue position (Chapter 15); and the one thing they differ on most, the strategy interface each needs from the same order-management infrastructure (Chapter 20).

## Sources

Sources: `sources/industry-and-market-making-literature.md`; Zenodo 24782532 §1.3, §13.1.

## Sections

<!-- Draft the section list from the brief. Repeat the status tag on any section whose status differs from the chapter's. -->

## Figures

<!-- List figures by file under ../figures/ or mark "to draw". -->

## Open items

<!-- [VERIFY] items, numbers to re-check against the source, decisions pending. -->
