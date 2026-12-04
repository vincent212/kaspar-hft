# Style guide

Derived from the author's sources: the system-architecture article (`arch_substack/draft_v2.md`), the four papers, the survey, and the connectivity and design-audit articles. The Substack essays (mailbox, allocator, FPGA series) are sources of fact, not of register; their second person, rhetorical questions and emphasis are removed when their content enters the book. Every rule below is illustrated with a sentence taken from the sources.

## 1. Register

The book is a scientific monograph. Each sentence states a fact, a definition, a result, a design decision or a limitation. No sentence persuades, reassures or entertains.

> "A trading system built on the actor model consists of components that own private state and communicate only by messages. In Kaspar-HFT this discipline is total: the socket reader, the feed arbitrator, the decoder, each order book, each execution light, the order manager, the exchange session and the strategy are actors."

Compare the Substack register, which does not enter the book: "It's a small class. It's also the most load-bearing data structure in the system." The fact survives as: "The mailbox is the only channel through which a message reaches an actor."

## 1a. No figurative statements; every claim is a checkable condition or quantity

A sentence that states a claim must be rewritable, without loss, as a condition on defined terms or as a quantity with a definition. If it cannot be, it is a figure of speech and does not enter the book. Metaphors of value and survival ("is worth", "survives", "earns its place", "buys", "pays for"), of competition ("race", "arms race" outside its cited economic sense, "wins", "beats" except of a benchmark), and of agency given to inanimate things ("the market punishes", "the model knows") are the usual carriers.

The sentence that produced this rule: "A trading signal is worth only what survives the chain from the exchange's packet to a filled order." It fails three ways. "Worth what survives" names no quantity. The subject, a signal, is not the thing the condition is about, which is the information a model extracts. And the chain it names ends at the fill, while the chapter it opens establishes that the fill is not the payoff: the chain of equation (2.1) ends at profit and loss. The sentence contradicts the chapter it introduces.

The source states the same claim as a condition, and the book uses the source's sentence:

> "A model is useful only if the information it extracts survives every link of the chain, from the book's state through representation, prediction, decision, queue position and execution, to positive out-of-sample profit."

Four checks apply to every opening sentence, every summary sentence and every sentence carried from the outline into the manuscript:

1. **Quantity or condition.** Name what the sentence asserts as a measurable quantity or a condition on defined terms. If nothing can be named, rewrite or delete.
2. **Subject.** The grammatical subject is the defined object the claim is about (the model, the information, the order, the stage), not a loose practitioner's word for it ("signal", "alpha", "edge", "the system").
3. **Endpoints.** A sentence that names a chain, a path or a range names the same endpoints as the equation or figure that defines it. The chain of Chapter 2 starts at the book state and ends at profit and loss; the data path of Part III starts at the socket and ends at the handler's return; they are not interchanged.
4. **Provenance.** A sentence written for the outline, a summary, a pitch or a review is not copied into the manuscript. Outline prose is written to persuade a reader to read; manuscript prose is written to state. Where the source has the sentence, the source's sentence is used (rule 11).

## 2. Sentence form

Declarative. Subject, verb, object; subordinate clauses carry conditions, not emphasis. Long sentences are permitted when every clause carries information; the test is that removing any clause loses a fact.

> "Each `SocketReader` stamps every datagram with a receive time and delivers it to `MsgBuf` by asynchronous `send`, because a reader blocked on its callee drops packets under a burst."

No rhetorical questions. No second person outside the runnable case studies (Chapters 22–24), where imperative instructions are permitted ("Build the libraries. Download a recording."). No first person plural except the survey's conventions in Reviewed chapters ("we found no measured FPGA implementation of ..."), used only to mark the limit of a literature search.

## 3. Vocabulary

Technical nouns with their exact names. Component names in code font with the file that defines them on first use. Terms are defined at first appearance, in italics, in one sentence, and recorded in `TERMS.md`.

> "This property, receiver transparency [1], makes the delivery-mode choice a sender-side decision."

Banned: intensifiers and evaluatives (very, highly, extremely, powerful, elegant, simple, simply, just, remarkable, compelling, robust as praise, seamless, leverage, cutting-edge, state-of-the-art, game-changing); hedges without content (arguably, somewhat, it is worth noting); announcements (in this section we will, it is important to note, let us). Where the source hedges, the book hedges with the same words and the same reason: "in our view", "we found no", "the figure is an estimate until the MAC and PCIe DMA are built."

## 4. Numbers

Every number carries its unit, its source and its conditions, and appears in `NUMBERS.csv` before it appears in the text. Numbers are stated once in full in the owning chapter and referred to elsewhere by chapter.

> "A dispatch costs 9.1 ns against 1.6 ns for a non-inlined direct call; a round trip with reply costs approximately 30 ns. The measurements cited are from that paper, taken on an AMD EPYC 9374F."

A comparison names what differs: "They are not comparable across rows: devices, software and batch sizes differ." Percentiles are named (median, p99, p99.9), never "typical" or "fast". A median without its tail is not reported.

## 5. Equations

Displayed, numbered, followed by a gloss beginning "In words:" as in the survey.

> "E[Z 1_A] = P(A) E[Z | A]. In words: the average profit of a passive order equals the chance it is filled times the average profit when it is."

Notation is fixed in Appendix E and not redefined per chapter.

## 6. Claims and their status

Every result sentence can be traced to a table, a section or a file. Every design sentence is in a section tagged [Designed] and contains no number. Limitations are stated where the result is stated, not deferred.

> "The simulator does not model market impact, and the corpus is a single instrument; both limitations are stated in [3, §8.6]."

> "The Ethernet MAC and PCIe DMA are not yet built; the estimated wire-to-book latency of approximately 1.5 µs is unmeasured until they are."

## 7. Structure

Numbered sections and subsections. A chapter opens with its status tag and a paragraph stating what it establishes; it closes with a numbered list of the results it established, as the architecture article's Summary does, not with a recapitulation.

> "1. Correctness is established before topology. ... 2. The strategy is one actor with two handlers. ... 3. Replay, simulation on live data, and live trading are one graph ..."

Lists are numbered when order or count matters, bulleted otherwise; each item is a complete sentence or a parallel noun phrase. Tables carry a caption above ("Table 4. Passive and aggressive execution at nearly matched participation, zero simulated latency. Cost in ticks per contract (ES tick 0.25 points, USD 12.50). Intervals 95%, clustered by session."); figures carry a caption below beginning "Figure N." and stating what the figure shows, not what it means.

## 8. Code

Code blocks are taken from the reference release `book-1.0` and cite the file. They are shortened by elision marked `// ...`, never by paraphrase. Configuration blocks and command lines are quoted exactly. Expected output is quoted, not described.

## 9. Citations

Numbered references per chapter in the papers' form, with arXiv identifiers and DOIs; Zenodo and arXiv records cited by section and table ("[3, §8]", "[2, Table 8]"). The author's own work is cited as any other work. Repository files are cited by path at the tag.

## 10. Spelling and punctuation

British/Canadian spelling as in the sources: summarise, realisation, licence (noun), quantisation, behaviour, centre. Serial comma not used. No em dashes; a colon or a new sentence. Units with a space and SI symbols: 7.5 µs, 250 MHz, 64-byte. Percentages as "about 20%". Thousands with commas: 30,044,560.

## 11. Reuse of the author's prose

Where the author has already written the sentence, the book uses it, re-sequenced and de-duplicated, with the citation to the source kept in the drafting notes. New prose is written to match the sentence immediately before and after it. A paragraph is finished when a reader cannot tell which sentences were reused.

## 12. Mechanical checks (run by `tools/lint.py` on every chapter before a PR)

- second person outside Chapters 22–24
- figurative carriers from rule 1a (worth only, is worth what, survives the chain, earns its place, buys you, pays for itself, the race to, wins, the whole point, under the hood, market personification), printed as warnings for a human check and not counted as failures; a quantitative "is worth" followed by a defined quantity is not a carrier
- question marks outside quoted material
- banned words (section 3)
- a number with no `NUMBERS.csv` row
- a code-font path that does not exist at `book-1.0`
- a term in `TERMS.md` used before its defining chapter
- a number inside a section tagged [Designed]
- word count against the chapter's share of the part budget
