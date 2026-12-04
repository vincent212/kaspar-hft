# Chapter 2. From order-book model to live order

> Status tag: [Reviewed]. Draft 1, 2026-12-04. Assembled from the survey [@Maciejewski2026survey, §1, §2, §13, §19]; worked example in stylised form pending extraction from the 2025 ES corpus.

**[Reviewed]** This chapter states the chain that the rest of the book follows, from the state of the limit order book to the profit or loss of an order, and the three principles the book applies at every link. It separates three problems that the literature often runs together, prediction, execution and simulation, and shows why a forecast that is accurate can be worth nothing once the order it drives is in a queue. It states the worked example that later chapters redraw. Its claims are the survey's, with the strength of evidence the survey assigns them; nothing in this chapter is a new measurement.

## 2.1 The book as data

An electronic market is a continuous double auction. Buyers and sellers submit orders at any moment, and a trade happens whenever a buy price meets a sell price. A *limit order* says buy or sell up to this many lots at this price or better; what cannot trade at once waits in the book, as a *bid* if it buys and an *ask* if it sells. A *market order* trades at once against the waiting orders on the other side and never waits; a limit order priced to trade at once behaves the same way, and both are *aggressive*. An order that waits is *passive*. A *cancel* removes a waiting order and a *modify* changes its price or quantity. The *tick* is the smallest allowed price step; on the E-mini S&P 500 future (ES), the running instrument of this book, it is 0.25 index points.

The *limit order book* is the set of all waiting orders for one instrument. Each side is an ordered map from price to a queue of orders, bids from the highest price down and asks from the lowest up, with a table from order identifier to order so that a cancel finds its order in constant time. The *best bid* is the highest bid price and the *best ask* the lowest ask; the *mid* is halfway between them and the *spread* is their difference. When an aggressive buy arrives, the matching engine trades it against the best ask, then the next price up, until the buy is filled or its limit is reached.

Which waiting order trades first is the venue's *priority rule*. Most venues use *price-time priority*: better prices first, and among orders at one price the one that arrived first. Each price level is then a first-in-first-out queue, and the volume waiting ahead of an order at its price is its *queue position*. The rules for keeping a place matter: on CME Globex, reducing an order's quantity keeps its place, while increasing the quantity or changing the price sends it to the back. Some products allocate pro rata instead; most CME futures match first-in-first-out.

Exchanges publish the book at three levels of detail. Level 1 gives the best bid and ask and their sizes. Level 2, *market by price* (MBP), gives the total size at each of the best few levels. Level 3, *market by order* (MBO), reports every individual order: each addition, execution, cancellation and modification, with an order identifier. Only Level 3 carries order identity and exact queue position; Level 2 carries net changes per update and an estimate of position at best; Level 1 carries neither. The three levels are not equivalent information sets, and a step down the ladder discards something no later model recovers. An execution message on an MBO feed names the waiting order that traded, which is the information a replay needs to know where a simulated order would have stood. Hidden orders produce only trade messages and never enter the book: the book a feed lets anyone build is the displayed book.

At time $t$ an $L$-level description of the book is the table of the $L$ best prices and displayed volumes on each side, $B_t = \{(p^b_{\ell,t}, v^b_{\ell,t}, p^a_{\ell,t}, v^a_{\ell,t})\}_{\ell=1}^{L}$, and the mid and spread are $m_t = \tfrac{1}{2}(p^a_{1,t} + p^b_{1,t})$ and $s_t = p^a_{1,t} - p^b_{1,t}$. In words: the market-by-price view is a table with $L$ rows per side, a price and the lots waiting at it, computed from the order-level book by summing each queue; the mid is the usual single-number price and the spread is what a round trip costs. Both discard most of the book: the distribution of liquidity across levels, the sequence of events that produced the state, and the queue position of any order. Two ES books with the same mid and the same one-tick spread, one with 12 lots at the best ask and one with 900, cost a 100-lot aggressive buyer several ticks apart. Mid and spread do not distinguish them.

Three properties make modelling the book hard. The data are event-driven: orders arrive, execute and cancel at irregular times. The state is high-dimensional even when few levels are observed. The statistics are non-stationary across time of day, instruments, volatility regimes and changes in market structure. A model that performs well for one representation, horizon or market is not, by that fact, a model of order-book dynamics.

## 2.2 The chain

Suppose a model estimates $P(\Delta m_{t,H} > 0 \mid X_t)$, the probability that the mid rises over the next horizon $H$ given everything observable at $t$. That number describes directional predictability. It does not say whether a trader can monetise it. An aggressive buy pays the offer and must overcome the half spread and fees. A passive buy avoids the spread but may never execute, and the event that makes it execute may itself carry information about the next price move. The economically relevant sequence is

$$\text{LOB state} \to X_t \to \hat Y_t \to a_t \to Q^{\text{ahead}}_t \to \text{execution} \to \text{P\&L}. \tag{2.1}$$

In words: the book is turned into the model's inputs $X_t$ (the representation); the model makes a forecast $\hat Y_t$ (the prediction); the forecast becomes a decision $a_t$, to buy, sell, wait or cancel, which is sent as an order; the order takes a place $Q^{\text{ahead}}_t$ in a queue; whether and when it trades depends on that place; and only then is money made or lost. A forecast can be right and still be lost at any later arrow.

The thesis the book takes from the survey is that predictive accuracy is not the natural end point of order-book modelling. The quantity that matters for trading is the expected profit of an action given the market state and the order's place in the queue,

$$E\!\left[\Pi \mid X_t, Q^{\text{ahead}}_t, a_t\right]. \tag{2.2}$$

In words: how much, on average, this particular order will make, given what the book looks like now and where the order would stand in its queue. A model is useful only if the information it extracts survives every arrow of (2.1) to positive out-of-sample value, and latency acts between the prediction and the execution.

A number makes the point. In ES, with a one-tick spread, a classifier is right on the sign of the next mid move 55% of the time, and the typical move is half a tick, 0.125 points. The expected move per trade in the predicted direction is $(0.55 - 0.45) \times 0.125 = 0.0125$ points, while an aggressive entry costs the half spread, 0.125 points, before fees. The expected directional edge is one tenth of the cost of entry. The accuracy is real and the strategy loses money. The same signal used to decide which resting order to keep and which to cancel pays no spread; whether it helps is an execution question, not an accuracy question. The example uses stylised values; the mechanism it shows is general.

## 2.3 Three problems, not one

Three questions arise in order-book research, and the book keeps them apart. Each is a probability or an expectation; the vertical bar reads "given".

$$\text{Prediction:}\quad P(Y_{t+H} \mid X_t) \tag{2.3}$$
$$\text{Execution:}\quad P(\text{Fill} \mid X_t, Q^{\text{ahead}}_t, a_t) \;\text{ or }\; E[\Pi \mid X_t, Q^{\text{ahead}}_t, a_t] \tag{2.4}$$
$$\text{Simulation:}\quad P\!\left(\{X_u\}_{u \in (t, t+H]} \mid X_t\right) \tag{2.5}$$

In words: prediction asks, given what can be seen now, how likely each value of some future quantity is; it is a question about the market, and the trader's own orders play no part in it. Execution asks, given what can be seen, how much volume is ahead of the order and what the trader chose to do, how likely the order is to fill within $H$, or how much it is expected to earn; it is a question about one order, and its answer changes with the action. Simulation asks how likely each whole future path of the market is; a simulator draws sample paths from that distribution, as a weather simulator produces whole plausible tomorrows rather than a forecast of tomorrow's maximum.

Two activities are both called simulation, and the book distinguishes them throughout. *Generative market simulation* draws new paths from a model of (2.5): Hawkes simulators, agent-based markets and generative networks. *Historical replay* draws no paths. It reconstructs the one path that was recorded, event by event, and evaluates the counterfactual outcome of the researcher's own orders against it, an estimate of (2.4) on observed data. Kaspar-HFT is a replay system, not a generative simulator (Chapter 15). The two answer different questions: generative simulation asks whether a model can produce plausible trajectories, including ones never observed; replay asks what would have happened to a particular strategy's orders against one observed trajectory. To decide whether an order would have executed against the historical market, the market does not need to be generated, only reconstructed.

Each model is evaluated against the problem it solves. A Hawkes process can generate realistic clustered order flow without predicting direction; a survival model can give accurate fill probabilities while playing no part in price prediction; a Transformer can predict short-horizon returns without modelling queue dynamics. A metric from one column scores a model on a target it was not built for: directional accuracy says nothing about a Hawkes model, and fill rate says nothing about a classifier.

The three questions are points on a longer ladder. Each level asks for more than the one before, and only the last is a decision.

1. Market state: $P(X_{t+H} \mid X_t)$. Generative models.
2. Price or event: $P(\Delta m_{t,H} > 0 \mid X_t)$. Imbalance, queue imbalance, deep classifiers.
3. Event dynamics: $\lambda_i(t)$, the intensity of each event type given the history. Hawkes and neural point processes.
4. Execution: $P(\text{Fill} \mid X_t, Q^{\text{ahead}}_t, a_t)$. Queue and fill-probability models.
5. Conditional economics: $E[\Pi \mid X_t, Q^{\text{ahead}}_t, a_t]$. Execution value.
6. Policy: $a^*_t = \arg\max_a E[\Pi \mid X_t, Q^{\text{ahead}}_t, a]$. Market making, execution, reinforcement learning.

In words: levels 1 to 3 are about the market and do not involve the trader's order; levels 4 and 5 are about the consequence of a particular order; level 6 chooses the order. Most of the literature reviewed in Part II works at levels 2 and 3. Trading value is decided at levels 4 to 6. The ladder is the survey's synthesis, not an established result, and it is the frame in which Chapters 4 to 8 place each model family.

## 2.4 Signal value and execution value

A passive order placed at $t$ trades only if it is filled, at time $t_F$ and price $p^{\text{fill}}$. Its *mark-out* over horizon $h$ is $R^{\text{fill}}_h = d\,(m_{t_F + h} - p^{\text{fill}})$, with $d = +1$ for a buy and $-1$ for a sell. In words: once the order has traded, look at the mid $h$ seconds later and ask how far it is from the price received, counted positive when it is in the trader's favour. The passive profit is $\Pi^{\text{pass}} = \mathbb{1}_{\text{Fill}}\,(R^{\text{fill}}_h + R^{\text{rebate}})$, where the second term is any liquidity rebate net of fees; if the order never fills the indicator is zero and so is the profit. The profit exists only conditional on execution, which gives the decomposition

$$E[\Pi^{\text{pass}}] = P(\text{Fill})\; E[\Pi^{\text{pass}} \mid \text{Fill}]. \tag{2.6}$$

In words: the average profit of a passive order equals the chance it is filled times the average profit when it is. The identity separates two quantities that a directional forecast conflates: how likely the order is to trade, and how good the trade is when it does.

The decomposition gives tradeability a precise meaning. A directional model estimates the *signal value* $V^{\text{sig}}(X_t) = E[\Delta m_{t,H} \mid X_t]$, the expected price move given what is known. A passive decision is worth its *execution value*

$$V^{\text{exec}}(X_t, a_t) = P(\text{Fill} \mid X_t, a_t)\; E[\Pi^{\text{pass}} \mid \text{Fill}, X_t, a_t], \tag{2.7}$$

which depends on the action through where the order is placed and therefore on its queue position. In words: signal value asks which way the price will go; execution value asks, if the trader acts on that view with this order, how likely it is to trade and how good the trade will be. A model can be excellent at the first and useless at the second.

The two can point in opposite directions. A forecast of a falling price is most confident when the book is already one-sided, a thin bid under heavy selling. That is exactly when a resting buy is most likely to be filled and least likely to be worth having: the fill and the adverse move arrive together. Conditioning on the fill reverses the apparent value of the signal, which is why the book treats $P(\text{Fill} \mid \cdot)$ and $E[\cdot \mid \text{Fill}]$ as separate modelling targets and why evaluation uses the conditional quantities rather than unconditional accuracy. Who earns the execution value in practice is the subject of Chapter 1: the market maker studied by Menkveld traded passively in about four of every five trades, earning the spread while losing on inventory, and across high-frequency firms differences in relative speed explain large differences in performance.

## 2.5 Queue position and adverse selection

A passive order is filled only when everything ahead of it in its queue has been traded or cancelled. The displayed size at its price does not determine its fill probability; the volume ahead of it does. Two resting bids at the same price with 20 and 480 lots ahead of them, and net depletion running at 40 lots per second, reach the front in 0.5 s and 12 s. Both carry the same $P(\Delta m_{t,H} > 0 \mid X_t)$; over a five-second horizon the first almost surely fills and the second almost surely does not. Queue position is a variable in its own right, and Chapter 5 gives the models of it.

Being filled is not always good news. A passive order tends to be filled exactly when someone better informed wants to trade against it, so its fills are on average followed by moves against it. The *adverse selection* of an order that had $q$ lots ahead of it is $\text{AS}(q, h) = -E[R^{\text{fill}}_h - s_{t_F}/2 \mid \text{Fill}, Q^{\text{ahead}}_t = q]$, the expected mid move against the order after it is filled, excluding the half spread it earns. In words: among orders that started with $q$ ahead of them and were filled, it is the average distance the price then moved against them. It is a form of the winner's curse. The conditioning on the fill is essential; without it the quantity measures the unconditional drift of the market rather than the information in the event that the order traded. The classical models make the mechanism explicit: a liquidity provider who trades with a better-informed counterparty loses on average.

Queue position enters both factors of (2.6). A place at the front of a queue is worth more than one at the back, and in the model of Moallemi and Yuan adverse selection increases with queue position, because an order at the end of a long queue tends to be filled only by a large aggressive order, which is more likely to be informed. The direction of the effect is supported by the model; its size is empirical and depends on instrument, tick regime, spread, flow state, horizon and cancellation behaviour. Table 2.1 shows the arithmetic with stylised magnitudes.

**Table 2.1.** The decomposition (2.6) at two queue positions. Values in ticks; fill window and mark-out horizon 10 s; one-tick spread; no rebate. Magnitudes stylised; the ordering of the rows matches the direction found by Moallemi and Yuan (2017).

| Position | $P(\text{Fill} \mid q)$ | $s_{t_F}/2$ | $-\text{AS}(q,h)$ | $E[\Pi^{\text{pass}} \mid \text{Fill}, q]$ | $E[\Pi^{\text{pass}} \mid q]$ |
|---|---|---|---|---|---|
| Front | 0.80 | +0.5 | −0.20 | +0.30 | +0.24 |
| Back | 0.25 | +0.5 | −0.45 | +0.05 | +0.0125 |

A metric that looked only at direction or only at fill rate would rank the two positions without seeing the product.

## 2.6 Latency and the decay of a signal

A prediction at horizon $H$ is useful only if its information survives until the decision is executed. The total latency is the sum of the time to compute the signal, to decide, to transmit the order and for the exchange to process it, $T_{\text{lat}} = T_{\text{signal}} + T_{\text{decision}} + T_{\text{network}} + T_{\text{exchange}}$, as the latency of a processor pipeline is the sum of its stages. A signal whose value decays before $T_{\text{lat}}$ is not economically equivalent to one of the same accuracy with longer persistence; the relevant object is $E[\Pi \mid X_t, T_{\text{lat}}, \text{execution policy}]$, the expected profit given the information, the latency and the rule that maps forecasts to orders.

Let a signal's value decay exponentially with a half-life of 2 ms, so that a fraction $2^{-T_{\text{lat}}/2\,\text{ms}}$ remains after a delay. At 100 µs total latency about 97% of its value remains; at 5 ms about 18% does. The same forecast accuracy yields different economics. Chapter 3 measures the arrival process that sets the receiving system's budget; Chapter 12 derives the threading rules that meet it; Chapters 26 and 27 apply the same arithmetic to a model's inference time.

## 2.7 Three principles and a ladder of baselines

Three principles recur in the book.

**Principle 1. The market is observed, not generated.** Recorded exchange data are the ground truth. A replay simulator reconstructs the historical book from those data; it does not invent market behaviour. The only counterfactual it produces is the execution outcome of the researcher's own orders.

**Principle 2. Complexity is an empirical hypothesis.** Among models that deliver the same out-of-sample economic value, prefer the simplest. Each added layer, in model capacity, in specialised hardware, in the breadth of the search that produced the model, is a hypothesis that it adds value, and must earn incremental out-of-sample economic value that survives realistic execution and the multiple-testing burden of its own selection. The razor is applied to economic value, not to statistical fit: a complex model is not rejected for being complex, but it carries the burden of showing that its extra value is real.

**Principle 3. Representation before architecture.** A more expressive architecture cannot recover information that the representation has discarded. Representations are compared first, and architectures only on the best available representation. The evidence supports the ordering: with the network held fixed, the choice of input decided most of the result in the largest comparison the survey found, where the best order-flow variant was among the best in 89% of cases, the simpler order-flow variant in 22% and raw snapshots in 11%. Summing messages into order flow loses the event types, which no later network recovers.

Principles 2 and 3 fix an order of comparison. A new model has not shown an advantage until it beats each of the following on the same data, label and split: a naive forecast, the most common class or the last known label; a single book feature, queue imbalance or the micro-price; a linear model on order-flow and queue imbalance; a classical model of the same target, a queue model or a Hawkes model; and a small network on the same inputs as the candidate. Only then does the improvement have to survive costs, latency and the queue. Chapter 18 adds the floor that Part V uses for execution: a model-free passive method that computes nothing and follows the flow.

## 2.8 The worked example, first statement

One event is followed through the book. In this draft it is stated with the stylised values of the survey's running example, chosen so that the arithmetic is visible; the production text replaces them with one recorded ES event, extracted once from the replay, and every later return uses the same extraction.

The book at time $t$ has best bid 5000.00 with 29 lots waiting in four orders, best ask 5000.25 with 14 lots in three orders, and deeper levels at 4999.75 and 5000.50. The spread is one tick. A strategy decides at $t$ to rest a buy for one lot at 5000.00.

1. *Representation.* The inputs are the sizes of the five best levels on each side and the recent order flow at the best prices. The bid queue is twice the ask queue.
2. *Prediction.* The imbalance favours a rise; a model puts the probability that the mid is higher one second later at 0.6. Chapter 4 recomputes the imbalance and the micro-price from the levels.
3. *Decision.* The strategy rests rather than crosses: the expected directional edge is a fraction of the half spread, as in Section 2.2, and a passive fill pays no spread.
4. *Queue.* The new order joins the back of the 5000.00 queue with $Q^{\text{ahead}}_t = 29$. Chapter 5 gives the probability from the queue model that it fills within one second, and Chapter 15 shows how the simulator decides the same question from recorded events.
5. *Events.* Sellers trade through the 5000.00 queue; 0.4 s later the executions reach the order. $\tau_F = 0.4$ s, $p^{\text{fill}} = 5000.00$, and since $0.4 \le 1$, the order is filled within the horizon. Chapter 3 shows the packets that carried these events and their spacing.
6. *Mark-out.* One second after the fill the best bid and ask are 4999.75 and 5000.00; the mid is 4999.875 and the buy is worth $4999.875 - 5000.00 = -0.125$ points, half a tick against. The order was filled, and then the price moved against it. The fill and the adverse move arrived together.
7. *What the rest of the book does with it.* Chapter 12 times the packet that carried the first execution through each topology of the receiving system. Chapter 18 shows what a shadow would have placed at the add that preceded the order. Chapter 19 shows what the market maker of Chapter 19 would have quoted on both sides. Chapter 26 shows how late a model that takes 2 ms to evaluate answers relative to the fill.

The example is one figure, redrawn in each chapter that returns to it.

## 2.9 Reading a study

The headline number of an order-book study, an accuracy, an F1 score, a Sharpe ratio, is often compared across papers. The comparison is meaningful only when the studies agree on the conditions that produced the number, and each of the following can change the number on its own with no change to the model: the instrument, exchange, period and trading hours; the tick size, typical spread and depth; the message rate, which makes a horizon of ten events a few milliseconds in one market and minutes in another; the data level; the sampling clock, event or calendar; the horizon and target; the class balance, since a model that always predicts the majority class scores its share; the train-test protocol, since a random split lets the model train on data from after its test period; the costs, latency and execution model; and the number of configurations tried, since the best of many tries looks good by chance. Two reports of 65% accuracy, one on three classes of a Nasdaq Nordic data set and one on two classes of a cryptocurrency pair on a one-second clock, sit on different scales and share almost none of these fields; their equality carries no comparative information.

Six questions can be asked of any paper in the field, including this book: what exactly is predicted, over what horizon and on what clock; what a trivial model scores on the same data; whether the test period was strictly after the training period; how many models or settings were tried before this one was reported; what decision the prediction would drive, and whether that decision was evaluated after spread, fees and latency; and, if the decision uses passive orders, how fills were decided. A fill rule that ignores the queue overstates results, and Chapter 15 says by how much it can.

Not every claim deserves the same confidence, and the book grades its claims as the survey does. An *established result* is supported directly by a cited study or true by mathematics: a linear Hawkes process whose branching ratio is below one has a unique stationary version is a theorem, and no data overturn it. An *empirical synthesis* is drawn by comparing several studies none of which tested it directly: that every published inference time of an order-book model exceeds the *publisher period*, the minimum spacing between consecutive packets from CME's market-data publisher, measured in Chapter 3, rests on measurements made under different conditions, and a new measurement can overturn it. A *methodological recommendation* is argued for, not proved. An *open hypothesis* is plausible on incomplete or conflicting evidence. Every Reviewed chapter names the grade of what it reports.

## 2.10 Position relative to the surveys

The literature has three traditions: econometric and reduced-form modelling of prices, flow and impact, built on the equilibrium models of informed trading; continuous-time point-process and queueing models, Hawkes processes for excitation between event types and queue-reactive and first-passage models for displayed liquidity and its depletion; and machine learning, from hand-built features through convolutional, recurrent, attention and state-space models to pretrained message-level encoders. Existing surveys cover parts of this ground: the book as a trading mechanism and its empirical regularities; machine-learning prediction from the book; generative simulation of order books, classified by method and scored on stylised facts; and large language models as trading agents. Each treats one link of (2.1). The survey this chapter rests on brings the links together around one question, which information extracted from the book survives the complete translation from statistical prediction to executable trading, and uses that question as its criterion for including a work. This book takes the same question and adds the system: the computation that acts on the information, measured, and the hardware it runs on.

## 2.11 What this chapter established

1. The value of an order-book model is the expected profit of an action given the state and the order's queue position, equation (2.2), and that value can be lost at any link of the chain (2.1).
2. Prediction, execution and simulation are three problems with three evaluation criteria; generative simulation and historical replay are different activities, and this book evaluates strategies by replay.
3. The expected profit of a passive order is the probability of a fill times the expected profit given the fill. Signal value and execution value are different quantities and can point in opposite directions.
4. Queue position decides both factors; adverse selection is measured conditional on the fill, and increases with queue position in the one model that treats both effects.
5. Latency acts between prediction and execution; a signal's value at execution is its value at prediction discounted by its half-life over the latency.
6. The market is observed, not generated; complexity must earn its cost in out-of-sample economic value; representations are compared before architectures.
7. The worked example, in stylised form, places a one-lot buy behind 29 lots at the best bid; it fills in 0.4 s and is marked out at half a tick against one second later.
