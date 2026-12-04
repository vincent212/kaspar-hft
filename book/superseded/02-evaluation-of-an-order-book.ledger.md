# Sentence ledger: Chapter 2, draft 1

Grades as in the survey: established result (E), empirical synthesis (S), methodological recommendation (M), open hypothesis (H). Every row's source is Zenodo 24782532 unless another is named; where the survey reviews a primary work, the primary work is named in the text and the survey section in which it was read is given here.

| § | Asserts | Source | Grade | Noun phrases (class) |
|---|---|---|---|---|
| open | A model is scored on a prediction and deployed to decide an order; five transformations separate the two | §1.4, equation (3) | S | limit order book, prediction, order (1) |
| open | The survey cites 441 works and grades its claims in four categories | §2.2, §2.3 | E | none |
| 2.1 | Six quantities form an ordered sequence, three about the market and three about one's own order | §1.5, Figure 4 | S (the survey's own synthesis) | generative model, order-flow imbalance, queue imbalance, point process (1) |
| 2.1 | Most of the reviewed literature produces the second and third; value is decided at the fifth; the sixth is what an execution algorithm or a market maker implements | §1.5 | S | execution algorithm, market maker (1) |
| 2.2 | The five transformations, with the symbols defined | §1.4, equation (3) | E | representation, forecast, decision, queue position (1) |
| 2.2 | A classifier right 55% of the time on a half-tick movement yields 0.0125 points against a half spread of 0.125 | Example 1.2 | E (arithmetic on stylised values) | half spread (1) |
| 2.3 | The three questions as three conditional quantities | §1.5, equations (5) to (7) | E | none |
| 2.3 | Generative simulation draws paths; historical replay reconstructs the recorded path and evaluates the researcher's own orders against it | §1.5, §14.2 | E | generative simulator, historical replay (1) |
| 2.3 | A criterion belonging to one question scores a model on a target it was not fitted to, with three instances | §1.5, Table 2 | M | survival model, proper score (1) |
| 2.4 | Mark-out, passive profit and the decomposition into probability and conditional profit | §13.1, equations (67) to (69) | E | mark-out, rebate (1) |
| 2.4 | Signal value and execution value defined; a model can estimate one well and the other badly | §13.1.1, equations (70), (71) | E | signal value, execution value (2, defined here) |
| 2.4 | The two can have opposite signs, because the state in which a fall is most confidently forecast is the state in which a resting purchase is most likely to be executed and least likely to be worth having | §13.1.1 | E | none |
| 2.5 | Under price-time priority the displayed size does not determine the probability of execution; two orders at one price with 20 and 480 lots ahead reach the front in 0.5 s and 12 s at 40 lots a second | §13.2.1, Example 13.1 | E | price-time priority (1) |
| 2.5 | Adverse selection defined conditional on the execution and on the volume that was ahead; the conditioning is essential | §13.3.1, equation (72) | E | adverse selection (1) |
| 2.5 | A position at the front is worth more than one at the back, with adverse selection increasing in the volume ahead; for some large-tick United States stocks the difference is comparable to the spread | Moallemi and Yuan 2017, as reviewed in §13.3.2 | E in their model; magnitude H | none |
| 2.5 | Table 2.1, the decomposition at two positions | Example 13.2 | E (arithmetic on stylised values) | none |
| 2.6 | The delay is the sum of four terms and the quantity that matters is the expected profit given the delay and the policy | §13.4, equation (73), (74) | E | none |
| 2.6 | A signal halving every 2 ms retains about 97% at 100 µs and about 18% at 5 ms | Example 13.3 | E (arithmetic) | none |
| 2.7 | The market is observed, not generated | Principle 1, §1.6 | M | none |
| 2.7 | Complexity is an empirical hypothesis, judged on incremental out-of-sample economic value | Principle 2, §1.6 | M | none |
| 2.7 | Representations are compared before architectures; with the architecture unchanged the choice of input decided most of the result, the best order-flow variant among the best inputs in 89% of cases, a simpler variant in 22%, raw snapshots in 11% | Principle 3, §1.6; Lucchese, Pakkanen and Veraart 2024 as reviewed in §10.2.3 | E (one study, 10 stocks) | none |
| 2.7 | The ladder of comparisons a new model must pass | §1.6 | M | none |
| 2.8 | Eleven conditions that change a headline number with no change to the model | §2.4, Table 7 | M | sampling clock, class balance (1) |
| 2.8 | The majority-class case at 80% against a useful model at 75%; the two incomparable reports of 65% | Examples 2.1 and 2.2 | E | confusion matrix (1) |
| 2.8 | The six questions to ask of a published result | §2.5 | M | none |
| 2.9 | Four bodies of review and what each treats; the survey's inclusion criterion | §1.8, Table 4 | E | none |
| 2.9 | What the present account adds is the system, and which components the criterion requires | Chapters 15, 18; the criterion of §2.4 | M | order-level reconstruction (1) |
