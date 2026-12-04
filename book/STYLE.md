# Style guide

Derived from the author's sources: the system-architecture article (`arch_substack/draft_v2.md`), the four papers, the survey, and the connectivity and design-audit articles. The Substack essays (mailbox, allocator, FPGA series) are sources of fact, not of register; their second person, rhetorical questions and emphasis are removed when their content enters the book. Every rule below is illustrated with a sentence taken from the sources.

## 1. Register

The book is a scientific monograph. Each sentence states a fact, a definition, a result, a design decision or a limitation. No sentence persuades, reassures or entertains.

> "A trading system built on the actor model consists of components that own private state and communicate only by messages. In Kaspar-HFT this discipline is total: the socket reader, the feed arbitrator, the decoder, each order book, each execution light, the order manager, the exchange session and the strategy are actors."

Compare the Substack register, which does not enter the book: "It's a small class. It's also the most load-bearing data structure in the system." The fact survives as: "The mailbox is the only channel through which a message reaches an actor."

## 1e. Facts in sequence; no connective sentences; quantifiers enumerated; relation verbs exact

**No sentence is written to introduce, connect, frame, transition, or fill the space left by a deleted one.** A sentence deleted for a fault is deleted, not replaced: the paragraph is shorter by one sentence. The case: the false clause "a reader who checks out that tag has the system the book describes" was replaced by "chapters tagged [Implemented] describe code in that repository; chapters tagged [Designed] describe architectures that are not in it", which pre-empted a misreading the reader had no reason to make, and used the status tags three sections before their definition. Facts are stated in sequence and the reader supplies the connection. A list of facts is not led into; it is stated. The case: the preface's "Each component is described as built, together with the measurement that fixed its design:" existed only to lead into four measurements, and in doing so made a false universal claim about the components, used a vague verb, and announced a correspondence the list did not have. The four measurements, stated as facts, needed nothing before them.

**Every universal is enumerated before it is kept.** A sentence containing "each", "every", "all", "no", "always", "never", or the form "X with its Y" asserting a one-to-one correspondence, is kept only after the members of the set have been written out and the claim checked for each; if one fails, the quantifier is removed or the sentence deleted. "Each component ... the measurement that fixed its design" fails for the order book, the order manager and the venue sessions, none of which was designed from a measurement.

**Relations are stated with the verb that names them.** Banned as verbs of relation between the book's objects, because each admits several readings and therefore fills a slot without stating anything: fix, drive, shape, inform, underpin, ground, anchor, capture, enable, allow, ensure, support, reflect, speak to, address, leverage. The verb used is the one that names the relation: determines, bounds, is a function of, is derived from, is measured by, is a member of, precedes, follows, equals, exceeds.

**A list names items of one kind.** Components, or quantities, or operations, or results, not a mixture; and no item carries an explanation that the others do not. The case: "the market-by-order book and the rule by which it decides a simulated order's fills from recorded executions, feed arbitration and recovery, the order lifecycle and venue sessions, and a risk layer as a design" named four components and, on one of them, the mechanism by which it works, so the one item did a different job from the rest. The mechanism is asserted in the chapter that treats the component.

**A term that may not appear at a position is not paraphrased there.** Where `TERMS.md` places a term's definition in a later chapter, the fact that needs the term is stated in that chapter and not before; a paraphrase states the fact without the term's precision and, being longer, breaks the construction it sits in. The case above is one: "the rule by which it decides a simulated order's fills from recorded executions" was written to avoid *fill inference*, which belongs to Chapter 15.

**A word replaced across files is checked in every sentence it lands in.** A find-and-replace is not an edit, and a name that the book uses for its own divisions is also used by its sources for theirs. The second case: dropping the book's parts converted every "Part II" to a range of chapters, including those inside citations, where "Part II" was a division of the measurement study and "Part IV" a division of the survey, so that six citations came to name chapters of this book instead of sections of the works cited. A replacement that touches a name shared with the sources is made citation by citation, and a citation to a source's own division keeps that division's name. The case: "business" was replaced by "type of trader" in eight files, which produced "the broker algorithm type of trader", where the word had meant the trade in selling execution algorithms, and "This is the type of trader Shadow-PPOV is for", which names a category where the sentence needs a reader. Each occurrence is read in place after the replacement, and the sentence rewritten where the new word does not carry the old sense.

**A fault is repaired by rewriting the sentence, never by substituting a word.** When the lint or a reader rejects a word, the clause around it is rewritten from the statement it was meant to make, or the sentence is deleted. Substituting a synonym preserves the broken frame and adds a second error to it. The case: "each model placed by the decision it informs in execution, market making or simulation" had "informs" rejected as a banned relation verb (rule 1e), and the substitution produced "each placed by the decision in which it is used", in which "placed" has no destination and a model is used for a task rather than in a decision. The clause was the fault, and the correction was its deletion: which task a model serves is asserted in the chapter that treats it, not summarised in the front matter.

**No verb of position or classification without the position.** "Placed", "situated", "located", "positioned", "framed", "cast", "set" require the place; where there is none, the verb is a figure and the sentence states nothing.

**No "as" followed by a bare participle** ("described as built", "treated as given", "taken as read") where the participle can be read as a predicate adjective; the full clause is written ("as it is implemented at the tag").

**The paragraph is composed from a list of checkable statements, each with its source, and contains no statement that was not on the list.** The prose is the shortest form of the list. Before a draft is shown, a sentence ledger exists for it: one row per sentence, the quantity or condition the sentence asserts, the source or definition that would show it false, and the terms the sentence uses with the class of each (rule 3). A sentence whose row is empty is deleted. The ledger is read before the prose.

## 1f. Statements about the book are the author's, and none is generated

The writer does not compose sentences about what the book is, does, describes, covers or argues. The author states the scope; the writer reproduces it. Any generated sentence of the form "This book describes/presents/covers/argues ..." is deleted without rewriting. The author's own statement is marked in the source with the comment `<!-- author's statement -->`, which the lint honours. Where the author has not stated the scope, no sentence stands in its place; the table of contents is the statement of scope.

The author's statement of scope, 2026-12-04: **the book is about implementing high-frequency trading systems and their architecture; Kaspar-HFT is the reference implementation.** The author's words were "the book is about implmenting HFT ssytems and their archtecture how to do it etc".

A statement the author gives in conversation is a statement of intent, not publication prose. It is rendered into the register of rule 1c, with its conversational residue removed, and shown to the author for approval; it is not set verbatim, and punctuation is not invented to make a trailing phrase look deliberate. The case: "how to do it" was the author's spoken gloss on "implementing"; set after a colon it read as an apposition defining the clause, and it is redundant with "implementing". The ledger records such a sentence as the author's statement rendered, with the author's words in a comment. It is not a description of one system, and it is not an account of the measurements on which design decisions rest, which is the measurement study's framing of itself.

The case: "This book describes the architecture and implementation of a high-frequency trading system and the measurements on which its design decisions rest." Generated as a scope statement, it is false about the book (it states a description, where the book is a method), generic (true with any system substituted), figurative ("rest on"), and a universal that had already been rejected in other words ("the measurement that fixed its design"), rephrased rather than checked. Three further rules from it:

- **"Rest on", "build on", "hinge on", "turn on", "stem from", "flow from"** are figures of dependence and join the rule 1a carriers; the relation is stated by its name (rule 1e).
- **A rejected claim is not rephrased.** When a sentence is rejected for a false claim, the claim is removed from the text, not restated in other words; a second sentence that asserts the same proposition is a second instance of the same error.
- **The first sentence of every chapter names its object and states a fact about it.** It does not name the book, the chapter, the author or the reader. The architecture article's first sentence is the form: "A trading system built on the actor model consists of components that own private state and communicate only by messages."
- **The preface is the exception, and its object is the book.** Its statements about the book are the author's: the scope statement verbatim, and the contents and readership as the author approved them in `OUTLINE.md`, which is the author's statement of what the book is. The preface's first paragraph says what the book is about, that it is the companion to the Kaspar-HFT repository, and where the repository is. No sentence in it is composed from the writer's reading of the chapters; the outline is the source, and a preface sentence that cannot be traced to the outline or to the author is deleted. (The first attempt at this rule banned the book from the first sentence of the preface, and the preface then opened on the simulator; the ban was wrong for the preface.)

## 1a. No metaphor

No metaphor, simile, analogy or figure of speech appears in the book, in any sentence, heading, caption or table. A word is used in its literal sense or in its technical sense as a term of art of the market-microstructure, queueing or computer-systems literature, and in no other. The terms of art that originated as figures (hot path, tail, queue, pipeline, mailbox, actor, bottleneck, publisher, race condition, dead code) are admitted in their technical sense only, defined in `TERMS.md` or standard in the literature, and never extended: a path is hot, a latency distribution has a tail, a message is in a mailbox; nothing else is.

A sentence that states a claim must be rewritable, without loss, as a condition on defined terms or as a quantity with a definition; if it cannot be, it is a figure and does not enter the book. The figures found so far in this project and in its sources: value and survival ("is worth", "survives", "earns its place", "buys", "pays for"); competition ("race", "wins", "beats" except of a benchmark); agency given to inanimate things ("the market punishes", "the model knows", "latency acts"); and the structural figure of the survey, "the chain" and its "links" for the sequence of transformations in equation (2.1), which the book names as what it is: the transformations of (2.1), or the sequence (2.1). "Chain" is reserved for its technical use in the synchronous call chain of Chapters 9 to 13, "link" for a PCIe or network link.

The survey [@Maciejewski2026survey] carries these figures throughout, by the author's own later judgment, and is to be revised separately; until then no sentence of it is used verbatim (rule 11), and its figures are not imported with its facts.

The sentence that produced this rule: "A trading signal is worth only what survives the chain from the exchange's packet to a filled order." It fails three ways. "Worth what survives" names no quantity. The subject, a signal, is not the thing the condition is about, which is the information a model extracts. And the chain it names ends at the fill, while the chapter it opens establishes that the fill is not the payoff: the chain of equation (2.1) ends at profit and loss. The sentence contradicts the chapter it introduces.

The survey states the same claim as a condition, "A model is useful only if the information it extracts survives every link of the chain, from the book's state through representation, prediction, decision, queue position and execution, to positive out-of-sample profit", and the first correction of this rule adopted that sentence. It does not pass the rule either: "survives" is a carrier listed above, "link" and "chain" extend the same figure, and "useful" is the lay word for a positive conditional expectation. The survey writes for students and paraphrases its own equation (4) in a figure; the book restates the claim from the equation:

> A model of the limit order book has trading value only if the expected profit of the action taken on its forecast, conditional on the state $X_t$ and the queue position $Q^{\text{ahead}}_t$ the order attains, is positive out of sample after the transformations of equation (2.1), representation, forecast, decision, queue position and execution, and after the latency between forecast and execution.

A sentence from the survey or from a Substack essay is admitted only if it passes rules 1a to 1c on its own; rule 11 (reuse of the author's prose) applies to the register models, not to every source.

Four checks apply to every opening sentence, every summary sentence and every sentence carried from the outline into the manuscript:

1. **Quantity or condition.** Name what the sentence asserts as a measurable quantity or a condition on defined terms. If nothing can be named, rewrite or delete.
2. **Subject.** The grammatical subject is the defined object the claim is about (the model, the information, the order, the stage), not a loose practitioner's word for it ("signal", "alpha", "edge", "the system").
3. **Endpoints.** A sentence that names a sequence, a path or a range names the same endpoints as the equation or figure that defines it. The sequence (2.1) of Chapter 2 starts at the book state and ends at profit and loss; the data path of Chapters 9 to 13 starts at the socket and ends at the handler's return; they are not interchanged.
4. **Provenance.** A sentence written for the outline, a summary, a pitch or a review is not copied into the manuscript. Outline prose is written to persuade a reader to read; manuscript prose is written to state. Where the source has the sentence, the source's sentence is used (rule 11). The case: "One question organises every chapter: what happens between observing an event in the market and getting a fill." The writer put it in the outline as a pitch for the book's coherence, then copied it into the preface as the book's own voice, with the pitch register, a rhetorical question posed as a theme, and the wrong endpoint for the chain. The fault is the copying, whoever first phrased it. Reviews, pitches, summaries and outlines are read for what to change, never for what to write.

## 1b. No slop

*Slop* is text produced to resemble writing rather than to state something: sentences that carry no fact, definition, number, condition, step or decision, and that would read as well in a book on another subject. It is the default output of a language model and of a hurried writer, and it is not allowed anywhere in the book, including the preface, chapter openings, chapter closings, figure captions and the outline prose that is carried into the manuscript.

Three tests, applied to every sentence before it is kept:

1. **Deletion.** Remove the sentence. If the reader loses no fact, definition, number, condition, step or decision, the sentence is slop. Delete it.
2. **Substitution.** Replace the book's nouns with those of another technical subject. If the sentence still reads as true, it is slop. ("This chapter establishes the foundation on which the rest of the book builds" is true of every chapter of every book.)
3. **Check.** Name the observation, table, proof, file or definition that would show the sentence false. If none exists, the sentence is slop or a figure of speech (rule 1a).

The forms slop takes, each with the correction:

- **Announcement.** "This chapter states the chain that the rest of the book follows." Correction: state the sequence (2.1).
- **Meta-commentary on the book.** "The book is honest about what is not built." Correction: say what is not built, where it is said.
- **Promise.** "The book backs every design decision with a measurement." Correction: delete; the measurements are the book.
- **Restatement.** A closing sentence that repeats the opening in other words; a summary list that repeats section headings. Correction: the closing list names the results, with their numbers, or is deleted.
- **Framing adverbs and openers.** "Importantly", "Notably", "Crucially", "In practice", "Fundamentally", "At its core", "It is worth noting", "The key insight is", "The point is". Correction: delete the opener; the sentence that follows either stands or was slop too.
- **Abstract noun stacks.** "insight", "landscape", "journey", "foundation", "framework" (unless the actor framework), "approach", "paradigm", "ecosystem", "space", "lens", "narrative", "story", "takeaway", "learnings". Correction: name the concrete thing.
- **Rhythm triplets.** Three parallel phrases chosen for cadence, of which one or two carry no distinct content. Correction: keep the ones that name different things.
- **Hedge-and-reassure.** "It should be noted that", "of course", "needless to say", "as one would expect", "arguably". Correction: delete; where the evidence is weak, say what the evidence is (rule 6).
- **Evaluative glue.** "strong", "powerful", "elegant", "rigorous", "robust", "compelling", "sophisticated", "nuanced", "rich", "deep" applied to the book's own content. Correction: delete; the reader judges.
- **Cross-reference as content.** A sentence whose only content is "Chapter N covers X." Correction: a parenthetical "(Chapter N)" on the sentence that states X, or nothing.
- **Generic agency.** "The architecture allows", "the system ensures", "the design enables", "the model captures". Correction: the specific mechanism, in the active voice, with the component named.
- **Prose paraphrase of a formula or list that is already on the page.** Correction: delete the paraphrase; the formula or list stands.
- **Counting the items of a list the sentence then gives.** "The chain has six links: ..." Correction: delete the count.
- **Relative clauses that restate the noun.** "The representation a model reads from it", "the prediction the model makes", "the decision that turns the prediction into an order". The clause explains a standard term to a reader assumed not to know it. Correction: the noun alone.
- **Paraphrase of a defined term.** "The place that order takes in a queue" for *queue position*. A defined term is used by its name every time; prose is not varied around it. Correction: the term.
- **Pseudo-precision for cadence.** "The execution that follows or does not." The qualifier adds no condition the noun lacks and is there to close the sentence on a beat. Correction: the noun.

A worked case, all five forms in one sentence from the first draft of the preface:

> "The chain has six links: the state of the limit order book, the representation a model reads from it, the prediction the model makes, the decision that turns the prediction into an order, the place that order takes in a queue, and the execution that follows or does not."

It paraphrases equation (2.1), which is on the page with every symbol defined; it counts the list it then gives; each item carries a relative clause that restates its noun; it paraphrases *queue position*; "or does not" is cadence; and it ends the chain at execution when the equation ends it at profit and loss (rule 1a, endpoints). Deleting it loses nothing. Where the chain must be stated in prose, the source's sentence is used: "the book is turned into the model's inputs $X_t$, the inputs into a forecast $\hat Y_t$, the forecast into an order $a_t$, the order takes a place $Q^{\text{ahead}}_t$ in a queue and may be filled, and the fill produces a profit or loss."

### 1b.1 The marks of generated text, and the rule against each

The sentence above reads as machine-written, and each of the reasons is a rule.

1. **Uniform item shape.** A list whose items all have the same grammatical shape and length was completed as a pattern. Rule: in a list, each item is as long as its content requires and no longer; items that need no qualifier get none. If every item has a relative clause, the clauses are deleted and the list is re-read.
2. **Glossing what the writer knows.** A clause that explains a standard term in passing was written to fill a slot, not for a reader. Rule: no term the reader is assumed to know (rule 1c) is expanded; a noun that needs nothing added stops.
3. **Restating what is on the page.** A sentence that paraphrases an equation, table, list or figure within sight of it was generated without the page in view. Rule: before a sentence is kept, the page is re-read; a sentence that repeats anything already stated on it, in any form, is deleted.
4. **Shape without derivation.** A sentence whose form matches the argument but whose content contradicts it (the sequence (2.1) ending at the fill) was matched from nearby prose, not derived from the equation or the source. Rule: every sentence that states a relation, a chain, an ordering or a bound is written from the equation, table or source sentence that defines it, with that definition open, and checked against it before it is kept. No sentence is written from another sentence of the manuscript.
5. **Cadence closure.** A sentence that ends on a qualifier or balancing phrase adding no condition was closed for rhythm. Rule: the last clause of a sentence is tested alone by deletion; if nothing is lost, it goes.
6. **Announcing structure.** Counting or naming the shape of what follows ("has six links:", "three things:", "in two parts:") before giving it. Rule: give it.
7. **Nothing that could be wrong.** A sentence with no symbol, number, name, condition, file or source is unfalsifiable, and an expert's sentence is anchored in at least one of these because the expert has them. Rule: every sentence outside a definition carries at least one specific, or is deleted. A paragraph in which no sentence names a symbol, a number, a component, a condition or a source is slop in its entirety.
8. **Fragments joined.** Two clauses lifted from different places in a source, or from two sources, and coordinated with "and", "while" or "so" assert a relation the source did not make, and lose the anchors (a formula, a section pointer, a preceding definition) that gave each its meaning where it stood. The case: "Latency acts between the prediction and the execution, and every link can lose information or add uncertainty", built from a parenthetical in the survey's §1.4 and a sentence in its §19.3, with the pointer dropped, definite articles added to the stage names, "destroy" weakened to "lose", and the two joined as if the second followed from the first. Rule: a sentence is taken from one place in one source, with its anchor, or written from one definition. It is not assembled from two. A lifted phrase keeps the article usage, the verb and the pointer it had in the source.

The procedure that follows from these: a sentence is written from a source or a definition that is open on the screen, not from memory and not from the preceding sentence; after each paragraph the page is re-read for repetition; after each list the item shapes are compared; the last clause of every sentence is deletion-tested; and the paragraph is searched for its specifics. A reviewer applies the same seven checks and rejects the paragraph, not the sentence, when two or more fail, because the failures are produced together.

The source texts are the measure. A page of the measurement study or the architecture article has no sentence that fails the deletion test. A page of the manuscript is finished when the same is true of it.

Sentences produced by this project before the rule was written and failing it: "A trading signal is worth only what survives the chain from the exchange's packet to a filled order" (rule 1a); "backs every design decision with a measurement" (promise); "The book contains measured results, descriptions of running code, designs that have not been built, and reviews of published work, and it does not let a reader confuse them" (meta-commentary; the status legend that follows is the content); "This chapter states the chain that the rest of the book follows" (announcement). Each is removed or replaced in the next revision of the preface and Chapter 2.

## 1c. Scientific English, doctoral readership, and the register floor

The book is a scientific monograph for readers at doctoral level in a quantitative or engineering discipline: researchers and practitioners who read the market-microstructure, queueing and computer-systems literatures in the original. It is written in scientific English only, the English of the research article: every noun is a defined object or a standard term of one of those literatures; every verb states a relation that holds or an operation that is performed; a quantity is named by its symbol once the symbol is introduced; a hedge states the evidence that limits a claim and nothing else; no word is used in other than its technical sense. Colloquial English is excluded: no idiom, no figure of speech (rule 1a), no trade slang ("getting a fill", "alpha", "edge", "picked off" outside its defined use in Chapter 26), no conversational verb ("get", "got", "make sure", "deal with", "look at", "come up with", "end up"), no vague quantifier ("a lot", "many", "some", "several" where a number or a bound exists), no intensifier, no contraction, and no sentence that would be refused by the editor of a journal in the field. The register models are the measurement study [@Maciejewski2026packets], the actor-model paper [@Maciejewski2026actor], the formal-semantics paper [@Maciejewski2026fastsend], the FPGA paper [@Maciejewski2026fpga] and the architecture article; a sentence that could not appear in one of them does not appear in the book.

The book does not define a limit order, a market order, FIFO priority, the mid, the spread, a percentile, a stationary process, or $P(A \mid B)$. It defines the terms that are its own or that the literature uses inconsistently (`TERMS.md`), once, in one sentence, in italics.

The survey [@Maciejewski2026survey] is a source of facts, equations, tables and references, not of exposition. Its stated readership is students without finance, and its tutorial apparatus does not enter the book: the "In words:" gloss after an equation; the "What it means:" and "Example:" lines of its notation section; the probability primer; its analogies ("as a weather simulator produces whole plausible tomorrows", "like a Boolean cast to an integer", "the winner's curse"); and examples whose purpose is to teach arithmetic rather than to state a result. An equation is followed by the definition of its symbols and the condition under which it holds, and by nothing else.

Measured by the Flesch–Kincaid formula on their prose, the register models run at grade 15 to 18, with 26 to 30 words per sentence and 1.6 to 2.0 syllables per word; the first drafts of the preface and Chapter 2, assembled from the survey, ran at 11.7 and 12.7. The lint fails a chapter whose prose falls under grade 15, 24 words per sentence or 1.6 syllables per word. Meeting the floor does not make prose scientific; falling under it shows that the tutorial register has entered. A sentence is long because its subordinate clauses carry conditions, sources and exceptions, not because clauses were joined (rule 1b.1, mark 8).

The same claim in the register that is excluded and in the register that is required:

> A passive order is filled only when everything ahead of it in its queue has been traded or cancelled. The displayed size at its price does not determine its fill probability; the volume ahead of it does.

> Under price–time priority a resting order executes only once the volume ahead of it at its price has been removed by executions or cancellations, so that its fill probability over a horizon is a function of its residual queue position rather than of the displayed size at its level, and two orders at one price carrying the same forecast can differ in that probability by an order of magnitude.

## 1c.1 Provenance is stated once, with the claim it qualifies

Provenance, which is the corpus, the instrument, the period, the host and the conditions of a measurement, appears once, beside the number or claim it qualifies, in the chapter that states it. A status tag declares a section's evidence and is not repeated in prose. No summary, no contents paragraph and no front matter carries an evidence qualifier: not "measured over a year of NQ packet captures", not "as a design", not "and not built", not "placed and routed". A reader meets the status of a chapter's content in its tag and the conditions of a number where the number is.

The case: one paragraph of the preface carried five such qualifiers, and its Chapters 1 to 3 sentence read "the arrival process of the CME market-data feed, measured over a year of NQ packet captures", in which an arrival process is measured "over" packet captures rather than estimated from them, and duration, instrument and medium are compressed into one prepositional phrase. The four status tags were written so that the prose need not do this; writing both produces the register of a compliance document. The corpus belongs to Chapter 3, the execution evaluation to Chapter 18, the unbuilt hardware of the card to Chapter 25.

## 1c.2 No apparatus in the front matter

The status tags are a device of the chapter files, the lint and the reviewer's checklist, and they are not printed. The front matter carries no taxonomy of evidence, no legend, no statement of the typographic conventions and no prose restatement of the table of contents. A reader who needs the glossary finds it in the appendices.

**What the repository implements and what the book designs is stated in one table, in the appendix about the repository, and nowhere else.** A sentence in a chapter saying that something is not built becomes false on the day it is built, and a reader cannot distinguish a stale book from a wrong one; the appendix is the one page that is revised. This is rule 1h applied to the book's own subject.

Two things are not status and stay where they are. A chapter that designs a component describes the design, and its subject is evident from the design itself, the actors, the messages, the handlers, the contracts and the evaluation the design specifies; the chapter's title and opening sentence name the design as a design, which is a statement about the subject and not about the repository. And the provenance of a number stays with the number: that a latency is an estimate rather than a measurement is a property of the figure, stated beside it (rule 1c.1), while the reason the measurement has not been made is implementation status and goes to the appendix.

The case: the preface carried four bracketed tags with a definition of each, a sentence on repeating a tag per section, a convention on italics, and a nine-sentence paragraph restating the parts. The tags came from a reviewer's recommendation that the book distinguish measurement from design, which is satisfied by saying so where the claim is made; the definitions, the legend and the parts paragraph were apparatus written to make the distinction visible in the front matter, where no reader uses it, and the parts paragraph restated the table of contents a page away (rule 1b.1, mark 3). The nine sentences of that paragraph had one shape, which is mark 1 of the same rule.

## 1d. No process residue

Facts about how the book or the repository was produced are not content about the subject and do not appear in the body of the text. Excluded: the kind of git object a tag is ("annotated"), branch and pull-request mechanics, commit hashes, how or when the author made a decision, the state of the draft ("in this draft", "pending extraction", "to be replaced"), the existence of ledgers, tools or reviews, and any sentence whose subject is the writing rather than the system. The reference release is identified once, by its tag name and commit, in the preface's reference-release section and in Appendix A, and nowhere else; the stylised status of the worked example is stated once, in Chapter 2 where the example is first given, in one sentence. Every note the writer leaves in a manuscript file is an HTML comment, never visible text, because visible text renders: the status tag, the draft number, a reminder that a figure is not yet drawn, and a question to be settled all appeared as a quoted line at the head of each chapter and were printed in the typeset output. The lint reads the tag from the comment and fails any visible status or draft note.

The case: "the system in which each transformation is examined is Kaspar-HFT at the annotated tag `book-1.0` of its repository." The adjective describes how the tag object was created, which is a property of the repository's bookkeeping, inserted into the opening sentence about the system. Correction: "the system is Kaspar-HFT", with the tag named in its own section.

## 1g. Writer-facing text does not enter the book

`STYLE.md`, `DRAFTING_PLAN.md`, `TERMS.md`, `NUMBERS.csv`, the sentence ledgers, and every instruction the author gives about the writing are addressed to the writer. An instruction about register is not a statement about the reader: "write for PhD-level scientists" fixes the level of the prose and says nothing about who may read the book, and the sentence "The reader holds a doctorate in a quantitative or engineering discipline" that was made from it was false attribution in the ledger and a falsehood in the text. The readership is stated in `OUTLINE.md`, and only from there. No sentence from them, and no sentence whose only source in the ledger is one of them, appears in the book. A convention is stated to the reader only where the reader must act on it, and only as the fact the reader needs: that italics mark a term at its definition and that Appendix E lists the defined terms is such a fact; that a number is "stated once in the chapter that owns it" is a rule for the writer and means nothing to a reader, who has no notion of a chapter owning a number.

The case: "A number is stated once in full, with its unit, source and conditions, in the chapter that owns it, and is referred to elsewhere by chapter number. A term that is the book's own, or that the literature uses inconsistently, is defined in one sentence at first use, set in italics, and listed in Appendix E." Both are rules 3 and 4 of this guide transcribed into the preface; their ledger rows named the guide as their source, which was the signal, and it was read past.

**The deletion test of rule 1b is passed only if the reader would act differently without the sentence.** A sentence that states a convention, a policy, an intention or a method is kept only if a reader who had not read it would misread something later; otherwise it is deleted. "A convention" is not by itself a condition, step or decision in the sense of rule 1b.

**No statement about the writer's access to a source.** That a paper is paywalled, was not obtained, could not be read, is unavailable, or was consulted only at second hand is a fact about the writing and not about the subject, and it is false as a general claim, since the source is available to other readers. Where a figure reached the book through an intermediary, the citation names the intermediary, which is the scholarly form and carries the same information without the note: "Menkveld (2013), as reported in [@Maciejewski2026survey, §13.1]". Which sources were read in full is recorded in the sentence ledger. The case: "the figure is taken here from the survey that reproduces it, the original being unavailable to this author".

Stating the kind of a source is not the same thing and is required where it bears on the claim: that a number is from an abstract, a vendor's datasheet, source code or an audited benchmark qualifies the evidence and stays in the text (rule 6).

The lint fails a sentence containing "owning chapter", "owns it", "first use", "the ledger", "stated once", "referred to elsewhere" outside Appendix A; the ledger check fails a row whose source column names `STYLE.md`, `DRAFTING_PLAN.md`, `TERMS.md` or `NUMBERS.csv`.

## 1h. No statement that a future event would falsify

A sentence is kept only if it will remain true for the life of the published book. The repository, the tags, the branches, the venue list, the certification status, the hardware available and the published literature all change after publication, and a sentence that is true only of their present state becomes a falsehood in the reader's hands rather than an error the author can correct.

Excluded: any reference to a repository state that is not permanent (a tag, a branch, a commit, a release name) in the reader-facing text; any count of things that grow (venues connected, handlers written, papers published) outside a [Measured] or [Implemented] section that dates it; any instruction to the reader that depends on such a state ("a reader who checks out that tag has the system the book describes"); any claim of currency ("the newest", "to date", "at present", "currently", "as of this writing"). A version-dependent fact that the reader needs in order to reproduce a result is stated in Appendix A, with the release named, where it is understood as the version a measurement was taken on and not as the state of the project.

The case: "the text refers to the repository at its tag `book-1.0`, and a reader who checks out that tag has the system the book describes." The tag exists for the writer, so that the path check can verify every reference against a fixed tree; naming it to the reader ties the text to a commit that the next tag supersedes, and promises a reader in a later year a system the project has moved past. The second clause is false in a way the tag does not cause: the book describes the risk layer of Chapter 17, the market maker of Chapter 19, the model actor of Chapter 26 and the latency-audit agent of Chapter 29, none of which is in the repository at any tag, which rule 1e would have caught had the universal been enumerated. The reader is given the repository and the status tags; the tag is named once, in Appendix A, as the release the commands of Chapters 21 to 24 were run on.

The writer's verification remains tag-based: `tools/paths.sh` and the path check in `tools/lint.py` resolve every code-font path against the current book tag, and a re-tag re-runs them. That is a check on the manuscript, not a statement in it (rule 1g).

## 2. Sentence form

Declarative. Subject, verb, object; subordinate clauses carry conditions, not emphasis. Long sentences are permitted when every clause carries information; the test is that removing any clause loses a fact.

> "Each `SocketReader` stamps every datagram with a receive time and delivers it to `MsgBuf` by asynchronous `send`, because a reader blocked on its callee drops packets under a burst."

No rhetorical questions. No second person outside the runnable case studies (Chapters 22–24), where imperative instructions are permitted ("Build the libraries. Download a recording."). No first person plural except the survey's conventions in Reviewed chapters ("we found no measured FPGA implementation of ..."), used only to mark the limit of a literature search.

## 3. Vocabulary

Technical nouns with their exact names. Before a sentence is kept, every noun in it is classified as one of three, and the classification is recorded in the sentence ledger:

1. a standard term of the market-microstructure, queueing or computer-systems literature, used in its standard sense: admitted without definition (limit order, queue position, actor in Hewitt's sense, mailbox, FIFO, percentile);
2. a term of the book, that is, the project's own vocabulary or a term the literature uses inconsistently: admitted only where `TERMS.md` shows it defined at or before the position of use, in italics, in one sentence. The project's jargon from the sources is in this class: light, execution light, shadow, shadow order, end-of-burst, publisher period, receiver transparency, actor group, tach book, slippage probe, position target, chunk, paced replay, hop, stage, service time;
3. neither: not admitted.

**No deictic back-reference across a sentence or paragraph boundary.** "Of this kind", "such a system", "these systems", "the latter", "the former", "as above", "this approach", "the aforementioned": each replaces the name of a thing with a pointer to where the thing was named, and the reader must look back for an antecedent that is in another sentence or another paragraph. The thing is named, however often naming it repeats the name; repetition of a name is not a fault. Within one sentence a pronoun or a demonstrative whose antecedent is unambiguous is admitted. The case: "Chapters 1 to 3 states which businesses operate systems of this kind ... and what each requires of such a system" pointed twice at "high-frequency trading systems", which stood two sentences earlier in another paragraph.

**A noun phrase that compresses a stated fact into a label is a coined term.** "The measured feed", "the shipped actors", "the generated handlers", "the designed market maker": each is a definite reference to something the reader has not been given under that name, and each is imprecise, because the compression drops what was measured, shipped, generated or designed. Either the phrase is entered in `TERMS.md` and defined at first use, or the full phrase is repeated, or the sentence is rewritten to carry the fact. The construction to watch is a definite article with a participle and a noun; the lint reports it for classification.

The classification of rule 3 is positive, not a lookup. A term invented while writing is absent from `TERMS.md` by construction, so the lint's check on listed terms is blind to it, and the writer's own reading cannot be relied on, because a phrase he coined reads to him as a description. Every noun phrase of the chapter is therefore listed in the sentence ledger with its class before the chapter is shown; a phrase whose class cannot be named is the third kind and is deleted.

Names fixed for the book, which are used and for which no synonym is admitted. Each is a standard term of its own literature and therefore class 1, needing no definition; what the rule fixes is which of several available names is used. *Machine learning models* for the models of Chapters 7 and 8, never "learned models", which is the survey's category name and not the literature's, and which does not distinguish those chapters from Chapters 4 to 6, every model of which is also fitted to data; *deep networks* where the subject is the network architectures of Chapter 7; *learned policies* where the subject is the reinforcement-learning policies of Chapter 8, that term being standard in its own literature.

A code identifier (`light22`, `OB`, `SOM`, `MsgBuf`) is a name, not a term; it is introduced at first mention in code font with its role in one clause and the file that defines it. The preface and any other front matter precede every definition and therefore contain no term of class 2. The case: "each execution light" stood in the first sentence of the preface, copied from the architecture article, where its readers had met lights in earlier posts; the book's reader had met nothing.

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

### 7.1 Titles and headings state their content

A reader opens a book to find something, not to be surprised. A title, a part name, a section heading, a figure caption and a table caption therefore state what the thing contains, as a noun phrase, and are informative read alone, out of sequence, in a table of contents or in an index. A reader scanning the contents decides from the title whether the chapter holds what they need; a title that withholds its content costs them a page to learn what a line could have told them.

Excluded: a question, rhetorical or otherwise ("Who needs a microsecond"); an imperative or a slogan ("Don't vibe code"); suspense and the colon-and-reveal, where the part before the colon names nothing ("The tension:", "The surprise:"); a journalistic appositive ("Actors, and why the conventional wisdom says no"); a label for the chapter's place in the book rather than its content ("Assembly I", "Case study", "Interlude"); a metaphor (rule 1a); and a title that names a framing the book does not use ("From order-book model to live order").

A title does not count its items, and does not refer to an item by its position. "The market maker's two risks" counts, becomes wrong if a third is treated, and leaves the reader to find out from the text which risks are meant; "Adverse selection and inventory in market making" names them. "The common requirement and the divergent one" points at the second item instead of naming it; "The order-level book and the strategy interface" names both.

A subtitle after a colon is admitted when the first part names the subject and the second narrows it: "Synchronous delivery: `fast_send`", "Inference time and the placement of a model". The author's own phrases, where they are slogans, stand as epigraphs under a descriptive title, not as titles.

The register models are the section headings of the architecture article and the papers: "The framework", "Design principle: topology is a deployment decision", "The actor library", "The execution layer", "The strategy interface", "Process assembly I: the live CME trader".


Numbered sections and subsections. A chapter opens with its status tag and a paragraph stating what it establishes; it closes with a numbered list of the results it established, as the architecture article's Summary does, not with a recapitulation.

> "1. Correctness is established before topology. ... 2. The strategy is one actor with two handlers. ... 3. Replay, simulation on live data, and live trading are one graph ..."

Lists are numbered when order or count matters, bulleted otherwise; each item is a complete sentence or a parallel noun phrase. Tables carry a caption above ("Table 4. Passive and aggressive execution at nearly matched participation, zero simulated latency. Cost in ticks per contract (ES tick 0.25 points, USD 12.50). Intervals 95%, clustered by session."); figures carry a caption below beginning "Figure N." and stating what the figure shows, not what it means.

## 8. Code

Code blocks are taken from the reference release `book-1.0` and cite the file. They are shortened by elision marked `// ...`, never by paraphrase. Configuration blocks and command lines are quoted exactly. Expected output is quoted, not described.

## 9. Citations

Numbered references per chapter in the papers' form, with arXiv identifiers and DOIs; Zenodo and arXiv records cited by section and table ("[3, §8]", "[2, Table 8]"). The author's own work is cited as any other work. Repository files are cited by path at the tag.

## 10. Spelling and punctuation

The language is named "C++", never with a standard suffix ("C++20", "C++17"); the standard the build requires is stated once, in Appendix A, as a compiler flag.

British/Canadian spelling as in the sources: summarise, realisation, licence (noun), quantisation, behaviour, centre. Serial comma not used. No em dashes; a colon or a new sentence. Units with a space and SI symbols: 7.5 µs, 250 MHz, 64-byte. Percentages as "about 20%". Thousands with commas: 30,044,560.

## 11. Reuse of the author's prose

A reused sentence is not exempt from rule 3: its nouns are classified at the position where it is reused, not where it was written, and a term defined for the source's readers and not for the book's is replaced or defined. Where the author has already written the sentence in one of the register models (the measurement study, the actor-model paper, the formal-semantics paper, the FPGA paper, the architecture article), the book uses it, re-sequenced and de-duplicated, with the citation to the source kept in the drafting notes. A sentence from the survey, the connectivity and design-audit articles, or a Substack essay is a statement of fact to be restated in the register of rule 1c unless it already meets rules 1a to 1c, which is checked sentence by sentence and not assumed. New prose is written to match the sentence immediately before and after it. A paragraph is finished when a reader cannot tell which sentences were reused.

## 12. Mechanical checks (run by `tools/lint.py` on every chapter before a PR)

- second person outside Chapters 22–24
- time- and version-dependent statements from rule 1h (book-1.0 and any tag, branch or commit name outside Appendix A; currently, at present, to date, as of this writing, the newest), reported as failures
- statements about the writer's access to a source from rule 1g (unavailable to, not obtained, could not be obtained, paywalled, at second hand, this author), reported as failures
- writer-facing text from rule 1g (owning chapter, owns it, first use, the ledger, stated once, referred to elsewhere), reported as failures; a ledger row whose source is a writer-facing file, reported as a failure
- sentences about the book from rule 1f ("This book", "this chapter", "the book describes/presents/covers/argues", "in this book"), reported as failures; figures of dependence (rest on, build on, hinge on, turn on, stem from, flow from) added to the rule 1a carriers
- verbs of position without a position from rule 1e (placed by, situated in, located in, positioned as, framed as, cast as), reported as failures
- banned relation verbs from rule 1e (fix, drive, shape, inform, underpin, ground, anchor, capture, enable, allow, ensure, support, reflect, speak to, address, leverage) used as verbs, reported as failures; universals (each, every, all, no, always, never) reported as warnings for the enumeration check
- "C++" followed by a standard number (rule 10), reported as a failure outside Appendix A
- process residue from rule 1d (annotated tag, in this draft, pending, pull request, branch, commit hash, pushed, ledger, lint), reported as failures outside the preface's reference-release section and Appendix A
- evidence qualifiers in a summary or in front matter from rule 1c.1 (measured over, as a design, and not built, placed and routed, in replay), reported as failures outside the chapter that states the claim
- slop markers from rule 1b (the framing openers, abstract noun stack, hedge-and-reassure and evaluative glue lists), reported as failures; the three tests of rule 1b are applied by the writer and the reviewer, not the lint
- figurative carriers from rule 1a (worth only, is worth what, survives, chain, link, earns its place, buys you, pays for itself, the race to, wins, the whole point, under the hood, market personification), printed as warnings for a human check and not counted as failures; a quantitative "is worth" followed by a defined quantity is not a carrier
- question marks outside quoted material
- banned words (section 3)
- a number with no `NUMBERS.csv` row
- a code-font path that does not exist at `book-1.0`
- a term in `TERMS.md` used before its defining chapter, the preface included
- deictic back-references (rule 3: of this kind, such a system, these systems, the latter, the former, as above, this approach, the aforementioned), reported as failures
- definite article with a participle and a noun (rule 3: the measured feed, the shipped actors), reported for classification
- a number inside a section tagged [Designed]
- word count against the chapter's share of its group's budget
