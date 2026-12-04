# Chapter 9. Strategy search with a language model

## Brief

Why a language model asked for a trading strategy returns a fluent answer that fails under backtest, which the paper attributes to structure rather than to scale: the model has no access to ground truth while it reasons, cannot run a backtest, and cannot separate a durable effect from a pattern that fits the history by chance. The method, which does not ask the model what to trade but uses it as the mutation operator in an evolutionary search over programs. The representation: structure as code over a fixed vocabulary of causal indicators, declared separately from the parameters and their ranges. The vocabulary. The fitting of the parameters. The population and the feedback the model receives. The design of the evaluation, and the adjustment for the breadth of the search, since the best of many trials looks better than it is. The rationale for each choice. Two cases: one in which the holdout detected overfitting, and one in which an in-sample edge did not persist. What the cases establish. The limitations the paper states.

## Source

the LATSS paper, 11 pages, with its Substack article.

<!-- length: 9,000 words. The method is off the trading path entirely, which is the one position for a language model that the measurements of Chapter 7 admit. -->

## Sections

<!-- draft the section list from the paper's own table of contents -->

## Figures

<!-- list figures by file under ../figures/, or note which are not drawn -->

## Open items

<!-- -->
