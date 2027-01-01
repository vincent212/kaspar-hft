# Terminology and ownership ledger

One row per term or repeated fact. Chapter numbers are revision 8 (2027-01-01). "First use" is the chapter in which the term is defined; the lint flags any earlier use, the preface included. Class-1 (standard) terms are not listed; only the book's own terms and repeated facts are.

| Term / fact | First use (chapter) | Owning chapter | One-line definition | Glossary |
|---|---|---|---|---|
| fast_send | 2 | 2 | synchronous delivery in which the sending thread acquires the receiver's exclusive-access lock and runs the receiver's handler inline, taking the reply as a value | yes |
| receiver transparency | 2 | 2 | the property that a handler is written identically for synchronous and asynchronous delivery and does not depend on the mode, the executing thread, or whether the sender is blocked | yes |
| actor group | 2 | 2 | a set of actors co-scheduled on one thread behind one shared mailbox | yes |
| call chain | 2 | 2 | the thread-local ordered set of actors whose handlers are executing on a thread by synchronous invocation | yes |
| hop | 2 | 10 | one delivery of a message from one actor to the next on a path | yes |
| the `last` flag | 2 | 2 | the boolean returned by a mailbox pop stating that the mailbox is now empty | no |
| floor | 2 | 2 | the intercept of the per-message latency model, the latency of a message first in its packet arriving to an empty mailbox | yes |
| slope | 2 | 2 | the per-message decode-and-book cost in the per-message latency model | yes |
| link | 3 | 3 | the pair of rings, one per direction, that joins one CPU actor to one port of one FPGA process | yes |
| stand-in | 3 | 3 | the CPU object that represents an FPGA actor to CPU actors and encodes their sends into the link | yes |
| envelope | 3 | 3 | the 64-byte message format used in the card's FIFOs, across PCIe and on the CPU bridge | yes |
| residual latency | 3 | 3 | the time from a packet's last byte to the last output of the card | yes |
| counted boundary | 3 | 3 | the dataflow functions that move a known number of envelopes between a top level's ports and its tasks so that co-simulation terminates | no |
| global-queue semantics | 4 | 4 | the calculus with one thread, the home thread of every actor, and one FIFO queue in place of per-actor mailboxes | yes |
| send-then-wait | 4 | 4 | the pattern in which a caller sends a request and its frame blocks until a reply message arrives | no |
| relative slippage | 8 | 8 | the mean of the buy and sell legs' slippage against the arrival mid of a window, equal to half the difference of the two legs' volume-weighted fill prices | yes |
| order-placement rate | 8 | 8 | the fraction of qualifying adds the algorithm shadows | yes |
| cancel mirroring | 8 | 8 | cancellation of a shadow on the delete or trade message carrying the followed order's identifier | yes |
| socket-to-book latency | 2 | 2 | the interval from the software timestamp at the socket read to the publication of the book update | yes |
| publisher | 3 | 10 | the exchange system that packs matching-engine messages into packets and sends them | yes |
| publisher period | 3 | 10 | the minimum period between two consecutive packets from the exchange's market-data publisher, its service time per packet; about 7.5 µs on NQ | yes |
| burst | 2 | 10 | a run of packets arriving closer together than a stage's service time; used in its plain sense, not defined in italics | yes |
| transaction | 3 | 10 | one matching-engine event, all messages carrying one transactTime | yes |
| stage | 2 | 10 | one actor of a tandem with the service it performs | yes |
| service time | 2 | 10 | the time a stage spends on a message when nothing is queued ahead of it | yes |
| queueing wait | 2 | 10 | the time a message spends behind predecessors before its service begins | yes |
| end-of-burst | 8 | 10 | | yes |
| the six rules | – | – | (unassigned: Chapter 10 states eight rules in Section 10.16 and does not use this phrase) | no |
| ingest chain | 11 | 11 | the sequence of actors through which a datagram passes before it reaches a book | yes |
| tach book | 11 | 11 | | no |
| light | 8 | 8 | | yes |
| execution light | 8 | 8 | | yes |
| light bank | 8 | 8 | | no |
| position target | 8 | 8 | | yes |
| shadow | 8 | 8 | | yes |
| shadow order | 8 | 8 | | yes |
| grace window | 8 | 8 | | yes |
| fill inference | 5 | 5 | the rule by which a simulator decides from recorded events whether and when a simulated order executes | no |
| chunk | – | – | (unassigned: no chapter of revision 8 uses the term; row kept for reassignment) | no |
| implementation shortfall | 1 | 7 | | yes |
| reservation price | 6 | 6 | the price at which a market maker holding $q$ units is indifferent between keeping the position and trading one unit; under exponential utility and an arithmetic Brownian reference price, $r = s - q\gamma\sigma^2(T-t)$ | yes |
| skew | 6 | 6 | the displacement of the midpoint of a market maker's two quotes from the reference price; in Section 6.13 a function of the inventory and of the imbalance at the best | yes |
| slippage probe | 9 | 9 | | no |
| paced replay | 9 | 9 | | no |
| half-life | 5 | 5 | the delay over which the expected value of a signal falls to one half | yes |
| batch one | 5 | 5 | inference on one input per forward pass, the case of a trading system that needs one prediction for the event that has just arrived | yes |
