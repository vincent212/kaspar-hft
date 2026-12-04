# Reviewer's checklist

For a reviewer, human or agent, reading one chapter of the manuscript. Every item is a rule of `STYLE.md`; the rule number is given so that a finding can be reported as "rule 1b, announcement" and resolved against the rule's own text. The checklist is ordered so that the cheapest checks come first and the judgments last.

A chapter is rejected, not annotated, when three or more items fail, because the failures are produced together.

## 0. Before reading the prose

1. `python3 tools/lint.py chapters/NN-*.md` reports no failures. Warnings are read, not ignored: each universal must be enumerated in the ledger, each figurative carrier judged.
2. `sh tools/paths.sh chapters/NN-*.md` reports nothing missing.
3. `python3 tools/budget.py` shows the chapter within its share of its group's budget.
4. The sentence ledger `chapters/NN-*.ledger.md` exists, has one row per sentence of the chapter, and no row is empty in the source column or the terms column (rule 1e).
5. No ledger row names `STYLE.md`, `DRAFTING_PLAN.md`, `TERMS.md` or `NUMBERS.csv` as its source (rule 1g).
6. The chapter file's status tag is in its title, and any section of different status repeats it. The tag is a device of the chapter file and is not printed; a chapter that describes something the repository does not contain says so in a sentence of its first paragraph (rules 1c.1, 1c.2).

## 1. Each sentence

7. **Deletion.** Removing the sentence loses a fact, definition, number, condition, step or decision that the reader will act on (rules 1b, 1g).
8. **Substitution.** Replacing the book's nouns with another technical subject's makes the sentence false (rule 1b).
9. **Check.** The observation, table, proof, file or definition that would show the sentence false is named in the ledger (rules 1b, 1a).
10. **No metaphor, simile or analogy.** A term of art that began as a figure is used in its technical sense only and not extended (rule 1a).
11. **Literal claim.** Every claim is a condition on defined terms or a quantity with a definition; the subject of the sentence is the object the claim is about; a sequence or range names the endpoints of the equation that defines it (rule 1a).
12. **Verbs.** No banned relation verb (fix, drive, shape, inform, underpin, ground, anchor, capture, enable, allow, ensure, support, reflect, address, leverage); no verb of position without the position (placed, situated, located, framed, cast); the verb names the relation (determines, bounds, is a function of, is derived from, is measured by, precedes, equals, exceeds) (rule 1e).
13. **Universals.** Every each, every, all, no, always, never, and every "X with its Y", has its set enumerated in the ledger and the claim checked for each member (rule 1e).
14. **No "as" plus a bare participle** (rule 1e).
15. **One source.** The sentence comes from one place in one source, with the anchor it had there, or is written from one definition; it is not assembled from two, and no sentence is written from another sentence of the manuscript (rule 1b.1, mark 8).
16. **Nothing that could be wrong.** The sentence names a symbol, number, component, condition, file or source, unless it is a definition. No paragraph lacks all of these (rule 1b.1, mark 7).

17a. Where a word has been replaced across files, every occurrence is read in place and the sentence rewritten where the new word does not carry the old sense (rule 1e).

## 2. Each paragraph

17. **No connective sentence.** Nothing introduces, connects, frames, transitions, or fills the space left by a deleted sentence. A list is stated, not led into (rule 1e).
18. **No repetition of the page.** No sentence paraphrases an equation, table, list or figure within sight of it (rule 1b.1, mark 3).
19. **No announcement of structure.** No count or shape of what follows (rule 1b.1, mark 6).
20. **Item shape.** In a list, each item is as long as its content requires; uniform relative clauses are a sign the list was completed as a pattern (rule 1b.1, mark 1).
20a. **Item kind.** The items of a list are of one kind, and no item carries an explanation the others do not (rule 1e).
21. **No cadence closure.** The last clause of every sentence survives its own deletion test (rule 1b.1, mark 5).
22. **No slop form.** No announcement, meta-commentary, promise, restatement, framing adverb, abstract noun stack, rhythm triplet, hedge-and-reassure, evaluative glue, cross-reference as content, or generic agency (rule 1b).

## 3. Terms and names

23. Every noun phrase is listed in the ledger with its class, standard, a term of the book, or neither; nothing of the third kind appears. The classification is read before the prose, because a label the writer coined reads to him as a description (rule 3).
23b. No deictic back-reference across a sentence or paragraph boundary: of this kind, such a system, these systems, the latter, the former, as above, this approach. The thing is named (rule 3).
23a. No definite article with a participle and a noun that compresses a stated fact into a label: the measured feed, the shipped actors, the generated handlers, the designed market maker. Either the phrase is in `TERMS.md` and defined, or the full phrase is repeated, or the sentence is rewritten (rule 3).
24. A term of the book appears no earlier than the chapter `TERMS.md` gives for it, and is defined there in one sentence in italics (rule 3).
24a. No paraphrase stands in for a term that may not appear at this position; the fact that needs the term is stated in the term's own chapter (rules 3, 1e).
25. Front matter contains no term of the book (rule 3).
26. Code identifiers are in code font, introduced with their role and the file that defines them, and are not treated as terms (rule 3).
27. The fixed names are used and no synonym appears: machine learning models, deep networks, learned policies; "C++" with no standard number outside Appendix A (rules 3, 10).

## 4. Numbers, claims and status

28. Every number has a row in `NUMBERS.csv` with unit, source, locator and conditions, and the text agrees with the row (rule 4).
29. No number appears in a section tagged [Designed] (rule 6).
30. A limitation is stated where its result is stated, in the source's own terms (rule 6).
29a. The front matter carries no evidence taxonomy, legend, typographic convention or prose restatement of the table of contents (rule 1c.2).
29b. No sentence states whether something is implemented, built, shipped, certified or planned. That table is in the appendix about the repository. A design chapter names its design as a design; a figure that is an estimate says so beside the figure (rules 1c.2, 1h).
30a. Provenance appears once, beside the claim it qualifies; no status tag is repeated in prose, and no summary or front matter carries an evidence qualifier (rule 1c.1).
31. A [Reviewed] claim carries its grade: established result, empirical synthesis, methodological recommendation, open hypothesis (rule 6).
32. An [Implemented] claim names a path that exists at the book tag, and a quoted command's output is quoted, not described (rules 8, 1h).

## 4a. Titles and headings

32a. The chapter title, every section heading and every figure and table caption is a noun phrase stating what the thing contains, and is informative read alone in a table of contents (rule 7.1).
32b. No question, imperative, slogan, suspense, colon-and-reveal with an empty first part, journalistic appositive, positional label (Assembly I, Case study) or metaphor in a title or heading (rules 7.1, 1a).
32c. No title counts its items or refers to one of them by position; each is named (rule 7.1).

## 5. Register

33. Flesch–Kincaid grade at least 15, mean sentence at least 24 words, mean syllables per word at least 1.6 (rule 1c).
34. No tutorial apparatus: no "In words:", no gloss of an equation beyond its symbols and conditions, no analogy, no example whose purpose is to teach arithmetic (rule 1c).
35. No colloquial English: no idiom, trade slang, conversational verb, vague quantifier, intensifier or contraction (rule 1c).
36. No definition of standard material (rule 1c).
37. No second person outside the case-study chapters; no question marks outside quoted material (rules 2, 1c).
38. British spelling; no serial comma; no em dash; SI units with a space (rule 10).

## 6. What may not be generated at all

39. No statement about the book that the author did not make. The preface's statements come from the author and from `OUTLINE.md`; a conversational statement by the author is rendered into print register and shown back for approval, not set verbatim (rule 1f).
39a. No writer's note appears as visible text. The status tag, the draft number and any drafting reminder are HTML comments (rule 1d).
40. No process residue: no tag, branch, commit, draft state, ledger or tool named in the text outside Appendix A (rules 1d, 1h).
41. No statement a future event would falsify: no impermanent repository state, no growing count outside a dated section, no claim of currency (rule 1h).
41a. No statement about the writer's access to a source: unavailable, not obtained, paywalled, at second hand, this author. An intermediary is named in the citation; the kind of a source (abstract, datasheet, code, audited benchmark) stays in the text where it qualifies the evidence (rules 1g, 6).
42. No sentence from a writer-facing file, and no convention stated except as the fact the reader acts on (rule 1g).
