# Drafting plan

For the book described in `OUTLINE.md` (revision 3). The register is fixed by `STYLE.md`, which is derived from the author's papers and the architecture article; the Substack essays supply facts, not voice.

## 1. Principle

The author has already written most of the book's sentences, across seven publications, the architecture article, three design articles and the repository documentation. Drafting is therefore assembly before composition: for each chapter, the owning sources are read in full, their sentences are re-sequenced into the chapter's argument, duplicates across sources are removed in favour of the owning chapter, and new prose is written only for the connective argument, the worked example, the designs, and the material no source covers. New prose is written to the sentence on either side of it. The book reads as one voice because it is, for the most part, one author's existing voice.

## 2. Preparation, before any chapter is drafted

1. **Sources in full.** Pull the full text of the five papers not yet local (arXiv:2609.21173, 2609.18019, 2609.32848 as HTML to Markdown; Zenodo 24573048 and 24572807 as PDF to text) into `sources/papers/`, as the survey already is. Locate the author's Markdown for "Why LLMs Can't Trade" and "LATSS". Re-read the STAC summaries from STAC, not from the survey's table.
2. **Ledgers.** `NUMBERS.csv` (value, unit, source, section or table, conditions, owning chapter); `TERMS.md` (exists); `REFS.bib` built from the sources' reference lists, author's works under Maciejewski.
3. **Tooling.** `tools/lint.py` implementing the checks in `STYLE.md` §12; `tools/paths.sh` checking every code-font path against `git show book-1.0:<path>`; `tools/budget.py` reporting words per chapter against the budget of its group; a pandoc build (`book.yaml`, pandoc-crossref for figure and table numbers, citeproc with `REFS.bib`) producing PDF and EPUB from `chapters/*.md`.
4. **Figure style.** The architecture article's Graphviz sources (`figures/arch/*.dot`, rendered `dot -Tpng -Gdpi=170`) are the template for every new diagram; tables are Markdown; plots are matplotlib with one style file. The recurring worked example is one `.dot` with per-chapter variants.
5. **The worked example's data.** Choose the ES event (session, time, book state) from the 2025 corpus and extract from the replay: the levels, the packets, the queue position, the fills. All later chapters redraw from this one extraction.

## 3. Per-chapter procedure

Each chapter goes through the same seven steps and ships as one pull request to `book/chapters/` on kaspar-hft.

1. **Read.** The owning sources listed in the chapter's stub, in full, including the parts not cited, so that no claim in the chapter contradicts a claim in a source.
2. **Specify.** Fill the stub's `## Sections` with the numbered section list; under each section, the claim it establishes, the sources and sections it draws on, the figures and tables it carries, the numbers it states (added to `NUMBERS.csv` now), the terms it defines (added to `TERMS.md`), the status tag if it differs from the chapter's, and the return of the worked example if any. The spec is complete when every sentence the chapter will contain has a row to stand on.
3. **Assemble.** For each section, copy the author's sentences from the sources into the section in the order the spec gives, marking each with its source in an HTML comment. Remove duplicates in favour of the owning chapter and leave a chapter cross-reference in their place.
4. **Compose.** Write the connective prose, the worked-example return, the design sections, and whatever the sources do not cover, to `STYLE.md`. Remove the source comments only when the paragraph reads as one.
5. **Verify.** Every number against its ledger row and source table; every path against the tag; every figure caption against the figure; every [Designed] section free of numbers; every limitation stated where its result is.
6. **Lint and budget.** `tools/lint.py` and `tools/budget.py` clean; the chapter within its share of its group's budget, or the excess cut, not carried.
7. **Review and PR.** Branch, commit, PR to `main`. The reviewer, human or agent, works through `REVIEW.md`, forty-two items keyed to the rules of `STYLE.md`, and rejects the chapter rather than annotating it when three or more fail. The author then reads the chapter against the outline's brief and the claims it was to establish. Merge on the author's approval only.

## 4. Order of drafting

The order follows dependencies, not chapter numbers: the worked example must exist before any chapter returns to it, the measurement method before the chapters that use its quantities, and the centrepieces before the chapters that lean on them.

| Step | Chapters | Reason |
|---|---|---|
| 1 | Preface, 2 | The preface fixes the status legend and reading paths; Chapter 2 defines the worked example every later chapter redraws. |
| 2 | 1, 3 | The three businesses and the arrival process of the feed; both are referred to by every later part. |
| 3 | 13, 12 | Measuring a hot path, then topology; 12 uses 13's quantities and the paper's simulator. |
| 4 | 15, 18 | The order book and Shadow-PPOV: the two chapters every other part cites for fills and for the floor. |
| 5 | 21, 26 | The live trader and inference on the hot path; the remaining centrepieces. |
| 6 | 9, 10, 11 | The rest of Chapters 9 to 13, mostly assembled from the actor-model paper and the two framework posts. |
| 7 | 14, 16, 17 | The rest of Chapters 14 to 17; 17's risk design is the first design artifact and sets the form for 19. |
| 8 | 4, 5, 6, 7, 8 | Chapters 4 to 8, assembled from the survey against the binding budget, after the chapters they point forward to exist. |
| 9 | 19, 20 | Market making design and the strategy interface. |
| 10 | 22, 23, 24 | Case studies, each run end to end at the tag before it is written. |
| 11 | 25, 27 | The card and the model specification. |
| 12 | 28, 29 | Chapters 28 and 29, assembled from the SDLC and design-audit articles. |
| 13 | 30, Appendices A–F | Last, from the open items accumulated in every chapter's stub. |

Within a step, chapters may be drafted in parallel by separate agents under the same `STYLE.md`, each in its own worktree with only its chapter and the shared ledgers, in the manner of Chapter 28.

## 5. Verification standard by status tag

- **[Measured]**: every number has a `NUMBERS.csv` row pointing at a table or section of a paper or a file in the repository, with conditions; the chapter reproduces the source's own limitation sentences.
- **[Implemented]**: every component and path exists at `book-1.0`; every code block is copied from the tag; every command has been run at the tag and its output quoted.
- **[Designed]**: written as a Chapter 28 artifact (actor, state, messages, handlers, contracts); no numbers; first paragraph states that nothing is measured.
- **[Reviewed]**: every claim carries the survey's evidence code or the paper it rests on; "we found no" is used where the search found nothing, and the search is described.

## 6. Editorial passes after the full draft

1. **Voice.** One pass, chapter by chapter, against `STYLE.md`; the chapters assembled from Substack essays (11, 23, 25) first.
2. **Ownership.** Every repeated fact checked against `TERMS.md`: stated once in full, referenced elsewhere.
3. **Worked example.** All its returns read in sequence for consistency of the event, the numbers and the figure.
4. **Cross-references.** Every "Chapter N" resolved by the build, not by hand.
5. **Numbers.** `NUMBERS.csv` reconciled against the text by script; any number in the text without a row fails the build.
6. **Tag.** If fixes to the repository were needed, re-tag and re-run `tools/paths.sh` and the case-study commands.

## 7. Decisions reserved to the author

- Merge of each chapter PR.
- The choice of the worked example's event.
- Whether the public `book/OUTLINE.md` keeps the private source paths.
- The Chapter 28 title against its epigraph.
- Re-tagging after repository fixes.
