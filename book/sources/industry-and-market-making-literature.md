# Literature: who uses low-latency systems, and market making

First pass, 2026-12-04, from web search and from the LOB survey's bibliography (Zenodo 24782532). "Verified" means the abstract or paper was reached; "snippet" means from search results only and must be checked before citing. Supports Chapter 1 (who needs a microsecond) and Chapter 15 (market making), with cross-references into Chapters 4–7.

## Chapter 1: industry structure and the three businesses

Market makers.
- Hagströmer, B. and Nordén, L. (2013). "The diversity of high-frequency traders." Journal of Financial Markets 16(4): 741–770. Market-making HFTs are 63–72% of HFT volume and 81–86% of limit-order traffic, with higher order-to-trade ratios and lower latency than opportunistic HFTs. (verified via abstract) https://www.sciencedirect.com/science/article/abs/pii/S1386418113000256
- Menkveld, A. J. (2013). "High frequency trading and the new market makers." Journal of Financial Markets 16(4): 712–740. Case study of one HFT market maker on Chi-X and Euronext; passive in about four of five trades; earns the spread, loses on inventory. (verified; also cited in the survey §13.1) https://scispace.com/papers/high-frequency-trading-and-the-new-market-makers-2yeibd4btp
- Baron, M., Brogaard, J., Hagströmer, B. and Kirilenko, A. (2019). "Risk and Return in High-Frequency Trading." Journal of Financial and Quantitative Analysis 54(3): 993–1024. Relative latency explains large differences in HFT performance; colocation upgrades that improve latency rank improve performance. (verified) https://www.cb.cityu.edu.hk/ef/doc/GRU/HFT%202017/Brogaard_HFT_risk_return_20170825.pdf
- Hasbrouck, J. and Saar, G. (2013). "Low-latency trading." Journal of Financial Markets 16(4): 646–679. Defines low-latency activity and measures its effect on spreads, depth and volatility. (snippet) https://pages.stern.nyu.edu/~jhasbrou/Research/lowLatencyTrading/lowLatencyTradingHasbrouckSaarJFM.pdf

Proprietary trading and the speed race.
- Budish, E., Cramton, P. and Shim, J. (2015). "The High-Frequency Trading Arms Race: Frequent Batch Auctions as a Market Design Response." Quarterly Journal of Economics 130(4): 1547–1621. Latency arbitrage as a constant of the continuous limit order book; the arms race as a prisoner's dilemma; frequent batch auctions. (verified) https://www.cramton.umd.edu/papers2015-2019/budish-cramton-shim-hft-frequent-batch-auctions.pdf
- Aquilina, M., Budish, E. and O'Neill, P. (2022). "Quantifying the High-Frequency Trading 'Arms Race'." Quarterly Journal of Economics 137(1): 493–564. Races about once a minute per FTSE 100 symbol, modal duration 5–10 µs, about 20% of volume, about one third of price impact and effective spread, a 0.5 bp tax, about $5 billion a year in global equities. (verified) https://cramton.umd.edu/market-design-papers/aquilina-budish-o'neill-quantifying-the-hft-arms-race.pdf
- Brogaard, J., Hendershott, T. and Riordan, R. (2014). "High-Frequency Trading and Price Discovery." Review of Financial Studies 27(8): 2267–2306. HFT aggressive orders trade in the direction of permanent price changes and against transitory errors; HFT passive orders are adversely selected. (verified) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1928510
- Brogaard, J., Hendershott, T. and Riordan, R. (2019). "Price Discovery without Trading: Evidence from Limit Orders." Journal of Finance 74(4): 1621–1658. (snippet) https://onlinelibrary.wiley.com/doi/abs/10.1111/jofi.12769

Execution desks and transaction cost.
- Perold, A. F. (1988). "The implementation shortfall: Paper versus reality." Journal of Portfolio Management 14(3): 4–9. Delay, execution and opportunity cost against the decision price. (well established) https://en.wikipedia.org/wiki/Implementation_shortfall
- Almgren, R. and Chriss, N. (2001). "Optimal execution of portfolio transactions." Journal of Risk 3(2): 5–39. The impact-against-risk schedule. (well established; cited in the survey)
- Frazzini, A., Israel, R. and Moskowitz, T. J. (2018). "Trading Costs." Working paper. $1.7 trillion of live institutional executions across 21 markets over 19 years; costs an order of magnitude below prior estimates; calibrated impact model. (verified) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3229719
- Anand, A., Irvine, P., Puckett, A. and Venkataraman, K. (2012). "Performance of Institutional Trading Desks: An Analysis of Persistence in Trading Costs." Review of Financial Studies 25(2): 557–598. Desk-level execution costs persist. (verified) https://bpb-us-w2.wpmucdn.com/people.smu.edu/dist/6/414/files/2020/07/Performance-of-Institutional-Trading-Desks-An-Analysis-of-Presistence-in-Trading-Costs-2012.pdf
- Hasbrouck, J. "Transaction costs" (teaching notes, Chapter 8). Decomposition of costs. (snippet) https://pages.stern.nyu.edu/~jhasbrou/Teaching/POST%202015%20Fall/classNotes/STPPTradingCosts.pdf
- Industry: broker algorithm businesses and best-execution obligations. Quantitative Brokers algorithm catalogue (https://www.quantitativebrokers.com/algorithms/); BestEx Research AMS One (2026 press release). Use as illustration of what an execution desk sells, not as citations of fact.

## Chapter 15: market making

Classical microstructure.
- Ho, T. and Stoll, H. R. (1981). "Optimal dealer pricing under transactions and return uncertainty." Journal of Financial Economics 9(1): 47–73. Inventory risk. (well established)
- Glosten, L. R. and Milgrom, P. R. (1985). "Bid, ask and transaction prices in a specialist market with heterogeneously informed traders." Journal of Financial Economics 14(1): 71–100. Adverse selection sets the spread. (well established; the survey's framing for why a model-free passive method should not beat the mid)
- Kyle, A. S. (1985). "Continuous auctions and insider trading." Econometrica 53(6): 1315–1335. (well established)

The control-theoretic line.
- Avellaneda, M. and Stoikov, S. (2008). "High-frequency trading in a limit order book." Quantitative Finance 8(3): 217–224. Reservation price and optimal spread under inventory risk. (well established; cited in the survey §13.1)
- Guéant, O., Lehalle, C.-A. and Fernandez-Tapia, J. (2013). "Dealing with the inventory risk: a solution to the market making problem." Mathematics and Financial Economics 7(4): 477–507. arXiv:1105.3115. (verified) https://arxiv.org/pdf/1105.3115
- Guéant, O. (2017). "Optimal market making." Applied Mathematical Finance 24(2): 112–154. arXiv:1605.01862. General framework, closed-form approximations, single and multi-asset. (verified) https://arxiv.org/pdf/1605.01862
- Cartea, Á., Jaimungal, S. and Ricci, J. (2014). "Buy low, sell high: a high frequency trading perspective." SIAM Journal on Financial Mathematics 5(1): 415–444. Mutually exciting market orders, adverse selection, predictable alpha, closed-form approximations. (verified via survey §7.3.4 and search)
- Cartea, Á., Jaimungal, S. and Penalva, J. (2015). Algorithmic and High-Frequency Trading. Cambridge University Press. (textbook; cited in the survey)
- Fodra, P. and Labadie, M. (2012). "High-frequency market-making with inventory constraints and directional bets." arXiv:1206.4810. (verified) https://arxiv.org/pdf/1206.4810
- Gao, X. and Wang, Y. (2018). "Optimal Market Making in the Presence of Latency." arXiv:1806.05849. (snippet) https://arxiv.org/pdf/1806.05849
- "Market Making with Exogenous Competition" (2024). arXiv:2407.17393. (snippet) https://arxiv.org/pdf/2407.17393
- "Robust Market Making: To Quote, or not To Quote" (2025). arXiv:2508.16588. (snippet) https://arxiv.org/pdf/2508.16588
- "Optimal Liquidity Provision" (2013). arXiv:1309.5235. (snippet) https://arxiv.org/pdf/1309.5235
- Guéant, O. et al. "Algorithmic market making in foreign exchange cash markets with hedging and market impact." arXiv:2106.06974. Active market makers, hedging. (snippet) https://arxiv.org/html/2106.06974v2

The queue-based line.
- Guilbaud, F. and Pham, H. (2013). "Optimal high-frequency trading with limit and market orders." Quantitative Finance 13(1): 79–94. arXiv:1106.5040. Tick-valued spread as a Markov chain; limit orders with uncertain execution; market orders as impulse controls. (verified) https://arxiv.org/abs/1106.5040
- Guilbaud, F. and Pham, H. (2012). "Optimal High Frequency Trading in a Pro-Rata Microstructure with Predictive Information." arXiv:1205.3051. (snippet) https://arxiv.org/pdf/1205.3051
- Huang, W., Lehalle, C.-A. and Rosenbaum, M. (2015). "Simulating and analyzing order book data: The queue-reactive model." JASA 110(509): 107–122. arXiv:1312.0563. (verified; survey §6.3) https://arxiv.org/pdf/1312.0563
- Lu, X. and Abergel, F. (2018). "Order-book modelling and market making strategies." arXiv:1806.05101. Queue-reactive-type model used to derive market-making strategies. (verified) https://arxiv.org/pdf/1806.05101
- Lehalle, C.-A. and Mounjid, O. (2017). "Limit Order Strategic Placement with Adverse Selection Risk and the Role of Latency." Market Microstructure and Liquidity 3(1). arXiv:1610.00261. Imbalance edge for a resting order, eroded by latency. (verified) https://arxiv.org/abs/1610.00261
- Lehalle, C.-A. and Mounjid, O. (2018). "Optimal liquidity-based trading tactics." arXiv:1803.05690. (snippet) https://arxiv.org/html/1803.05690v1
- Lehalle, C.-A. et al. (2023). "Understanding the worst-kept secret of high-frequency trading." arXiv:2307.15599. Imbalance as the HFT signal. (snippet) https://arxiv.org/pdf/2307.15599
- Law, B. and Viens, F. (2019). "Market making under a weakly consistent limit order book model." High Frequency 2(3–4): 215–238. (snippet) https://onlinelibrary.wiley.com/doi/10.1002/hf2.10050
- "A Novel Approach to Queue-Reactive Models: The Importance of Order Sizes" (2024). arXiv:2405.18594. (snippet)
- "Multi-dimensional queue-reactive model and signal-driven models: a unified framework" (2025). arXiv:2506.11843. (snippet)
- Muni Toke, I. (2011). "'Market making' in an order book model and its impact on the spread." In Econophysics of Order-driven Markets. (cited in the survey)

Hawkes-flow market making (survey §7.3.4).
- Cartea, Jaimungal and Ricci (2014), above.
- Jusselin, P. (2021). "Optimal market making with persistent order flow." SIAM Journal on Financial Mathematics 12(3). (cited in the survey)
- Chávez Casillas, J. A. and Gan, ... (2026). State-dependent Hawkes quote placement; tested on LOBSTER against fixed-spread benchmarks with mixed results. (cited in the survey §7.3.4; locate the preprint)
- Acero et al. (2026). RL market maker with learnable exponential filters, trained in a Hawkes-driven market. (cited in the survey §7.3.4; locate the preprint)
- Kumar, P. (2024). "Deep Hawkes process for high-frequency market making." Journal of Banking and Financial Technology. arXiv:2109.15110. Queue position, fill rate, latency and adverse selection in one model. (verified) https://arxiv.org/abs/2109.15110
- "Reinforcement Learning with Hawkes-Structured Networks for Market Making" (2026). arXiv:2610.16524. (verified via survey bibliography) https://arxiv.org/pdf/2610.16524
- "Robust Market Making with Hawkes Order Flow and Price Impact via Adversarial Reinforcement Learning" (2026). arXiv:2609.22785. (snippet) https://arxiv.org/pdf/2609.22785

The learned line (survey §11, Table 50).
- Spooner, T., Fearnley, J., Savani, R. and Koukorinis, A. (2018). "Market making via reinforcement learning." AAMAS. Recorded price-level data, ten equities, estimated back-of-queue position, no impact. (cited in the survey)
- Gašperov, B., Begušić, S., Posedel Šimović, P. and Kostanjčar, Z. (2021). "Reinforcement learning approaches to optimal market making." Mathematics 9(21): 2689. The 22-paper survey: 9 on one replayed path; 13 simulators, 4 calibrated. (cited in the survey)
- Gašperov, B. and Kostanjčar, Z. (2022). "Deep reinforcement learning for market making under a Hawkes process-based limit order book model." arXiv:2207.09951. (cited in the survey)
- Lalor, L. and Swishchuk, A. (2025). Neural Hawkes simulator as RL environment for market making. arXiv:2502.17417. (cited in the survey §9.5)
- Coletta, A. et al. (2023). RL market maker in a GAN simulator learned the generator's behaviour. (cited in the survey)
- Ganesh, S. et al. (2019). "Reinforcement learning for market making in a multi-agent dealer market." (cited in the survey)
- Sadighian, J. (2019). Market-making simulator. (cited in the survey)
- "Market Making with Deep Reinforcement Learning from Limit Order Books" (2023). arXiv:2305.15821. (snippet) https://arxiv.org/pdf/2305.15821
- "Multi-Level Market Making with Reinforcement Learning" (2026). arXiv:2608.18195. Full book, queue positions and past flow in the state; limit and market orders of varying size across levels; inventory control. (verified) https://arxiv.org/abs/2608.18195
- "Reinforcement Learning-Based Market Making as a Stochastic Control on Non-Stationary Limit Order Book Dynamics" (2025, rev. 2026). arXiv:2509.12456. Simulator with clustered arrivals, non-stationary spreads, stochastic sizes. (verified) https://arxiv.org/abs/2509.12456
- "Reinforcement Learning for Trade Execution with Market and Limit Orders" (2025, rev. 2026). arXiv:2507.06345. Execution, not market making; the limit/market allocation framing. (verified) https://arxiv.org/abs/2507.06345
- "Cooperative Multi-Agent Reinforcement Learning for Market Making on Prediction-Market Order Books" (2026). arXiv:2610.26789. (snippet)
- Albers, J., Cucuringu, M., Howison, S. and Shestopaloff, A. Y. "The market maker's ..." (cited in the survey bibliography; complete the reference)
- "Market Informedness and Market-Maker Profitability: The Trade-Off Between Adverse Selection and Price Discovery" (2026). arXiv:2606.05882. (snippet) https://arxiv.org/pdf/2606.05882

Open-source market-making code (for the design section).
- Grosner, M. tribeca: high-frequency market-making crypto platform. (cited in the survey)
- koteyevlev. MarketMakingMLAlgo: market-making backtest on a full order log. (cited in the survey)
- r-irbe/queue-reactive-book: C++20 LOB and queue-reactive market-making simulator. (snippet) https://github.com/r-irbe/queue-reactive-book

## Gaps after the first pass

1. No published market maker evaluated on a queue-position replay of a full year of exchange data with independent order, cancel and feed latencies. The Shadow evaluation set-up (arXiv:2609.18019 §8) is the template, and Chapter 15's design section proposes it.
2. The survey's own market-making coverage is distributed over §6.1.4, §7.3.4, §9.5, §11 and §13; the book collects it in one place and adds the control-theoretic line, which the survey mentions (Avellaneda–Stoikov, Cartea et al.) but does not review.
3. Three survey citations need completing before use: Chávez Casillas and Gan (2026), Acero et al. (2026), Albers et al.
4. Second pass to run: practitioner accounts of market-making P&L decomposition (spread earned against inventory and adverse selection), and the make–take fee literature (e.g. arXiv:1907.11053) if fees enter the design.
