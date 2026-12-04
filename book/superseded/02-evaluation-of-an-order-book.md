# Chapter 2. Evaluation of an order-book model

<!-- status: Reviewed -->

A model of a limit order book is fitted and scored on a prediction, and is deployed to decide an order. The two activities are separated by five transformations, and the quantity that decides whether the model is worth deploying is defined only after the last of them. The quantity is stated below, distinguished from predictive accuracy, and followed by the conditions under which two reported results about it may be compared. The account is the synthesis of a survey of the field [@Maciejewski2026survey], which cites 441 works, and the claims taken from it carry that survey's grades: an established result, an empirical synthesis, a methodological recommendation or an open hypothesis.

## 2.1 What a model is asked to produce

Six quantities can be asked of a model of the book, and they form a sequence in which each requires more than the one before. The first three concern the market alone. The state of the book at a future time, $P(X_{t+H} \mid X_t)$, is what a generative model produces. The direction of the next price movement, $P(\Delta m_{t,H} > 0 \mid X_t)$, is what order-flow imbalance, queue imbalance and the deep classifiers of Chapter 7 produce. The intensity of each type of event given the history, $\lambda_i(t)$, is what the point processes of Chapter 6 produce.

The last three concern an order of one's own. The probability that a resting order is executed within a horizon, $P(\mathrm{Fill} \mid X_t, Q^{\mathrm{ahead}}_t, a_t)$, depends on the action $a_t$ and on the volume $Q^{\mathrm{ahead}}_t$ resting ahead of the order at its price. The expected profit of that order, $E[\Pi \mid X_t, Q^{\mathrm{ahead}}_t, a_t]$, depends on the same arguments. The policy, $a^*_t = \arg\max_a E[\Pi \mid X_t, Q^{\mathrm{ahead}}_t, a]$, selects the action.

Most of the literature reviewed in Chapters 4 to 8 produces the second and third of the six. The quantity that decides the value of a deployed model is the fifth, and the sixth is what an execution algorithm or a market maker implements. The ordering is the survey's synthesis rather than an established result [@Maciejewski2026survey, §1.5], and it is the frame in which each model chapter places the family it treats.

## 2.2 The transformations between a forecast and a profit

Between the state of the book and the profit or loss of an order there are five transformations:

$$\text{book state} \;\to\; X_t \;\to\; \hat Y_t \;\to\; a_t \;\to\; Q^{\mathrm{ahead}}_t \;\to\; \text{execution} \;\to\; \Pi. \tag{2.1}$$

The book is reduced to the model's inputs $X_t$, which is the choice of representation; the inputs produce a forecast $\hat Y_t$; the forecast produces a decision $a_t$, which is to buy, to sell, to wait or to cancel; the order that decision sends attains a queue position $Q^{\mathrm{ahead}}_t$; whether and when it is executed follows from that position and from the subsequent flow; and the profit or loss is defined only after the execution. Each transformation can destroy information, and latency acts between the forecast and the execution.

Accuracy at the second transformation does not survive the fourth by itself. In a market with a one-tick spread, a classifier that is correct on the sign of the next mid movement 55% of the time, where the movement is half a tick, produces an expected movement in the predicted direction of

$$(0.55 - 0.45) \times 0.125 = 0.0125 \text{ points},$$

while an aggressive entry pays the half spread of 0.125 points before fees. The expected directional advantage is one tenth of the cost of entry, so the strategy loses money although the accuracy is real. The same forecast used to decide which of several resting orders to keep and which to cancel pays no spread, and whether it is then valuable is a question about executions rather than about accuracy. The arithmetic uses stylised values [@Maciejewski2026survey, Example 1.2]; the conclusion does not depend on them.

## 2.3 Prediction, execution and simulation

Three questions are asked in this literature, and they have three answers and three evaluation criteria.

$$\text{Prediction:} \quad P(Y_{t+H} \mid X_t) \tag{2.2}$$
$$\text{Execution:} \quad P(\mathrm{Fill} \mid X_t, Q^{\mathrm{ahead}}_t, a_t), \quad E[\Pi \mid X_t, Q^{\mathrm{ahead}}_t, a_t] \tag{2.3}$$
$$\text{Simulation:} \quad P\big(\{X_u\}_{u \in (t,\,t+H]} \mid X_t\big) \tag{2.4}$$

Prediction concerns the market and does not involve the trader's order. Execution concerns one order and its answer changes with the action taken. Simulation concerns the whole path of the market over an interval, from which a simulator draws realisations.

Two activities are called simulation, and a result means something different in each. A generative simulator draws paths from a model of (2.4), as the Hawkes simulators of Chapter 6, the agent-based markets and the generative networks of Chapter 8 do. A historical replay draws no paths: it reconstructs the one path that was recorded, event by event, and evaluates the counterfactual outcome of the researcher's own orders against it, which is an estimate of (2.3) on observed data. The two answer different questions. A generative simulator is asked whether a model produces plausible markets, including markets never observed; a replay is asked what would have happened to a particular strategy's orders in the market that did occur. Deciding whether an order would have been executed against the recorded market requires that the market be reconstructed, not that it be generated, and Kaspar-HFT is a replay (Chapter 15).

A criterion belonging to one of the three questions scores a model on a target it was not fitted to. Directional accuracy says nothing about a point process fitted to event times, whose criterion is the likelihood of the observed times and the residual test that follows from rescaling them. Fill rate says nothing about a classifier of price direction, whose criterion is a proper score and then the profit of the decision taken on it. A survival model that gives accurate fill probabilities may play no part in predicting direction at all [@Maciejewski2026survey, §1.5, Table 2].

## 2.4 Signal value and execution value

A passive order placed at $t$ is executed only if it is reached, at a time $t_F$ and a price $p^{\mathrm{fill}}$. Its mark-out over a horizon $h$ is

$$R^{\mathrm{fill}}_h = d\,\big(m_{t_F + h} - p^{\mathrm{fill}}\big), \tag{2.5}$$

with $d = +1$ for a purchase and $d = -1$ for a sale, so that a positive value is a movement in the order's favour. The profit of the order is $\Pi^{\mathrm{pass}} = \mathbb{1}_{\mathrm{Fill}}\,(R^{\mathrm{fill}}_h + R^{\mathrm{rebate}})$, where the second term is any rebate net of fees, and the indicator is zero when the order is never executed. The profit exists only conditional on execution, which gives

$$E[\Pi^{\mathrm{pass}}] = P(\mathrm{Fill})\; E[\Pi^{\mathrm{pass}} \mid \mathrm{Fill}]. \tag{2.6}$$

Equation (2.6) separates two quantities that a directional forecast conflates. A directional model estimates the *signal value*,

$$V^{\mathrm{sig}}(X_t) = E[\Delta m_{t,H} \mid X_t], \tag{2.7}$$

the expected movement of the mid given what is observable. A passive decision is worth its *execution value*,

$$V^{\mathrm{exec}}(X_t, a_t) = P(\mathrm{Fill} \mid X_t, a_t)\; E\big[\Pi^{\mathrm{pass}} \mid \mathrm{Fill}, X_t, a_t\big], \tag{2.8}$$

which depends on the action through the price at which the order is placed and therefore through the queue position it attains. A model can estimate (2.7) well and (2.8) badly.

The two can have opposite signs. A forecast that the price will fall is most confident when the book is already one-sided, with a thin bid under heavy selling. That is the state in which a resting purchase is most likely to be executed and least likely to be worth having, because the execution and the adverse movement arrive together. Conditioning on the execution therefore reverses the apparent value of the forecast, which is why $P(\mathrm{Fill} \mid \cdot)$ and $E[\,\cdot \mid \mathrm{Fill}]$ are treated as separate modelling targets throughout Chapters 4 to 8, and why an evaluation uses the conditional quantities rather than unconditional accuracy [@Maciejewski2026survey, §13.1.1].

## 2.5 Queue position and adverse selection

Under price-time priority a resting order is executed only once the volume ahead of it at its own price has been removed by executions or cancellations, so the displayed size at a price does not determine the probability that an order resting there is executed. Two bids at one price with 20 and 480 lots ahead of them, where the volume ahead is being removed at 40 lots a second, reach the front of the queue in 0.5 s and in 12 s. Both carry the same $P(\Delta m_{t,H} > 0 \mid X_t)$, and over a horizon of five seconds the first is executed and the second is not. Queue position is therefore a variable in its own right, and the models that give the distribution of the time to execution are the subject of Chapter 5.

Execution is not by itself a favourable event. A resting order is executed when a counterparty wishes to trade against it, and a counterparty with better information wishes to trade against it when doing so is profitable, so the executions a resting order obtains are followed on average by movements against it. For an order that had $q$ lots ahead of it when placed, the adverse selection over a horizon $h$ is

$$\mathrm{AS}(q, h) = -E\Big[R^{\mathrm{fill}}_h - \tfrac{s_{t_F}}{2} \;\Big|\; \mathrm{Fill},\, Q^{\mathrm{ahead}}_t = q\Big], \tag{2.9}$$

the expected movement of the mid against the order after its execution, excluding the half spread $s_{t_F}/2$ that the order earns. The conditioning on the execution is essential: without it the quantity measures the unconditional drift of the market rather than the information carried by the fact that the order traded. The classical models make the mechanism explicit, a liquidity provider trading with a better-informed counterparty losing on average [@Glosten1985; @Kyle1985].

Queue position enters both factors of (2.6), and in the one model that treats both effects together it enters them in the same direction. Moallemi and Yuan [-@Moallemi2017] find that a position at the front of a queue is worth more than one at the back, with adverse selection increasing in the volume ahead, because an order at the end of a long queue is reached only by a large aggressive order, which is more likely to be informed; for some large-tick United States stocks they estimate the difference in value between the front and the back to be comparable to the spread. The direction of the effect is established in their model, and its magnitude is an empirical quantity that depends on the instrument, the tick regime, the spread, the state of the flow, the horizon and the cancellation behaviour of the other participants. Table 2.1 gives the arithmetic of (2.6) at two positions with stylised magnitudes.

**Table 2.1.** The decomposition (2.6) at two queue positions. Values in ticks, with a one-tick spread, no rebate, a ten-second horizon for the execution and a ten-second mark-out. The magnitudes are stylised; the ordering of the two rows is the direction found by Moallemi and Yuan [-@Moallemi2017]. From [@Maciejewski2026survey, Example 13.2].

| Position | $P(\mathrm{Fill} \mid q)$ | $s_{t_F}/2$ | $-\mathrm{AS}(q,h)$ | $E[\Pi^{\mathrm{pass}} \mid \mathrm{Fill}, q]$ | $E[\Pi^{\mathrm{pass}} \mid q]$ |
|---|---|---|---|---|---|
| Front | 0.80 | +0.5 | −0.20 | +0.30 | +0.24 |
| Back | 0.25 | +0.5 | −0.45 | +0.05 | +0.0125 |

A criterion that examined the probability of execution alone, or the profit given execution alone, would order the two positions without reaching the product that decides between them.

## 2.6 The delay between the forecast and the execution

A forecast at a horizon $H$ is useful only if what it says is still true when the order it produces reaches the venue. The delay is the sum of the time to compute the signal, the time to decide, the time to transmit the order and the time the venue takes to process it, and the quantity that matters is not $E[\Delta m_{t,H} \mid X_t]$ but $E[\Pi \mid X_t, T_{\mathrm{lat}}, \text{policy}]$, the expected profit given the information, the delay and the rule that maps forecasts to orders.

The magnitude of the loss follows from the rate at which the information decays. For a signal whose value decays exponentially, halving every 2 ms, the fraction remaining after a delay $T_{\mathrm{lat}}$ is $2^{-T_{\mathrm{lat}}/2\,\mathrm{ms}}$: about 97% at a delay of 100 µs and about 18% at 5 ms. Two forecasts of equal accuracy therefore have different economics at different delays, which is the reason that the evaluation time of a model is part of its specification and not an implementation detail (Chapters 26 and 27), and the reason that the service time of every stage is compared against the interval between the exchange's packets (Chapters 3 and 12).

## 2.7 Three principles

Three principles follow from the preceding sections and are applied throughout the chapters on models.

**The market is observed, not generated.** Recorded exchange data are the reference. A replay reconstructs the historical book from them and does not invent market behaviour; the only counterfactual it produces is the outcome of the researcher's own orders.

**Complexity is an empirical hypothesis.** Among models that deliver the same out-of-sample economic value, the simplest is preferred. Each addition, whether in the capacity of the model, in specialised hardware, or in the breadth of the search that produced the model, is a hypothesis that the addition is valuable, and it is to be judged on incremental out-of-sample economic value that survives realistic execution assumptions and the multiple-testing burden of its own selection. The principle is applied to economic value and not to statistical fit: a complex model is not rejected for being complex, but it carries the burden of showing that what it adds is real.

**Representations are compared before architectures.** A more expressive architecture does not restore information that the representation has discarded, so representations are compared first and architectures only on the best representation available. The evidence is for the ordering. With the architecture of the network unchanged, the choice of input decided most of the result in the largest comparison the survey found, in which the best order-flow variant was among the best inputs in 89% of cases, a simpler order-flow variant in 22% and raw snapshots in 11% [@Lucchese2024, as reviewed in @Maciejewski2026survey, §10.2.3]. Summing messages into an order-flow aggregate discards the types of the events, which no subsequent network recovers.

An order of comparison follows from the second and third principles. A model has not demonstrated an advantage until it has been compared, on the same data, the same label and the same split, with a naive forecast, with a single feature of the book, with a linear model on order-flow and queue imbalance, with a classical model of the same target, and with a small network on the same inputs; and until the improvement has survived costs, the delay and the queue. Chapter 18 adds one further comparison for execution, a passive method whose placement decision uses no model at all.

## 2.8 The conditions under which two results may be compared

A study of an order-book model reports a headline number, an accuracy, an $F_1$ score or a Sharpe ratio, and those numbers are compared across studies. The comparison carries information only when the studies agree on the conditions that produced them, and each of the following changes a headline number with no change to the model: the instrument, the venue, the period and the hours of the session; the tick size, the typical spread and the depth; the rate of messages, which makes a horizon of ten events a few milliseconds in one market and minutes in another; the level of the data; the sampling clock, whether events or seconds; the horizon and the definition of the target; the balance of the classes; the division into training and test periods; the treatment of costs, delay and execution; and the number of configurations tried before the reported one.

Two of these are worth stating as cases. On a large-tick instrument at a short horizon, a three-class target in which 80% of samples are labelled unchanged is scored at 80% by a model that ignores its input and answers unchanged every time, while a model that is right about some of the movements a trader cares about may score 75% and be the better model; accuracy alone cannot distinguish them, and a balanced measure or the confusion matrix can. And two reports of 65% accuracy, one on a three-class target over five Nordic equities and one on a two-class target over a cryptocurrency pair sampled once a second, sit on different scales and share almost none of the conditions above, so their equality carries nothing [@Maciejewski2026survey, §2.4].

Six questions settle how far a published result may be read as evidence of trading value: what exactly is predicted, over what horizon and on what clock; what a trivial model scores on the same data; whether the test period was strictly after the training period; how many models or settings were tried before the reported one; what decision the forecast would drive, and whether that decision was evaluated after the spread, the fees and the delay; and, where the decision rests orders, how executions were decided, since a rule that executes an order when the price reaches its level overstates the result by the margin that Chapter 15 measures.

## 2.9 Position relative to existing surveys

Four bodies of review cover parts of this ground. The empirical regularities of order books and the models proposed to explain them are surveyed by Gould and co-authors [-@Gould2013]. Prediction from the book by machine learning has its own reviews. The simulation of order books by generative models is surveyed by Jain and co-authors [-@Jain2024], classified by method and scored on the stylised facts the simulators reproduce. Language models as trading agents have a recent literature of their own. Each treats one of the transformations of (2.1). The survey on which this chapter rests takes the whole of (2.1) as its subject and uses it as the criterion for including a work, which is that the work bears on one transformation: the representation, the forecast, the calibration, the decision, the queue position, the execution, the simulation, the inference hardware or the economic value [@Maciejewski2026survey, §1.8].

What the present account adds is the system. The criterion stated above requires an order-level reconstruction of the book in which an order holds a queue position, a replay in which that order is executed by recorded events, a delay that is measured rather than assumed, and an execution algorithm against which a model's incremental value can be computed. Those are components, and the chapters that follow describe them.
