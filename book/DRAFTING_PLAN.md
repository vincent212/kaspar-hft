# Drafting plan

For the book described in `OUTLINE.md` (revision 8, 2027-01-01): thirteen chapters in four parts and five appendices, 189,000 words. The register is fixed by `STYLE.md`; the review checklist is `REVIEW.md`.

## 1. Principle

Ten of the thirteen chapters have a source written by the author: six publications, the architecture and design articles, the stock-screener articles and the LATSS paper. For those, drafting is assembly before composition: the source is read in full, its sentences are re-sequenced into the chapter's sections, and new prose is written only where the chapter says what the source does not. Three chapters (6, 7, 9) have no source of the author's: 6 and 7 state models from the literature, each by its state, its control and its output, and 9 and the second half of 6 are designs on the actor library. For those, every equation is checked against the paper it comes from before it is written, and every design element is checked against the repository's actual message and actor names.

## 2. Preparation

1. **Sources.** All seven publications and the LATSS paper are in `sources/papers/` as PDF and text. To fetch: the market-making and execution papers cited in Chapters 6 and 7 (arXiv or SSRN where available), into `sources/papers/lit/`, with a row per paper in `SOURCE_MAP.md`. The three incomplete survey citations (Chávez Casillas and Gan 2026; Acero et al. 2026; Albers et al.) to be completed or dropped.
2. **Ledgers.** `NUMBERS.csv` (every number stated, with source and conditions); `TERMS.md` (every term defined, with its owning chapter); `REFS.bib` extended with the Chapter 6 and 7 literature.
3. **Tooling.** `tools/lint.py`, `tools/budget.py`, `tools/paths.sh`, `tools/mktex.py`. The build: `python3 tools/mktex.py && xelatex latex/book.tex`. `mktex.py` is to be extended to typeset `chapters/*.md` bodies in place of the briefs once a chapter is drafted.

## 3. Per-chapter procedure

1. **Read** the owning source in full, including the parts the brief does not cite.
2. **Specify** the section list in the stub's `## Sections`, with the claims, numbers (to `NUMBERS.csv`) and terms (to `TERMS.md`) of each.
3. **Assemble** the author's sentences from the source into the sections, each marked with its source in an HTML comment; **compose** what the source does not cover, to `STYLE.md`.
4. **Verify** every number against its ledger row and every path against the repository.
5. **Lint and budget** clean.
6. **PR** to kaspar-hft `book/chapters/`; the author reviews against `REVIEW.md` and the chapter's brief; merge on approval only.

## 4. Order of drafting

| Step | Chapters | Reason |
|---|---|---|
| 1 | 2, 3, 4 | Part I; the author's papers, local; the register models. |
| 2 | 8 | Shadow-PPOV; the measured centrepiece that Chapters 7 and 9 lean on. |
| 3 | 5 | The survey, compressed; Chapter 6 takes its inputs from it. |
| 4 | 10 | The feed measurement; Chapters 6, 7 and 9 cite its latencies. |
| 5 | 6, 7, 9 | Models and designs, after their papers are fetched and their dependencies drafted. |
| 6 | 11, 12, 13 | Architecture and agentic engineering, designing with agents, strategy search. |
| 7 | 1 | The introduction, last, since it describes the others. |
| 8 | A–E | Appendices, from the drafted chapters. |

## 5. Decisions reserved to the author

- Merge of each chapter PR.
- Whether the public `book/` keeps the private source paths.
- Re-tagging the repository after fixes.
