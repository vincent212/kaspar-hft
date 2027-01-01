# Chapter 3. The actor model on an FPGA

<!-- source: Zenodo 24573048 (Maciejewski 2026, FPGA actors), read in full; supplemented by mdp3_fpga/DESIGN.md, mdp3_fpga/README.md and actors/fpga at book-1.0. Sentences taken from the paper are re-sequenced under its own section order. -->

A field-programmable gate array attached to the network port processes the bytes of a packet as they arrive, and a decoder built on it overlaps decoding with reception, which a software handler cannot do: a software handler begins processing a packet only once the entire packet is in memory and then decodes its messages sequentially, so that its service time grows with the contents of the packet, and during a burst packets queue whenever that service time exceeds the interval between arrivals. Chapter 10 measures that interval on the CME feed: *transactions* at the matching engine arrive in near-critical self-exciting clusters, and the exchange's market-data *publisher*, which sends at most one packet per *publisher period* of about 7.5 µs, transmits a burst as a train of packets one period apart, most of them one message long, so that a receiver that handles every packet within one period does not queue, and above that period a queueing tail appears and grows much faster than the service time. Kernel bypass removes the operating system from the receive path but changes neither where the decode is performed nor when it can begin. The established approach in trading moves the work onto an FPGA at the network port, at the cost of a second system: hardware written in a hardware description language by a different team, connected to the software through a hand-built register interface, and tested separately from it.

The question of this chapter is whether the actor model of Chapter 2 spans that boundary: whether actors with private state and handlers that send messages run on the card as they do on the CPU, with the two sides exchanging messages as two CPU actors would [@Maciejewski2026fpga]. For a system built entirely of actors the consequence is practical. If the model ends at the PCIe slot, moving a stage onto the card requires rewriting that stage, and its neighbours, in a different discipline; if the model extends across the slot, a stage is moved without change to its neighbours. On a CPU an actor reference is a pointer, a mailbox is a dynamically allocated queue, a message is a heap object, and a thread executes a loop that dequeues and dispatches messages. A circuit provides none of these in the form a CPU runtime uses: its connections are wires fixed when the design is built, its memories are sized at build time, and there is no thread, only logic evaluated on every clock edge. The chapter therefore derives, for each element of the model, a hardware realisation that leaves the interface seen by an actor's author unchanged. Five changes carry the model onto the card and across the bus. Each process, one actor or a group of actors, becomes a free-running hardware task whose body is a single step, dequeue one message, run its handler and write the messages the handler sent, and when pipelined the process starts a step every clock cycle. Every connection is fixed at build time and no pointer is stored: an actor reference is a port number and an actor id, a handler's sends are written to a small fixed outbox, and each actor type has a single instance in the design. `fast_send` is retained on the card between members of one group as an inline call, and the build rejects any `fast_send` that would leave the group. A single message format, a 64-byte envelope declared once in C++, is used in the card's FIFOs, across PCIe and on the CPU. The CPU–card link is a pair of rings laid out for PCIe: each side only writes across the bus and only reads its own memory, the reader consumes a slot when its sequence number appears, and the mailbox of the receiving CPU thread polls the card's ring directly, so that no thread routes messages between the two sides. The result is a statically configured implementation of the actor model: the programming interface is preserved, and its execution is specialised to a circuit whose connectivity, capacities and actor instances are fixed when the design is built. The framework and the market-data handler built on it are verified with C++ models, Vitis HLS C simulation, synthesis, RTL co-simulation, and place and route for the card's device, and each figure below states which of these it derives from.

## 3.1 FPGAs and high-level synthesis

An FPGA is a device of configurable logic: lookup tables, each computing an arbitrary small Boolean function; flip-flops, which hold state from one clock edge to the next; block RAMs; arithmetic slices; and a programmable interconnect that joins them. A design configures the fabric into a fixed circuit, and all of its logic operates concurrently on every clock cycle: a design with five stages consists of five blocks of logic operating in parallel rather than one processor executing them in turn. Two quantities characterise a stage of such a circuit. Its latency is the number of clock cycles from an input to the corresponding output. Its initiation interval (II) is the number of cycles between the acceptance of successive inputs: at II = 1 a stage accepts a new input every cycle while earlier inputs are still in flight, and at II = 2 it accepts one every other cycle and sustains half the throughput. A stage may have a latency of many cycles and still achieve II = 1. Latency bounds a request–reply chain; II bounds throughput, and therefore determines whether a burst queues.

High-level synthesis (HLS) compiles a C++ function into such a circuit. AMD's Vitis HLS schedules the function's operations into clock cycles, maps its arrays to registers or block RAM, and implements `hls::stream` objects as FIFOs [@VitisHLS]. Two constructs express concurrency. A dataflow region executes the functions it calls concurrently over one batch of data and returns when all have completed, which suits an accelerator invoked on a block of work. An `hls::task` is implemented as a circuit that runs for as long as the device operates: it is never called, never returns, and communicates only through streams. The framework is built on tasks because a market-data feed has neither batches nor an end. HLS accepts a subset of C++. Pointers are synthesisable when HLS can determine their target at compile time, for instance a pointer argument bound to a memory or stream interface, or a pointer into a local array; a pointer stored in an object and dereferenced later, whose target is selected at run time, falls outside the subset, as do dynamic allocation, virtual dispatch and recursion. The CPU actor framework of Chapter 2 uses all four, and in particular its actor references are pointers whose targets are chosen at run time.

## 3.2 Related work

**Dataflow actors.** Kahn process networks describe processes joined by unbounded FIFOs with blocking reads [@Kahn1974]; synchronous dataflow sets the token rates so that schedules and buffer sizes can be computed at compile time [@Lee1987]. The CAL actor language gave dataflow actors explicit state and firing rules, and was designed to target both software and hardware [@Eker2003]. StreamBlocks compiles CAL actor networks for heterogeneous CPU/FPGA platforms, partitioning one network between processors and Vitis HLS-generated hardware [@Bezati2020; @Bezati2021]; Orcc translates the same RVC-CAL programs into both software and hardware descriptions [@Yviquel2013], and Xronos synthesises them to RTL [@Bezati2013]. CAPH describes stream-processing applications as networks of dataflow actors exchanging tokens over unidirectional channels, each actor's behaviour written as pattern-matching rules, and compiles them to SystemC and synthesisable VHDL [@Serot2011]. In the actor-oriented design of Ptolemy II, models built from actors and models of computation describe both hardware and software, and a code generator produces synthesisable VHDL from them [@Lee2003; @Leung2008]. The model of computation in the dataflow systems differs from the one used here. A dataflow actor fires when tokens are available on its input ports, and its network is a static graph of ports; an actor in the sense of Hewitt and Agha, and of Kaspar-HFT, has a mailbox, handles typed messages one at a time, addresses other actors by reference, and replies to the sender of the current message. The FPGA actors of this chapter retain the second model on the card, so that CPU actors and FPGA actors are interchangeable from the perspective of their peers.

**Message passing across CPUs and FPGAs.** TMD-MPI implements a subset of MPI for embedded processors spread over several FPGAs, joined by FIFO links within a chip and multi-gigabit links between chips; a message-passing engine lets hardware engines take part in the same protocol as the processors, and a later version adds x86 processors to the same programs [@Saldana2006; @Saldana2006b; @Saldana2010]. Galapagos provides a hardware stack for clusters of FPGAs in the cloud, whose communication layer, written in HLS, carries messages between streaming kernels on FPGAs and CPUs over the network [@Tarafdar2018; @Eskandari2019]. Shoal offers a partitioned global address space with one application programming interface for hardware and software [@Sharma2021]. In TMD-MPI, Galapagos and Shoal the unit of communication is an MPI rank, a streaming kernel or a shared address space; here it is an actor with a mailbox, references and reply, and the interconnect is the PCIe bus between a single card and its host.

**One language for CPU and FPGA.** Lime is a Java-compatible language whose tasks, connected into stream graphs, compile to bytecode, C or Verilog [@Auerbach2010]. Kiwi synthesises C# programs that use threads, monitors and channels into circuits, with a library that runs the same constructs on .NET threads [@Singh2008]. LegUp synthesises the parallel regions of Pthreads and OpenMP programs into hardware that runs alongside a soft processor [@Choi2013]. Lime, Kiwi and LegUp bring a general-purpose language or threading model to the FPGA; the present work brings a single concurrency model, that of the actor framework already used on the CPU side, with its interface unchanged.

**Threads in hardware.** ReconOS carries the multithreaded programming model into reconfigurable hardware, with hardware threads that synchronise and communicate with software threads through operating-system services [@Lubbers2009]. hthreads runs each thread of one Pthreads program either on the CPU or synthesised on the FPGA [@Andrews2008]. BORPH runs hardware designs as UNIX processes that communicate with software processes through inter-process communication and a file interface to the hardware's registers and FIFOs [@So2008]. Coyote asks which operating-system abstractions make sense on an FPGA in a hybrid system and provides them as a shell [@Korolija2020]. ReconOS, hthreads, BORPH and Coyote import a CPU programming model onto the FPGA. The actor model requires less: neither shared memory nor synchronisation primitives, only message delivery, which on an FPGA is a FIFO.

**Elements and channels across PCIe.** ClickNP programs network functions as elements joined by channels that are FIFOs; the same element compiles either for the FPGA or to a CPU binary, and each connection between a host element and an FPGA element is a slot of a PCIe channel [@Li2016]. Its structure is close to that of the hybrid system of Section 3.6, components that run on either side and communicate through FIFOs and PCIe channels, but its components are dataflow elements on a fixed graph of channels rather than actors that address each other by reference. On the card, the present framework uses the same mechanism as Vitis HLS's free-running tasks connected by streams.

**Message-passing processes in hardware.** The prior work closest to mailbox actors on an FPGA synthesises Erlang: Takebayashi et al. generate a controller from Erlang processes communicating by message passing [@Takebayashi2016], and Azuma et al. map each Erlang process to its own circuit with a private memory bank and arbitrate send requests on a bus [@Azuma2017]. These synthesise the processes of one embedded controller and do not pair the hardware processes with actors on a host CPU. The C++ Actor Framework has been extended to OpenCL kernels on GPUs [@Hiesgen2015]; FPGA targets are not part of that work.

**FPGAs in trading.** Morris, Thomas and Luk parsed, decompressed and filtered a market-data feed on an FPGA attached to the network [@Morris2009]; Litz, Leber and Geib offloaded UDP processing to hardware in a trading accelerator programmed through a domain-specific language [@Litz2011]; Lockwood et al. described a library of FPGA blocks for networking and financial protocol parsing, with an example application at 10 Gb/s line rate and a fixed end-to-end latency of 1 µs [@Lockwood2012]. The three are implemented as hardware designs and connected to software through device-specific interfaces. Decoding on the card is therefore not itself the contribution of the paper; the contribution is a programming model in which the card's stages are actors of the same system.

The combination is, to the paper's knowledge, provided by no prior system: a C++ mailbox-actor programming interface, typed messages, actor references, reply and groups, whose actors are synthesised into FPGA processes; synchronous in-group delivery as an inline call; and communication over PCIe with the actors of an existing CPU actor runtime, integrated as one of its mailbox kinds, such that neither side's handlers depend on where their peers run. The paper does not claim to be the first to place actors, or actor-like dataflow components, on an FPGA. Table 3.1 compares the programming semantics with those of the two closest families of prior work.

Table 3.1. Programming semantics of dataflow actors (CAL, as compiled by StreamBlocks and Orcc), ClickNP elements, and the FPGA actors of this chapter, as presented in the cited work. From [@Maciejewski2026fpga, Table 1].

| | Dataflow actors | ClickNP elements | FPGA actors |
|---|---|---|---|
| Activation | tokens available on input ports and a firing rule | data on input channels | delivery of one message |
| Addressing | fixed ports of a static network | fixed channels of an element graph | actor reference: port and actor id |
| Unit of communication | tokens on typed ports | data on channels | typed messages in a 64-byte envelope |
| Sender identity | implicit in the channel | implicit in the channel | source actor id in the envelope header |
| Reply | a token on a return channel | data on a return channel | built-in reply to the sender |
| Synchronous call | none | none | `fast_send`, inline within a group |
| Placement | partitioned between CPU and FPGA by the compiler | element compiled for FPGA or CPU | actor on CPU or FPGA with the same interface |
| CPU runtime | generated | ClickNP host runtime | an existing CPU actor framework, through a mailbox kind |

## 3.3 Motivation for actors on the card

A high-frequency trading system competes on the time between the arrival of a market-data packet and the departure of the order it triggers, and on the tail of that time as much as its median. The critical path runs from the network port through the feed handler, the order books, the signal and the risk checks to order entry, and every stage on it is a candidate for hardware. FPGAs attached to the network port are the established means of shortening the path, because they process bytes as they arrive and do not suffer the scheduling and memory effects that produce tails on a CPU. The question for a trading system built from actors is therefore how its latency-critical stages can be moved onto the card without abandoning the programming model in which the rest of the system is written.

The case for actors on a CPU (Chapter 2) was isolation: each actor holds its state privately and communicates only through messages, so there are no data races and no locks in user code, and a handler is reasoned about one message at a time. On an FPGA the same properties make a circuit composable. A well-formed hardware block owns its registers, communicates through handshaked streams, and processes one input at a time in each pipeline stage; hardware designers adopt this structure because state shared between blocks is as hazardous in a circuit as in a program, two blocks that write one register requiring arbitration and a combinational path through two blocks coupling their timing. The actor discipline, private state, communication only through messages and a single writer per channel, is the discipline under which independently developed blocks compose, and the framework admits no other. A trading system is a pipeline of stages, feed handler, books, signal, risk and order entry, and which of them belongs on the card is an engineering decision that changes over the lifetime of a system, as Chapter 2 found for the placement of actors on threads; if the card uses a different programming model each such decision entails a rewrite, and if it uses the same model the decision is a change of placement, the stage's handlers being recompiled for a different target while its peers continue to send it the same messages. An actor is tested by sending it a message and checking the messages it sends in response, independently of where it runs, and because the same actor code compiles as standard C++ a design is simulated clock by clock in software over a recorded trading session before it is synthesised (Section 3.12). The model also has costs on the card: the framework forbids constructs that HLS cannot synthesise, which restricts the actor's author; every queue has a capacity fixed at build time; and a CPU thread that receives from the card must poll, which occupies a core.

## 3.4 Requirements of a hybrid data path

As on the CPU, the figure of merit is the tail of the latency distribution rather than its mean. A stage on the card is of use only if its own latency is bounded and independent of load; a stage that queues under a burst moves the tail without removing it. A 10 GbE link delivers 8 bytes every 6.4 ns. A stage that accepts a new input every cycle at 250 MHz, 4 ns, processes 16 Gb/s and cannot fall behind the link; a stage with II = 2 at the same clock processes 8 Gb/s and queues under any sustained burst. The receive path is the sequence of processes a packet traverses from the network port to the order book, and every process on it must achieve II = 1. PCIe is asymmetric: a write is posted, the writer issuing it and proceeding, whereas a read is non-posted and requires a round trip in which the reader waits for the completion, which on current hardware takes several hundred nanoseconds; a link that reads across the bus incurs a round trip for every message, and a link in which each side only writes across the bus and only reads its own memory incurs one posted write. An interrupt adds a kernel entry and a scheduler wake-up to the delivery of every message, so the receiving thread must poll its own memory. Actors on either side must be written, addressed and tested in the same way, and neither side's handlers may depend on where their peers run, which is the receiver transparency of Chapter 2 extended from the delivery mechanism to the location of the peer.

## 3.5 The actor model on the FPGA

Table 3.2 summarises the mapping. The code resides in `actors/fpga` of the repository and is restricted to the dialect of C++ that Vitis HLS accepts.

Table 3.2. The actor model on a CPU and on the FPGA. The code an actor's author writes, state, handlers, `send`, `reply` and `fast_send`, is identical in both columns. From [@Maciejewski2026fpga, Table 2].

| Element | CPU | FPGA |
|---|---|---|
| Process | a thread running a dequeue–dispatch loop | an `hls::task`: a circuit that runs one step per clock for as long as the device is powered |
| Actor reference | a pointer to the actor | a port number and an actor id, fixed when the design is built |
| `send` | enqueue a heap or pooled message on the receiver's mailbox | one write into a FIFO with one writer and one reader |
| `reply` | send to the message's sender | send on the port the message came in on |
| Mailbox | a queue, one of four kinds | the FIFOs plugged into the process's ports, read round-robin |
| Group | actors sharing one thread and one mailbox | actors sharing one process, with a FIFO of the group's own for sends between members |
| `fast_send` | the sender's thread runs the receiver's handler under its lock | an inline call between members of one group; a target outside the group does not compile |
| Message | a C++ object, any fields | a 64-byte envelope: 12-byte header, 48-byte payload of integers, 4-byte sequence number |
| Memory | a pool | registers and FIFOs, sized at build time |

**Processes as free-running HLS tasks.** On the CPU an actor or a group of actors is executed by a thread whose loop dequeues a message from the mailbox, dispatches it to the handler for its type, and repeats. On the card this role is taken by a *process*: a function, run as an `hls::task`, whose body is one step of that loop. A step reads at most one message from the process's input FIFOs, delivers it to the member actor identified by the message's destination id, executes that actor's handler for the message type, and writes out the messages the handler sent. The handler table is a switch on the message id, which HLS implements as a multiplexer, and the state of the process, the members of its actors, is held in registers that persist across steps. The actor's author writes the same code as for a CPU actor. The running example is the ping-pong pair in `actors/fpga/examples/ping_pong`. The messages are plain structs with a fixed id, and `KFPGA_FIELDS` lists the fields that are transmitted, which is all the encoder requires; the same header is compiled into both the FPGA design and the CPU program, so that the ids and the field lists are defined in one place:

```cpp
struct Start : kfpga::Message<300> { uint32_t rounds = 0; KFPGA_FIELDS(rounds) };
struct Ping : kfpga::Message<301> { uint32_t count = 0; KFPGA_FIELDS(count) };
struct Pong : kfpga::Message<302> { uint32_t count = 0; KFPGA_FIELDS(count) };
struct Done : kfpga::Message<303>
{
   uint32_t final_count = 0;   // count carried by the last Pong
   uint32_t rounds = 0;        // round trips completed
   KFPGA_FIELDS(final_count, rounds)
};

// Actor ids, shared by both sides
constexpr ActorId kTestbench = 0;
constexpr ActorId kPing = 1, kPong = 2, kSyncPing = 3;
constexpr ActorId kCpuPing = 8, kCpuPong = 9, kCpuDriver = 10;
```

`PongActor` answers every `Ping` with a `Pong` carrying the same count. `PingActor`, on receiving a `Start`, performs the requested number of round trips against the actor to which its `pong` reference is bound, and reports `Done` to the actor named by its `starter` reference:

```cpp
struct PongActor : kfpga::Actor<PongActor>
{
  static constexpr ActorId kId = kPong;
  uint32_t pings = 0;

  KFPGA_HANDLERS(KFPGA_ON(Ping, on_ping))

  void on_ping(const Ping &m)
  {
    ++pings;
    Pong r;
    r.count = m.count;
    reply(r);
  }
};

struct PingActor : kfpga::Actor<PingActor>
{
  static constexpr ActorId kId = kPing;
  kfpga::ActorRef pong;      // bound in the top
  kfpga::ActorRef starter;   // gets Done
  uint32_t rounds = 0;
  uint32_t replies = 0;

  KFPGA_HANDLERS(KFPGA_ON(Start, on_start) KFPGA_ON(Pong, on_pong))

  void on_start(const Start &m)
  {
    rounds = m.rounds;
    replies = 0;
    Ping p;
    p.count = 1;
    pong.send(p, this);
  }

  void on_pong(const Pong &m)
  {
    ++replies;
    if (replies < rounds)
    {
      Ping p;
      p.count = replies + 1;
      pong.send(p, this);
      return;
    }
    Done d;
    d.final_count = m.count;
    d.rounds = replies;
    starter.send(d, this);
  }
};
```

Neither actor specifies where the other runs. `pong` and `starter` are bound in the design header: the same two actors run as two processes on the card, as one group, or against CPU actors across PCIe, and only that header changes. The base class uses the curiously recurring template pattern instead of virtual functions, because HLS does not synthesise virtual dispatch. A process is connected to its peers through ports, numbered in the order in which the top-level design connects them. A port is one end of a link, which consists of the FIFO the process reads and the FIFO it writes. Every FIFO has exactly one writer and one reader, and there are no routers; several actors in one group may send on the same port, but because they form one circuit that executes one handler at a time the FIFO still has a single writer. A process reads its ports in round-robin order, and a step that finds no input performs no action.

**Static wiring without stored pointers.** On a chip every connection is a wire fixed when the design is built. HLS can follow a pointer only if it can determine its target at compile time, which a pointer stored in an object and dereferenced later prevents, and Vitis HLS rejects such a design with the error `pointer to pointer is not supported`. The CPU framework stores exactly such pointers: an actor reference points to a mailbox, a group holds pointers to its actors, and an actor holds a pointer to the sender it replies to. On the card each is represented without a pointer, and the code an actor's author writes is unchanged. The top-level design determines what each port is connected to, so that, as on the CPU, an actor has no knowledge of where its peers are; a port number is a small constant that the compiler resolves into fixed wiring. A handler cannot access the FIFOs, since doing so would again require a stored pointer; `send` and `reply` therefore write the envelope and its port into a small fixed outbox inside the actor, and when the handler returns the process writes each entry to the FIFO of its port through a switch on the port, a multiplexer in hardware. `reply` uses the port on which the current message arrived, which routes a reply back without a sender pointer. The outbox holds four envelopes, so a handler may send at most four messages; hardware requires a fixed bound, and exceeding it raises an assertion in software and C simulation. A group locates its members, and a `fast_send` locates its target, by type rather than by pointer, so a design may contain at most one actor of each type; supporting several actors of one type requires an instance number in the type. A process function receives its streams as arguments and constructs its port table on every call, which is possible because the step and all functions it calls are inlined: after inlining, the FIFO of each port is a fixed stream, and no port is selected by a variable index.

**Message delivery through FIFOs.** On the CPU an asynchronous send allocates a message, enqueues it under the mailbox's synchronisation and returns, and a thread later dequeues it, acquires the receiver's lock and runs the handler. On the card a send is a single write into a FIFO, and the receiving process consumes it on a later cycle. No allocation, lock or scheduler is involved, because the FIFO is a hardware queue with one writer and one reader and the receiving process runs continuously. A FIFO between two processes adds approximately one cycle of latency and is implemented in registers or block RAM, depending on its depth. A full FIFO stalls its writer, as a full ring stalls a CPU writer; between the actors of the handler of Section 3.9 this does not occur, since every process runs at II = 1 and sends at most one message per step, so that each process consumes its input as fast as it can be produced.

**Groups and `fast_send` on the card.** Several actors share one process when declared as `kfpga::Group<A, B, ...>` in the design header. As in a CPU group the members execute one handler at a time. A send between members passes through the group's own queue, a FIFO inside the process that subsequent steps read before the ports; a `fast_send` between members is an inline call of the target's handler without a FIFO, and its reply is returned as a value, as on the CPU. `SyncPing` performs the same round trips as `PingActor` but uses `fast_send`, and therefore requires `PongActor` in its own group; it names that type with `KFPGA_FAST_SEND` and reaches it through a `GroupRef`, and each call executes `PongActor::on_ping` inline and returns the reply by value:

```cpp
struct SyncPing : kfpga::Actor<SyncPing>
{
  static constexpr ActorId kId = kSyncPing;
  static constexpr uint32_t kMaxRounds = 1024;      // fixed loop bound, as HLS needs

  KFPGA_FAST_SEND(PongActor)         // its group must hold PongActor too
  kfpga::GroupRef<PongActor> pong;
  kfpga::ActorRef starter;

  KFPGA_HANDLERS(KFPGA_ON(Start, on_start))

  void on_start(const Start &m)
  {
    Done d;
    for (uint32_t i = 0; i < kMaxRounds; ++i)
    {
      if (i >= m.rounds)
        break;
      Ping p;
      p.count = i + 1;
      Pong r;
      if (pong.fast_send(p, this, r))   // runs pong.on_ping now; the reply by value
      {
        d.final_count = r.count;
        ++d.rounds;
      }
    }
    starter.send(d, this);
  }
};
```

The design header declares the group and binds the references; `PingActor` reaches `PongActor` with a send through the group's own queue, and `SyncPing` reaches it with `fast_send`:

```cpp
using Grp = kfpga::Group<PingActor, PongActor, SyncPing>;      // one process

inline void wire()
{
  PingActor &ping = Grp::member<PingActor>();
  SyncPing &sync = Grp::member<SyncPing>();
  ping.pong = Grp::ref<PongActor>();                       // send, inside the group
  ping.starter = kfpga::ActorRef(0, kTestbench);           // port 0
  sync.starter = kfpga::ActorRef(0, kTestbench);
  Grp::bind(sync.pong);                                    // fast_send, inside the group
}
```

On the CPU `fast_send` operates between any two co-located actors and acquires the receiver's lock. On the card there is nothing to lock, and a call into another process would have to pass through that process's FIFOs and wait, and would therefore not be a call. A `fast_send` is consequently issued through a `GroupRef<T>`, which locates its target by type, and each actor declares the types to which it issues `fast_send`; each group verifies at build time that every declared target is one of its members, so that a `fast_send` to an actor in another process fails to compile. Between processes and across PCIe, actors communicate only by `send`, and a request and its reply are two messages.

The process is the only reader of its own queue and therefore cannot wait for space in it: a step that waited would prevent the step that drains the queue from executing. A send between members that finds the queue full, 64 envelopes by default, is therefore dropped. Every build counts such drops, and a software build halts at the first one with a diagnostic, so a design whose bursts overflow the queue is detected in testing, and the remedy is to size the queue for the largest burst between members. The burst has a static bound when the member-to-member sends of a group form no cycle: a step serves the group's own queue before its ports, so while the queue holds any message no new external message enters the group, and the queue contains only the cascade of member sends triggered by one external message; each handler sends at most four messages, so if the longest chain of member-to-member sends has length $d$ the cascade contains at most $\sum_{i=1}^{d} 4^i$ messages, and a queue of that depth cannot overflow. A group whose member sends form a cycle has no such bound and must be restructured or tested for its largest burst. In a synthesised design the drop counter is a register that adds no cycles to the step. A single-actor process has no own queue, because HLS rejects a stream that has no writer.

**Actors on raw streams.** Some actors consume bytes rather than messages: the first stages of a network receive path receive Ethernet frames as 8-byte words, and wrapping each word in a 64-byte envelope would increase the traffic eightfold. Such an actor provides an `on_step` method, which its process calls once per step with the raw stream; the method reads at most one word, updates the actor's state, and sends messages through its references as any actor does. The actor may also have ordinary handlers for control messages. The decoder of Section 3.9 is a raw-stream actor: it consumes words and emits one message per decoded entry.

**Pipelining of the process step.** Without the optimisations below, a step requires 33 to 64 cycles even for a handler that performs almost no work (`++pings; reply(r);`), and the synthesis report attributes none of this time to the handler (Table 3.3).

Table 3.3. Breakdown of the 33 cycles of an unoptimised step, from the synthesis report. From [@Maciejewski2026fpga, Table 3].

| Piece | Cycles | Cause |
|---|---|---|
| New envelope | 13 | zero-filling the 12-word payload became a loop, one word a cycle |
| `reply` | 21 | a second zero-fill in encoding, then a copy into the outbox, which HLS had placed in RAM |
| Flushing the outbox | 4 | four slots, checked one a cycle |

Six optimisations remove the overhead. An envelope is zero-initialised by an explicitly unrolled loop in an HLS-only constructor, which synthesises to constant wires; an uninitialised envelope is not an alternative, because its undefined values stall RTL co-simulation. The outbox is partitioned into registers, so that an envelope is written or read in one cycle. Every function on the message path, `send`, `reply`, encoding, the handler table and `fast_send`, is inlined, so that HLS generates a single circuit rather than a chain of sub-blocks executed in sequence. The round-robin read is fully unrolled. Each port is read at exactly one location in the code: the process tests which ports hold a message, selects one, and reads only that port, because reading one FIFO from two locations prevents II = 1. The task of each process is pipelined at II = 1, so that HLS starts a new step every cycle. Pipelining imposes one condition: a handler must not contain a long loop, because pipelining unrolls it. A group whose handler contains such a loop, in the examples one that issues up to 1,024 `fast_send` calls in one handler, is left unpipelined and incurs the corresponding cost (Section 3.8).

**Common message format for CPU and FPGA.** Every message in the card's FIFOs, across PCIe and through the CPU bridge is a 64-byte *envelope* occupying one cache line: a 12-byte header of message id, source actor id and destination actor id, a 48-byte payload, and a 4-byte sequence number used only across PCIe. A message type is declared once, in a header compiled into both the FPGA design and the CPU program, as a struct with a fixed message id and a list of fields, each an integer or enumeration of one to eight bytes; prices are transmitted in ticks and instruments as indices. On the CPU a template wraps the same struct into an ordinary Kaspar-HFT message, so that a CPU actor handles it with an ordinary handler. The message id is the only value on which both sides must agree as an integer, so these ids are assigned by hand, unlike the ids of the CPU framework's other messages, which are assigned automatically, and the repository's id audit checks them against every other hand-assigned id.

## 3.6 Communication between CPU and FPGA actors

A hybrid system is a single set of actors, some compiled for the CPU and some for the card. On the Alveo X3522PV the network ports are connected directly to the FPGA [@AlveoX3522], so the card can host the network side of a trading system, the Ethernet MACs, the MDP3 decoder and the actors that build the book, the iLink 3 session and an order manager; the host then exchanges only actor messages with the card, market data in, orders out, and acknowledgements and fills back, and the packets remain on the card.

**Moving data across PCIe.** All traffic between the card and the CPU consists of PCIe transactions, and for latency the relevant distinction is whether a transaction is a write or a read. A write is posted: the sender issues it on the link and proceeds. A read is non-posted and requires a round trip in which the reader issues a request and waits for the completion carrying the data, typically 0.5 to 1 µs, during which the reading core is stalled. PCIe also preserves the order of the writes of a single sender. The design follows from these two properties: each side writes into the other's memory and reads only its own. Three mechanisms move data. In memory-mapped I/O the card exposes register windows through its base address registers, which the CPU maps into its address space, and a store to one of those addresses becomes a PCIe write to the card; if the window is mapped write-combining the CPU gathers up to 64 bytes and normally emits them as a single transaction, so that a 64-byte message is one write, and a store fence after the write causes the CPU to emit it immediately. This is programmed I/O, in which the CPU itself moves the data, and for a small message it is the fastest path to the card. In direct memory access the card reads or writes host memory itself: to send to the CPU the card writes into a ring in host memory, a fixed array of slots used as a queue, which a CPU thread polls; in the other direction the CPU writes a descriptor into host memory and rings a doorbell, an MMIO write that tells the card where to look, and the card fetches the data with a read on its side, which suits large or batched transfers better than individual messages. In the third mechanism the card sends an MSI-X interrupt, the CPU takes it, and the driver wakes a sleeping thread, at a cost of several microseconds plus scheduler jitter; latency-sensitive receivers therefore poll. If the platform places DMA writes directly into the CPU cache, Intel's Data Direct I/O, the next read of the polling thread hits in the cache; if the write is directed to main memory it invalidates the cached line, and the first poll after it incurs a memory access of around 100 ns. Table 3.4 gives typical figures for PCIe systems, which depend on the platform and the PCIe generation; an interrupt and wake-up costs more than a round trip to the card, which is why the receiving side polls, and a synchronous round trip to the card costs the equivalent of thousands of CPU instructions, which is why a latency-sensitive loop remains on one side of the link.

Table 3.4. Typical costs of crossing PCIe on current platforms. From [@Maciejewski2026fpga, Table 4].

| Operation | Typical cost |
|---|---|
| first poll after a DMA write that went to DRAM | about 100 ns |
| PCIe read from the CPU, round trip | 0.5 to 1 µs |
| synchronous CPU to card to CPU round trip | 1 to 2 µs |
| interrupt and thread wake-up | several µs, plus jitter |

A device is normally owned by a kernel driver and accessed through system calls, each of which costs far more than a memory access. VFIO, the Linux framework for assigning a device to a user-space program, removes system calls from the data path: the card is bound to the `vfio-pci` driver, and the program establishes two mappings once, at start-up, the card's register windows into the program, so that a store through a pointer becomes a PCIe write to the card, and the program's ring memory to the card, so that the card's DMA engine can write into it. Thereafter sending is a store into the card's window and receiving is a load from the program's own memory, with no system call per message. The rings are placed in huge pages of 2 MB or 1 GB, so that a ring requires one address-translation entry rather than one per 4 KB page; the pages are pinned, because the card writes to fixed physical addresses; and the IOMMU, which translates the card's addresses into physical memory addresses, restricts the card to the memory registered with it. A thread that receives from the card spins on its ring, executing a pause instruction on each empty iteration, so that it observes each message as soon as it arrives.

**Links between CPU and FPGA actors.** The unit of hybrid wiring is the *link*, which joins one CPU actor to one port of one FPGA process and consists of two rings, one per direction, each with one writer and one reader and with slots of one 64-byte envelope. A link has a client, the side that holds a reference to the other and sends first, and a server, which responds with `reply`, and either side may be the client. Table 3.5 lists the links of the framework's CPU–FPGA example, in which the two FPGA actors of the card-only example play against CPU actors in both directions: `CpuPing` performs 1,000 round trips against `PongActor` on the card, and `CpuDriver` sends a start message to `PingActor` on the card, which then performs 1,000 round trips against `CpuPong` on the CPU and reports back to `CpuDriver`. `PingActor` and `PongActor` are compiled from the same source as in the card-only example; only the design header that connects their ports differs:

```cpp
using PingProc = kfpga::Process<PingActor>;
using PongProc = kfpga::Process<PongActor>;

inline void wire()
{
  PingActor &ping = PingProc::member<PingActor>();
  ping.starter = kfpga::ActorRef(0, kCpuDriver);   // port 0: link B, to the CPU
  ping.pong = kfpga::ActorRef(1, kCpuPong);        // port 1: link C, to the CPU
}
```

Table 3.5. The three links of the CPU–FPGA example. Each FPGA process sees a link as an ordinary port; each CPU actor sees it as an ordinary actor reference. From [@Maciejewski2026fpga, Table 5].

| Link | Client | Server | FPGA port |
|---|---|---|---|
| A | `CpuPing` (CPU) | `PongActor` (FPGA) | port 0 of Pong's process |
| B | `CpuDriver` (CPU) | `PingActor` (FPGA) | port 0 of Ping's process |
| C | `PingActor` (FPGA) | `CpuPong` (CPU) | port 1 of Ping's process |

The CPU actors are ordinary Kaspar-HFT actors. On the CPU a message is an instance of the class `kfpga::CpuMsg<P>`, built from the same struct, so that `cpu::Ping` is `kfpga::CpuMsg<pingpong::Ping>`. `CpuPing` plays against the FPGA `PongActor`, and `CpuPong` responds to the FPGA `PingActor`; both use the lane mailbox described below:

```cpp
class CpuPing : public actors::Actor
{
  actors::ActorRef pong_;   // the FPGA PongActor
  uint32_t rounds_;
  uint32_t replies_ = 0;

public:
  explicit CpuPing(uint32_t rounds) : rounds_(rounds)
  {
    set_mailbox(MailboxKind::FpgaLanes);
    MESSAGE_HANDLER(actors::msg::Start, on_start);
    MESSAGE_HANDLER(cpu::Pong, on_pong);
  }
  void set_pong(actors::ActorRef pong) { pong_ = pong; }

private:
  void on_start(const actors::msg::Start *) { pong_.send(new cpu::Ping(1), this); }
  void on_pong(const cpu::Pong *m)
  {
    if (++replies_ < rounds_)
      pong_.send(new cpu::Ping(replies_ + 1), this);
  }
};

class CpuPong : public actors::Actor
{
public:
  uint32_t pings = 0;
  CpuPong()
  {
    set_mailbox(MailboxKind::FpgaLanes);
    MESSAGE_HANDLER(cpu::Ping, on_ping);
  }

private:
  void on_ping(const cpu::Ping *m)
  {
    ++pings;
    reply(new cpu::Pong(m->count));   // back out through the window, on this thread
  }
};
```

The code of the CPU actors is that of any Kaspar-HFT actor: they send to an `ActorRef` and reply, and are unaware that their peer is on the card.

**Addressing actors across the link.** A CPU actor holds an ordinary actor reference to the FPGA actor. The reference designates a *stand-in*: a CPU object of the actor class that represents the FPGA actor on the CPU and never runs a thread of its own. The stand-in's `send` encodes the message into an envelope, stamps it with the source and destination actor ids of the link, and writes it into the link's outbound ring on the thread of the calling CPU actor. An FPGA actor holds an ordinary FPGA actor reference, a port number and the destination's actor id; the port is connected to the card's PCIe interface instead of another process's FIFO, and the actor id is that of the CPU actor, so that the FPGA actor's handler sends exactly as it would to a peer on the card. A message arriving on the CPU from the card is delivered with the stand-in as its sender, so the CPU actor's `reply` is directed to the stand-in and back out through the link; a message arriving on the card from the CPU enters on the link's port, so the FPGA actor's `reply` leaves on that port and returns across the bus. Neither side requires knowledge that its peer is remote.

**Message representation on CPU and FPGA.** A message type is declared once, as a struct with a hand-assigned id and a list of integer fields, in a header compiled into both programs. On the card it is used directly. On the CPU the template `CpuMsg<F>` makes it an ordinary Kaspar-HFT message with the same fields and the same id, so that a CPU actor registers a handler for it as for any other message and constructs instances with `new`. The two forms are related by a codec: a table, indexed by message id, that holds two functions for each message type that may cross the link, one encoding the fields of a CPU message into the payload of an envelope, the other decoding an envelope onto the stack of the receiving thread and invoking the target's handler on it. Each side of the system lists, once, the message types that cross its links, and a message without an entry is counted as an error and not delivered. No message is allocated on the receiving side: the decoded message resides on the stack for the duration of the handler, as a `fast_send` request does in the CPU framework.

**PCIe transport: windows and lanes.** Each ring of a link is placed so that its writer writes across the bus and its reader reads local memory, because a PCIe write is posted whereas a PCIe read requires a round trip. In the card-to-CPU direction the *lane* is a ring in host memory owned by the thread that handles its messages; the card writes each envelope into the next slot with a PCIe DMA write, and the thread monitors the sequence number of the next slot in its own cache, a change of that number indicating that the slot is complete. In the CPU-to-card direction the *window* is a ring in the card's memory, exposed through a PCIe base address register and mapped into the program, so that the CPU thread writes a slot with ordinary stores, on hardware one write-combined 64-byte burst followed by a fence, which reach the card as posted writes, and the card reads the window from its own memory. Each CPU actor that communicates with the card has its own window and its own lane, so that every ring has exactly one writer and requires no lock.

A slot is one 64-byte cache line holding one envelope, its 60 bytes of header and payload followed by its 32-bit sequence number, so that a message is one write toward the card and one cache line in the reverse direction. The writer copies the 60 bytes of header and payload and then stores the 4-byte sequence number with release ordering; the reader loads the sequence number with acquire ordering and consumes the slot once it observes the expected value. The 64-byte copy need not be atomic: only the aligned 4-byte sequence number is polled, and the writer guarantees that it is written last. On the card side this relies on PCIe delivering posted writes in order, which holds when relaxed ordering is disabled for the DMA engine's writes, and on the engine writing the sequence number after the remainder of the slot; the path contains no locks and no atomic read-modify-write operations. Against the software card both ends are C++ threads, and the release and acquire operations establish the order. The device is not a participant in the C++ memory model, so on a physical card the protocol relies on three further mechanisms that the DMA engine and the host driver must provide. Card to host: the DMA engine issues the writes of a slot's header and payload before the write of its sequence number, with relaxed ordering disabled, so that PCIe delivers these posted writes to the root complex in that order; DMA writes on the target platform are coherent with the CPU caches, landing in the last-level cache under DDIO or invalidating the cached copy otherwise, so that an acquire load of the sequence number that observes the new value is followed by loads that observe the payload. Host to card: the window is mapped write-combining, and write-combining stores are neither ordered with respect to one another nor guaranteed to leave the core as one transaction, so the writer issues a store fence between the header and payload and the sequence number, and a second fence after the sequence number to flush it; on the card, the reader observes the window in the order in which the writes arrive. The validation of these assumptions on the target platform is among the measurements the paper lists as outstanding (Section 3.13).

A writer must detect when a ring is full, which requires the reader's position. The reader publishes its position every quarter of the ring, or when it finds the ring empty; the writer keeps a copy and refreshes it only when the ring appears full, so that position updates cross the bus a few times per ring rather than once per message. A single DMA engine serves all links. Inbound, the window of each link is a separate address range, so the engine determines from the address at which an envelope was written the link, and hence the process port, to which it belongs; outbound, the envelope's destination actor id identifies the lane, and the engine writes the envelope there. In the HLS designs the engine is modelled by one stream in each direction and two small dataflow functions that distribute the inbound envelopes to the ports of the links and collect the outbound ones; on a card the DMA engine replaces them. The CPU side of the transport is tested against a software card.

**The end-to-end message path.** One round trip on link A, from `CpuPing` to `PongActor` and back, proceeds in five steps. `CpuPing`'s handler calls `send` on its reference to `PongActor` with a `Ping` created as any CPU message is; the call reaches the stand-in, which, on `CpuPing`'s thread, encodes the message into an envelope on the stack, frees the message, and writes the envelope into link A's window, one 64-byte write across the bus. On the card, the DMA side reads the envelope from link A's window and writes it into the FIFO of port 0 of `PongActor`'s process. `PongActor`'s process consumes it on its next step and runs `on_ping`; the handler's `reply` places a `Pong` in the outbox for port 0, and the process writes it to the outbound FIFO of port 0 in the same step. The DMA side writes the envelope into the lane of its destination, `CpuPing`, one DMA write into host memory with the sequence number last. `CpuPing`'s thread, polling its mailbox, observes the change of sequence number, decodes the `Pong` onto its stack, and runs `on_pong` with the stand-in as sender. No CPU thread other than that of `CpuPing` is involved, no read crosses the bus, and nothing is allocated on the receiving side; each direction costs one posted write across PCIe and one step of the card's process, and the reverse direction, link C, is identical with the roles exchanged.

**The lane mailbox without a routing thread.** A design that assigned the card to a single host thread, which polled every lane and forwarded each message to its recipient's mailbox, would add a hop. In the study of Chapter 2 the path that handed each datagram to a second thread through a mailbox had a socket-to-book median of about 7 µs against about 1 µs on one thread, and part of its tail was mailbox backlog; the runs also differed in load and configuration, so not all of the difference is attributable to the hop. The present design has no routing thread: every crossing is written by the thread that holds the message and read by the thread that will handle it. On the CPU side this required a new mailbox kind in the actor framework, `FpgaLanes`, the fifth alternative of the variant mailbox of Chapter 2. It consists of the framework's lock-free multi-producer queue, into which CPU actors push as before, and a list of lanes. The owning thread's loop checks each lane and then the CPU queue, taking one message from each per iteration, so that a CPU actor receives from CPU peers and from the card through one mailbox, in one loop, on one thread. The loop never sleeps: a thread can block on a condition variable, which CPU senders signal, or on an interrupt, which the card raises, but not on both, so it spins and checks both sources. Actors that receive from the card are placed in one group so that they share a single spinning thread. A lane belongs to the thread that polls the mailbox; a group member runs on the group's thread, so its lanes are moved to the group's mailbox, whether the actor joins the group before or after its lanes are added, which is what `Actor::add_lane` in `actors/cpp/Actor.cpp` does. An actor that is assigned a lane without a lane mailbox terminates the program with a diagnostic in every build, since otherwise no thread would read the card's messages.

**Receiver transparency across the link.** Chapter 2 defined receiver transparency as the property that a handler executes the same code independent of whether it was invoked synchronously or asynchronously, on which thread it runs, and whether its sender is blocked. Across the link the property extends to location. In the CPU–FPGA example `CpuPong` answers `PingActor` with the same handler it would use for a CPU peer, and `PingActor` plays against `CpuPong` with the same handler it uses against `PongActor` on the card. Moving an actor across the boundary changes the wiring, the design header, the link set-up, the receiving CPU actor's mailbox kind and the codec's list of messages, but neither the actor's handlers nor those of its peers. As on the CPU, this is a property of the interface and is not enforced by the language.

**Non-blocking communication across the link.** A CPU send to the card never waits for the card. If the window is full the envelope is held, in order, at the CPU end of the link, and the mailbox's polling loop forwards it as space becomes available. A blocking send would deadlock: the thread that writes into the window is also the thread that drains the lane, so a send blocked on a full window while the card's responses fill the lane would leave each side waiting on the other. A test sends from one handler far more messages than the link can hold to an FPGA actor that answers each, and passes only if every answer arrives. Sends to the card may originate on more than one thread, because a CPU actor's handlers can run on the thread of a caller's `fast_send` and its reference can be passed on; such sends are serialised at the CPU end of the link by a short spin lock, uncontended when a single thread sends, so that the window has one writer at a time, and a second test sends from several threads concurrently and checks that every envelope arrives intact, exactly once, and in the order of its sending thread. `fast_send` is not supported across the link. It would amount to a send followed by a blocking wait for the reply, a round trip across PCIe with the caller's thread stalled, which is the cost `fast_send` is designed to avoid. Across the link, as between processes on the card, a request and its reply are two messages: an order from a CPU strategy to the order manager on the card is a single store into the strategy's window, after which the strategy continues to handle other messages, and the acknowledgement is later written into the strategy's lane and handled when a subsequent poll finds it.

**Placement of the CPU–FPGA boundary.** Each crossing costs a posted write across the bus, several hundred nanoseconds from the card to host memory (Section 3.9), against a few cycles between processes on the card and tens of nanoseconds for a `fast_send` on the CPU. The boundary is therefore placed where traffic is lowest and where no actor waits for a reply. In the market-data handler of Section 3.9 it lies after `Filter` and `Batcher`: every byte of the feed is processed on the card, and only the events of the securities the strategy trades cross the bus, three per line; control traffic from the CPU to the card consists of a few messages at start-up. A boundary placed earlier, before the decoder, would carry the entire feed across the bus and leave the decode on the CPU; one placed later, after the books, would require the strategy to read the books across the bus. The cost model is that of Chapter 2 for the placement of actors on threads: a hop is cheap within a process and expensive across processes, so a pipeline is partitioned where little data crosses.

**Testing of hybrid systems.** The two halves of a hybrid design are tested separately, both from the same actor source. In software the CPU actors run on their own threads, as in production, against a software card that executes the FPGA processes, either stepped or with one thread each, with software rings as windows and lanes; this is the only configuration in which the CPU side reacts to the card, and it exercises the codec, the stand-in, the lane mailbox and the no-blocking rule. In Vitis HLS the card's half is synthesised and co-simulated against a testbench that stands in for the CPU actors envelope by envelope, through the single stream per direction that models the DMA engine. The CPU–FPGA example passes both tests; in RTL co-simulation, 2,001 envelopes in and 2,001 out take 2,008 cycles, one message per cycle in each direction simultaneously.

## 3.7 Verification from C++ models to RTL

A design consists of three files: a design header that declares the processes and their wiring and is shared by the software build and the HLS top level, so that the two cannot diverge; an HLS top level with one task per process and two streams per link; and a testbench. The design is verified at four levels. In plain C++ the framework compiles without HLS, with a software ring in place of each FIFO, and a software card runs the processes either stepped, deterministically, or on one thread each, against real CPU actors; this level verifies the logic of the actors and the CPU side of the link, and nothing about timing or resources. In C simulation the design is compiled as HLS compiles it and executed against the testbench. In synthesis the design is translated to RTL, and the report gives the latency and II of each process, the estimated clock and the resource usage. In RTL co-simulation the generated Verilog is simulated cycle by cycle with the same testbench, and its outputs are compared with those of C simulation.

Each rule of Table 3.6 concerns a class of design that passes C simulation and fails at a later level. Several concern the boundary of a free-running design: a design consisting only of tasks returns as soon as it starts, and polls its inputs with non-blocking reads that co-simulation cannot drive on a top-level port. The top levels therefore include a small *counted boundary*, plain dataflow functions that move a known number of envelopes between the top-level ports and the tasks, so that the top level returns when its work is complete; on a card the boundary is formed by the DMA engine and the MAC, and the counting functions are absent.

Table 3.6. Rules forced on the framework by synthesis and co-simulation. From [@Maciejewski2026fpga, Table 6].

| Symptom | Cause | Rule |
|---|---|---|
| synthesis: pointer to pointer not supported | a pointer stored in an object and followed later | no stored pointers |
| co-simulation: a flood of all-zero envelopes | a stream kept inside an actor object of a task; HLS builds no FIFO | every FIFO is declared at the top level and plugged in |
| synthesis: a stream with no producer | a one-actor process with a group queue nothing writes | an own queue only for two or more members |
| co-simulation hangs | non-blocking reads on a top-level port of a free-running design | actors poll only internal streams; the boundary uses blocking reads |
| co-simulation scrambles the order on a link | a top of tasks only returns at once | the counted boundary |
| co-simulation hangs after a speed-up | uninitialised envelopes are unknown (X) in RTL | every envelope starts at zero, by an unrolled loop |
| II = 2 on a process | one FIFO read from two places | read each port from exactly one place |
| synthesis does not finish | pipelining unrolled a 1,024-round handler loop | pipeline only processes whose handlers have no long loops |
| synthesis removes an actor's output | HLS treats the actor's object as constant | handlers run through the group's step |

The cause of the last row is not understood. Three actors were affected: HLS inferred that an actor's single object never changes, read every member as its initial value, and removed the actor's output together with all logic that depended on its state, reporting the problem at a location distant from its cause. Running the actor's handlers through the group's ordinary step resolved the problem in every case, and an actor that both reads and writes raw streams is held directly in its task. The paper has no explanation for this behaviour of HLS, nor for why an actor of the same kind, the decoder, was never affected.

## 3.8 Performance of the framework on the card

The examples in `actors/fpga` perform 1,000 round trips between two actors in three configurations: two processes on the card; three actors in one group; and the card's half of a CPU–FPGA exchange, with the testbench standing in for the CPU. They were synthesised for a Kintex UltraScale+ KU5P at 250 MHz, a device of the same generation as that of the target card and covered by AMD's free licence, and run in RTL co-simulation (Table 3.7). The CPU–FPGA example transfers one message per cycle in each direction simultaneously. The group example is left unpipelined because one of its handlers contains a loop, so that a send round trip through the group's own queue costs about 30 cycles, whereas a `fast_send` costs about 2 cycles per call. Synthesis estimated the clock at about 342 to 344 MHz for all three designs, each of which uses about 1% of the KU5P. These figures exclude PCIe: a round trip between a CPU actor and an FPGA actor is dominated by the bus, which costs several hundred nanoseconds in each direction (Section 3.9), and the framework's own cost on the card is a few cycles.

Table 3.7. The framework on the card: RTL co-simulation on the KU5P at 250 MHz, without and with the optimisations of Section 3.5. From [@Maciejewski2026fpga, Table 7].

| | Unoptimised | Pipelined |
|---|---|---|
| One step, the replying actor | 33 to 64 cycles | 1 cycle |
| One step, the initiating actor | 33 to 59 cycles | 2 cycles |
| Initiation interval | 33 or more cycles | 1 cycle |
| Actor-to-actor round trip on the card | 92 cycles, about 370 ns | 5 cycles, 20 ns |
| CPU–FPGA example: 2,001 envelopes in, 2,001 out | 56,996 cycles | 2,008 cycles |
| Group: 1,000 `send` and 1,000 `fast_send` round trips | 139,124 cycles | 32,033 cycles |
| Two-process example, size | 4,885 FF, 7,793 LUT | 1,785 FF, 1,462 LUT |

## 3.9 The CME MDP3 handler on the Alveo X3522PV

**The latency tail of the software handler.** CME publishes market data as UDP multicast packets in MDP3, encoded in Simple Binary Encoding [@FIXSBE; @CMEMDP3]. A packet carries a sequence number and one or more messages; a book-update message carries a repeating group of entries, one per changed price level, so that a transaction that changes many levels produces a long message. The matching engine's transactions arrive in self-exciting clusters, and during a burst the market-data publisher sends at most one packet per publisher period of about 7.5 µs and drains its backlog with more packets rather than larger ones, so that a burst reaches a receiver as a train of packets one period apart, most of them one message long (Chapter 10). A software handler, with or without kernel bypass, processes a packet only after the network interface has delivered it in full, and then decodes its messages sequentially; its processing time per packet therefore grows with the length of the packet, and during a burst each packet waits for the processing of its predecessors whenever that time exceeds the publisher period. The socket-to-book measurements of Chapter 2 show the consequence: on a single thread, book-update medians of 0.8 to 1.1 µs, but 99.9th percentiles of 8.8 to 69.3 µs for book updates and up to 124 µs for trades, a tail that Chapter 10 attributes to queueing on the clustered arrival of transactions. On a card whose network port is connected to the FPGA the packet is instead decoded as it arrives. If every stage takes one step per clock and keeps up with the line rate, then by the time a packet's last byte arrives every preceding entry has been decoded, and only a fixed number of clocks of work remains, independent of the length of the packet; the card's work per packet after its last byte, about 100 ns by the estimate below, is far below the publisher period, so the card does not queue on packet arrivals during a burst.

**Partitioning between card and CPU.** The target is an AMD Alveo X3522PV, a network card whose 10/25 GbE ports are connected to an XCUX35 FPGA [@AlveoX3522]. The card performs all work that grows with the packet: processing of the Ethernet, IP and UDP headers, SBE decoding, discarding of the instruments the strategy does not trade, and packing of the remainder into 64-byte lines; it also performs the multicast subscription itself. The CPU builds the order books from the lines and runs the strategy. The card maintains no book: one book per instrument implies many books, and the strategy, which runs on the CPU, would read them across PCIe in any case; a book on the card becomes worthwhile only once the trading decision is also made on the card. Every stage, on the card and on the CPU, is an actor (Table 3.8), and each actor on the card is a separate process that takes one step per clock. The source is `mdp3_fpga/` in the repository, and `mdp3_fpga/DESIGN.md` documents each actor; the top-level FIFOs between decoder and filter and between filter and batcher are 64 envelopes deep.

Table 3.8. The actors of the handler. From [@Maciejewski2026fpga, Table 8].

| Actor | Where | Input | Output |
|---|---|---|---|
| `FeedRx` | card | Ethernet frames, 64-bit words | the UDP payloads of one group and port, realigned to word boundaries |
| `Igmp` | card | the host's join and leave; the switch's queries, from `FeedRx` | IGMPv2 reports and leaves to the MAC; the group to `FeedRx` |
| `SbeDecoder` | card | payload words | one message per wanted entry; an end-of-packet with the sequence number |
| `Filter` | card | decoded messages; the security table, from the host | 16-byte packed events of wanted securities |
| `Batcher` | card | packed events | 64-byte lines of three events; one End line per packet |
| `FpgaFeed` | CPU | lines, from the lane | the books, to the strategy |

**The actors of the handler.** `FeedRx` receives frames from the MAC as 64-bit words. All headers of a frame lie within its first six words, so when the sixth word arrives `FeedRx` checks every required field, IPv4, UDP, and the configured group and port, in a single clock, using comparators wired to fixed positions. It strips the 42 bytes of Ethernet, IP and UDP header, 46 with a VLAN tag, and realigns the payload, which begins 2 bytes into a word, by concatenating the tail of each input word with the head of the next, sustaining one word in and one word out per clock at a cost of one word of delay. The UDP length determines the end of the payload, so that Ethernet padding never reaches the decoder. The group and port are not known at build time; `Igmp` supplies them in a message when the host joins. On its main path `FeedRx` emits only raw words and no messages, and it runs on the raw-stream step. `Igmp` joins the multicast group: a switch forwards a multicast group only to ports that have requested it with an IGMP membership report, and on a conventional network interface the kernel sends that report, whereas here the port belongs to the FPGA, so an actor on the card sends it. At the host's request `Igmp` sends `FeedRx` the group to accept and sends a 60-byte IGMPv2 report [@Fenner1997], repeated once; it answers the switch's periodic queries, which `FeedRx` forwards to it, and sends a leave message when the host leaves the group. It writes its frames to the MAC without blocking, so that `FeedRx` is never stalled by it.

`SbeDecoder` consumes payload words and stores nothing beyond a two-word window and a 32-byte register. From the window it extracts 8 bytes starting at any byte offset, so that a message or field that straddles two words costs no throughput. It never processes a message as a whole: every clock it consumes the next 8 bytes, or fewer at the end of a part, and a state machine determines their meaning from three counters loaded from the wire, bytes remaining in the message, entries remaining in the group, and bytes remaining in the entry. Length is counted rather than processed. When the 32 bytes of an entry are in the register, decoders generated from CME's XML template by `mdp3_fpga/gen_decoder.py` read its fields at fixed offsets, and the entry is sent to `Filter` as a message. Book updates, trades, security status and channel resets are decoded; every other template, and the order-level group of book updates, is skipped by its size counter at 8 bytes per clock. The decision of how many bytes a step consumes determines where the next step reads and constitutes the critical path of the design; it is derived from the state and from flags precomputed into registers rather than from comparisons within the step. A 32-byte entry occupies the decoder for 4 clocks, 16 ns at 250 MHz, whereas the same 32 bytes take 25.6 ns to arrive at 10 Gb/s, so that regardless of the number of entries in a group each is decoded before the next has arrived.

`Filter` retains the securities the strategy trades. The host loads a table of up to 64 security ids at start-up, one message per entry, each acknowledged; the security id of an entry is compared with all 64 table entries in parallel, in one clock, irrespective of table occupancy. `Filter` discards implied entries, which constitute most of the traffic on some channels, and every security outside the table, and packs each remaining entry into a 16-byte event in which the security's position in the table replaces its 4-byte id, so that the host indexes its array of books directly. Security status, channel resets and every end-of-packet message are always passed through. `Batcher` packs three events into each 64-byte line and sends a line as soon as its third event arrives, while the rest of the packet is still on the wire. At the end of each packet it sends an End line carrying the sequence number and the 0 to 2 remaining events; every packet produces exactly one End line, so that the host observes every sequence number and can detect a gap even in a packet that contains no events for it. No step waits for a timer or for the next packet, and each step performs one send, so `Batcher` runs at II = 1. `FpgaFeed` is an ordinary Kaspar-HFT actor with a lane mailbox, `mdp3_fpga/host/fpga_feed.hpp`. At start-up it loads `Filter`'s table and requests `Igmp` to join, and reports ready once every table entry and the join have been acknowledged. It applies each full line to its books as soon as the line arrives, while the remainder of its packet is still arriving, so that at most two events remain when the packet's End line arrives. It checks the sequence number, sets a gap flag that remains set if a packet was missed, and passes the books to the strategy. Because full lines are applied before the sequence number of their packet is known, a late duplicate packet would already have modified the books, and `FpgaFeed` sets the gap flag in that case as well. The handler reads a single feed and does not recover lost packets.

**Results.** The decoder was validated against the C++ codec used by the software handler over one full session of CME channel 344, Treasury futures, feed A: both produced the same 331,183,779 decoded records, with no differences. RTL co-simulation of the four receive actors on the card's device, over 2,000 consecutive packets of the session, produced output identical to that of the C++ model. The design including `Igmp` is synthesised, placed and routed, and its tests pass in C++ and C simulation. The same actor code compiles as plain C++, with the step of each process called once per simulated clock, and all 30,044,560 packets of the session were run through this model at 10 GbE line rate, with six securities in the table: the interval from a packet's last byte entering `FeedRx` to its End line leaving `Batcher` had a mean of 5.2 clocks and a maximum of 8, and the maximum held for the longest packets as for the shortest (Table 3.9). The model executes the step of each actor in turn within one clock and therefore has no pipeline latency. In the synthesised hardware each process is pipelined: the synthesis report gives depths of 1, 3, 6 and 2 clocks for `FeedRx`, `SbeDecoder`, `Filter` and `Batcher`, and each FIFO between them adds about one more, so that the card's work after a packet's last byte is about 25 clocks, some 100 ns at 250 MHz. That figure is an estimate from the synthesis report and not a measurement. The model does establish the property relevant to the tail: the work after the last byte does not grow with the packet.

Table 3.9. One session of channel 344 through the card, with six securities in the table, from the clock-by-clock C++ model. From [@Maciejewski2026fpga, Table 9].

| Quantity | Value |
|---|---|
| Packets | 30,044,560 |
| Events sent to the CPU | 26,375,349 |
| Lines sent to the CPU | 30,612,938 |
| of which End lines | 30,044,560 |
| of which full lines | 568,378 |
| Packets with 10 or more wanted events | 3,906 |
| Packets with 20 or more wanted events | 18 |
| Most events in one packet | 37 |
| Last byte in to End line out, model | mean 5.2, max 8 clocks |

Synthesised for the card's device, an XCUX35 at speed grade −3, every process achieved II = 1. After place and route the five actors met the 250 MHz target with a critical path of 3.47 ns, corresponding to about 288 MHz (Table 3.10); the four receive actors alone, before `Igmp` was added, routed at 3.32 ns.

Table 3.10. The handler on the XCUX35 after place and route: five actors and the co-simulation boundary. From [@Maciejewski2026fpga, Table 10].

| Resource | Used | Available | Share |
|---|---|---|---|
| Lookup tables | 6,024 | 1,029,600 | 0.6% |
| Flip-flops | 14,361 | 2,059,200 | 0.7% |
| Block RAMs | 23 | 4,224 | 0.5% |
| UltraRAM, DSP slices | 0 | 352, 1,320 | 0% |

**The latency model of the market-data path.** Five quantities are distinguished. The pipeline latency of a stage is the number of cycles from an input to the corresponding output, and its initiation interval the number of cycles between successive inputs; the reception time $T_{\mathrm{wire}}(L) = 8L/R$ of a packet of $L$ bytes on a link of rate $R$ is the time from its first to its last byte on the wire; the *residual latency* $T_{\mathrm{res}}$ is the time from the last byte to the last output of the card; and the delivery latency $T_{\mathrm{PCIe}}$ is the time for that output to reach host memory. For a packet whose events the CPU applies in time $T_{\mathrm{apply}}$, the time from its first byte on the wire to the last book update is

$$T^{\mathrm{card}}_{\mathrm{book}}(L) = T_{\mathrm{wire}}(L) + T_{\mathrm{res}} + T_{\mathrm{PCIe}} + T_{\mathrm{apply}}.$$

`FeedRx` accepts 8 bytes per cycle, so at II = 1 and 250 MHz each stage sustains 16 Gb/s, above the 10 Gb/s line rate; every stage therefore keeps pace with reception, each byte is processed a bounded number of cycles after it arrives, and $T_{\mathrm{res}}$ does not depend on $L$, the clock-by-clock model bounding it by 8 clocks and the synthesised pipeline depths giving an estimate of about 25 clocks. A software handler begins once the whole packet is in memory, so

$$T^{\mathrm{sw}}_{\mathrm{book}}(L) = T_{\mathrm{wire}}(L) + T_{\mathrm{rx}} + S(L) + W,$$

where $T_{\mathrm{rx}}$ is the delivery of the packet to the process, $S(L)$ the decoding service time, which grows with the contents of the packet, and $W$ the time spent waiting for earlier packets. During a burst packets arrive one publisher period $P \approx 7.5$ µs apart, and $W$ remains zero only while $S(L) \le P$; the card's per-packet work after the last byte is far below $P$.

**The latency budget.** The latency remaining after a packet's last byte is the same for every packet: the card's work, the transfer of the End line across PCIe, and the application of at most two events on the CPU. Table 3.11 follows the longest packet of the session, whose 37 events derive from about 1,250 bytes on the wire. The PCIe figure is derived from a vendor figure: Orthogone quotes a minimum round trip of 644 ns for its low-latency PCIe DMA controller on this card, with a 32-byte payload over PCIe Gen4 x8 to a Xeon Gold 5315Y host [@Orthogone2023]; the path considered here crosses the bus once, the card posting a write into host memory and the CPU finding it there, so roughly half of the round trip is taken and treated as an estimate. The CPU figure, about 17 ns per event, was measured on the development host, a 2014 Xeon E5-2630L v3 at 1.8 GHz; applying all 37 events at the end of the packet instead of line by line took about 640 ns at the median on the same host. In total the strategy has the updated book less than half a microsecond after the packet's last byte reaches `FeedRx`, independent of the length of the packet. The transceiver, the MAC and the clock-domain crossing add a fixed delay before that point, which is not included.

Table 3.11. The longest packet of the session, end to end. Only the first row grows with the packet. From [@Maciejewski2026fpga, Table 11].

| Step | Time | Source |
|---|---|---|
| Arriving on the 10 GbE wire | about 1.0 µs | line rate |
| The card, after the last byte | about 100 ns | estimate, synthesis |
| PCIe, card to host memory | about 300 to 400 ns | estimate |
| The CPU, after the End line: the last event | about 17 ns | measured |

**Scope of the results.** The correctness and session figures were obtained from the C++ model and from RTL co-simulation and not from the card. The 100 ns figure is an estimate from pipeline depths, and the PCIe figure is an estimate derived from a vendor's round-trip figure. The path on the card also comprises the Ethernet MAC, configured from AMD's 10G/25G Ethernet Subsystem [@AMDPG210], with an asynchronous FIFO from its 156.25 MHz clock to the 250 MHz clock of the actors; the propagation of the MAC's frame check result, which is known only at the end of a frame, to the End line, so that the host treats a corrupted frame as a gap; and the PCIe DMA engine with its windows and lanes. The handler reads one channel and one feed, maintains market-by-price books only, and does not recover lost packets. The comparison with the software handler uses different starting points: the software figures begin at the socket read, and those of the card at the wire.

## 3.10 Proposed design: iLink 3 order entry on the card

The design covers the other protocol endpoint of the trading system and exercises the framework on a problem of a different structure, a stateful, bidirectional session in which every order originates on the CPU. In the software system an order leaves the strategy as a message to `SOM`, the order manager in `frame_kaspr/include/frame/som/act/SOM.hpp`, through which every order from every strategy passes. `SOM` assigns the order its id, applies the risk checks, position and order-size limits per instrument, and maintains the working orders, the fills and the positions. In simulation and paper trading it fills orders against the reconstructed order book itself; in live trading it forwards each order to the order-entry session for its venue, in this case through an arbiter to the iLink handler. The handler maintains the iLink 3 session, Negotiate, Establish, keepalives, sequence numbers and the order identifiers, and encodes each order in SBE according to CME's iLink schema [@CMEiLink3]: a new order is a 144-byte `NewOrderSingle514`, a cancel a 108-byte `OrderCancelRequest516`. It frames the message and writes it to a TCP socket accelerated by Onload; a receiver thread reads the socket, decodes the execution reports, and converts them into the acknowledgement, fill and reject messages that `SOM` receives.

The partitioning follows that of the MDP3 handler: the card performs the work that is per message and proportional to its size in bytes, and the CPU retains the state and all decisions. `ILinkOrders`, an actor on the card, has handlers for a place message and a cancel message; each fills in the session's constant fields and writes the SBE message, the encoders being generated from CME's iLink schema as the MDP3 decoder is generated from the market-data schema, and in the other direction it decodes execution reports into acknowledgement, fill and reject messages to the CPU and forwards every other message to the CPU as bytes. `TcpSession`, an actor on the card, owns the TCP connection to CME through a TCP engine, including TCP's own retransmissions, maintains one in-order outbound stream, and notifies the CPU when the connection opens or drops. `FpgaILinkHandler`, an actor on the CPU, replaces the iLink handler: it receives the same messages from `SOM` and the arbiter and sends the same acknowledgements, fills and rejects, it maintains the same session, sequence numbers, order identifiers, order maps and audit, and it communicates with the card over a link instead of a socket. The card never originates an order; every order is a message from the CPU carrying the price, quantity, security and side, together with the identifiers the CPU assigned to it. Every message of the session carries a sequence number, and because every order originates on the CPU, `FpgaILinkHandler` maintains the counters and writes the numbers into the place and cancel messages, keepalives using the same counter; orders and session messages follow the same in-order path to the card, so that they reach TCP in sequence-number order, and no state is shared between the two sides, while replies carry CME's sequence number to the CPU so that the gap check there is unchanged. `SOM` cannot distinguish between the two iLink handlers, since both accept and produce the same messages, and the software handler is retained for operation without a card: this is receiver transparency at the scale of a complete subsystem, in which replacing the protocol endpoint of the order path with actors on a card changes the wiring but not `SOM`, the arbiter or the strategy.

TCP is not implemented as actors in this design. It is provided by an existing engine, which `TcpSession` wraps as `FeedRx` and `Igmp` interface to the Ethernet MAC: a block of third-party hardware with streaming interfaces, owned by one actor and reachable by the rest of the design only through that actor's messages. Two engines are candidates. The open-source `fpga-network-stack`, derived from the 10 Gb/s TCP/IP stack of Sidler et al. written in HLS [@Sidler2015; @FpgaNetworkStack], compiled unmodified with Vitis 2026.1 for the card's device, 64-bit data path and 16 sessions, and all 66 of its pipelines achieved II = 1 at an estimated 221 MHz, a result from C synthesis only, without simulation or place and route. A commercial engine for Alveo cards, Missing Link Electronics' NPAP, is quoted at about 30,000 LUTs with two TCP engines, about 3% of the XCUX35 [@MLENPAP]. No latency figure is available for either engine in the paper, and latency will determine the choice. The plan has six phases, the first four of which require no card: measure the current order path, from the decision to the return of `send()`; select the TCP engine on the basis of measured latency; implement `ILinkOrders` and require its output to be byte-identical to that of the software encoder for orders, and its acknowledgements and fills to be identical to those of the software decoder for recorded reports; wrap the TCP engine as `TcpSession` and run it against a CPU peer in simulation; run `FpgaILinkHandler` over a link against a simulated gateway through login, order, acknowledgement, fill and keepalive; and on the card, CME's test environment and its order-entry certification. Two questions the paper leaves open: how `FpgaILinkHandler` should respond to a dropped connection, which the software handler does not track; and how much the order path gains at all, given that an order still crosses PCIe once, from the CPU to the card.

## 3.11 Proposed design: the full hybrid trading system

The design combines the market-data handler of Section 3.9 with the order entry of Section 3.10. In the software system the entire trading path runs on the CPU, from the socket reader and decoder through the books, the strategy and the risk checks of `SOM` to the iLink handler. In the hybrid system both protocol endpoints move to the card, and all components between them remain on the CPU (Table 3.12). The card performs the work that is proportional to bytes on the wire and requires no decision; the CPU retains state, decisions and risk. The principle places the boundary where little data crosses: the selected events, three per 64-byte line, from the card; one message per order to the card; and one message per acknowledgement or fill from it. Both halves fit on the card's device with margin: the MDP3 handler uses 0.6% of its LUTs, and the commercial TCP engine is quoted at about 3%.

Table 3.12. Where each part of the trading path runs in the hybrid system, and why. From [@Maciejewski2026fpga, Table 12].

| Part | Where | Why |
|---|---|---|
| Ethernet, IP, UDP; multicast join | card | per byte; the port belongs to the FPGA |
| SBE decode, filter, packing | card | per byte, and the source of the software tail |
| Books | CPU | one per security, and read by the strategy, which is on the CPU |
| Strategy | CPU | the decision; the actors are those of the software system |
| Risk checks (`SOM`) | CPU | every order passes them; unchanged |
| iLink session, sequence numbers, order state, audit | CPU | state, and every decision to send; no state shared with the card |
| SBE encode of orders, decode of reports | card | per message, proportional to its bytes |
| TCP | card | a third-party engine, owned by an actor |

`FpgaFeed` and `FpgaILinkHandler` receive from the card and therefore have lane mailboxes. Placed in one group with the strategy and `SOM`, they put the path from book update to order on a single thread through `fast_send` calls, with one mailbox loop polling both sets of lanes; the single-thread placement had the lower latency in the study of Chapter 2. From a packet on the wire to an order on the wire, the packet is decoded on the card, its last line crosses PCIe, `FpgaFeed` applies the remaining events, the strategy, `SOM` and `FpgaILinkHandler` run on the CPU, the order crosses PCIe, and `ILinkOrders` encodes it for the TCP engine. The market-data half has the estimates of Section 3.9; a tick-to-trade figure requires the order half on hardware. After the last byte of the incoming packet, no step on the path grows with the length of that packet, no step reads across the bus, no thread hands a message to another, and the path crosses PCIe once in each direction; these two crossings are the largest fixed costs other than the CPU's own work. Removing them requires moving the decision itself onto the card, with a book and a signal on the FPGA, which raises the question of how risk checks are enforced on a path that no longer passes through the CPU. Because the card's actors and the software components they replace exchange the same messages, the hybrid system is a deployment of Kaspar-HFT rather than a separate system: the same strategy and `SOM` run in backtest from recorded packets with simulated order entry, in production on the CPU alone, and in production with `FpgaFeed` and `FpgaILinkHandler` in place of the software handlers, so that the production/simulation duality of Chapter 2 is preserved and a strategy is developed and tested without a card.

## 3.12 Correspondence between software and hardware actors

Chapter 2 established that a group sharing one queue is simultaneously a real-time engine and a deterministic simulator. The FPGA framework has an analogous property one level lower. The same actor source is compiled twice: by HLS into a circuit, and by a standard C++ compiler into a model in which the step of each process is called once per simulated clock. The model is deterministic, simulates a full trading session in minutes rather than the days that RTL simulation would require, and executes exactly the handlers that the circuit will run. The results of Section 3.9 were obtained in this way, and RTL co-simulation then confirmed on a portion of the session that the circuit computes the same results. Unlike the CPU duality this one has a limitation: the model has neither pipeline latency nor timing, so it establishes behaviour and bounds in clocks rather than nanoseconds, and it cannot detect constructs that HLS will reject or synthesise incorrectly (Table 3.6). Both are left to synthesis and co-simulation, which is why every design is verified at all four levels of Section 3.7.

## 3.13 Limitations

A design may contain one actor of each type; a handler may send at most four messages; message payloads are limited to 48 bytes of integers; `fast_send` is not available between processes or across PCIe; queues are sized at build time; and a group's own queue drops messages when full instead of stalling. Together these make the card's runtime a statically configured implementation of the actor model: the interface seen by an actor's author is that of the CPU framework, and the execution semantics are specialised to fixed connectivity and capacities. Each restriction is a consequence of fixed hardware and is checked, at least in software builds, rather than tolerated silently.

The paper reports the framework, the PCIe transport on the CPU side, and the market-data handler through C++ models, C simulation, synthesis, RTL co-simulation, and place and route, and lists the measurements that remain: the PCIe transport latency on the card, CPU-to-FPGA and FPGA-to-CPU one way and the round trip, for single messages, sustained traffic and several lanes, as median, 99th and 99.9th percentiles and maximum; the card's work after the last byte of a packet measured in RTL co-simulation over a full session, replacing the estimate, with its distribution as a function of packet length; wire-to-book latency on hardware, decomposed into packet reception, residual work on the card, PCIe delivery and book application on the CPU, with a comparison against the software handler from the same reference point on the wire; a baseline of the software order path, then order entry on the card and the tick-to-trade latency of the full system on hardware; and, on the target platform, the validation of the ordering assumptions of the sequence-number protocol and a stress test of it under sustained traffic. For the framework it lists several actors of one type in a design, pipelined groups whose handlers loop, a static bound per design on the occupancy of every group queue, and the delivery of the overflow counter to the CPU; for the application, market-by-order data through the card, more channels, A/B feed arbitration, the recovery of lost packets, and the trigger on the card with a book on the card, together with a mechanism for enforcing risk limits on a path that does not pass through the CPU. Appendix C records which of the components of this chapter the repository contains.

## 3.14 Results

1. On the FPGA a process is a free-running HLS task that accepts one message per clock, a send is one write into a single-writer single-reader FIFO, the actors of a group share one process with `fast_send` as an inline call confined to the group by a build-time check, and the pointers of the CPU framework are replaced by port numbers, a four-entry outbox and one object per actor type, all fixed when the design is built.
2. Six optimisations reduce the step from 33 to 64 cycles to 1 cycle and bring the initiation interval to 1; an actor-to-actor round trip on the card takes 5 cycles, 20 ns at 250 MHz, in RTL co-simulation on a KU5P, against 92 cycles unoptimised.
3. Across PCIe, CPU and FPGA actors exchange 64-byte envelopes through a link of two rings, a window on the card written by the CPU and a lane in host memory written by the card, in which each side only writes across the bus and only reads its own memory, the reader consuming a slot when its sequence number, written last, appears; the receiving CPU thread's `FpgaLanes` mailbox polls the lanes directly, no routing thread exists, no read crosses the bus, a send to the card never blocks, and `fast_send` is not offered across the link.
4. Neither side's handlers depend on where their peers run: the same `PingActor` and `PongActor` source runs as two processes, as one group, and against CPU actors, with only the design header changed; 2,001 envelopes in and 2,001 out take 2,008 cycles in co-simulation.
5. The MDP3 handler is five actors on the card, `FeedRx`, `Igmp`, `SbeDecoder`, `Filter` and `Batcher`, and one on the CPU, `FpgaFeed`. Its decoder agrees with CME's codec on 331,183,779 records of a session of channel 344; over all 30,044,560 packets of the session in the clock-by-clock model, the work after a packet's last byte had a mean of 5.2 clocks and a maximum of 8, independent of packet length; synthesis depths give an estimate of about 25 clocks, some 100 ns.
6. On the XCUX35, every process achieves II = 1, the five actors meet 250 MHz with a critical path of 3.47 ns after place and route, and the design uses 0.6% of the lookup tables, 0.7% of the flip-flops and 0.5% of the block RAMs.
7. After a packet's last byte the remaining latency is the same for every packet: about 100 ns on the card, about 300 to 400 ns across PCIe, and about 17 ns per remaining event on the CPU, less than half a microsecond in total; the first two figures are estimates and the third a measurement.
8. The partitioning rule, the card performs the work proportional to bytes on the wire and the CPU retains state, decisions and risk, places iLink 3 order entry with the encoding and TCP on the card and the session, sequence numbers and risk on the CPU, and yields a hybrid system in which the same strategy and `SOM` run in backtest, on the CPU alone, and with the card.

<!-- ledger to be written before review. Figures: the paper's Figures 1-13 (system, ring, IOMMU, link rings, windows and lanes, slot layout, routing-thread alternative, FpgaLanes, order and ack, handler, decoder states, schedule, hybrid system) to be redrawn in the arch figure style; none drawn yet. Appendix C rows from this chapter: the Ethernet MAC with its clock-domain crossing, the PCIe DMA engine with windows and lanes on hardware, RTL co-simulation including Igmp, the iLink 3 order entry on the card and the full hybrid system are designs or plans in the paper and not in the repository at book-1.0 (paper §15); BookBank in mdp3_fpga is a design that does not synthesise (DESIGN.md). -->
