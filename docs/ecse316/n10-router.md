# N10. The network layer: data plane and router architecture

*Lecture 10 (L10), Network layer: data plane, pp. 1–29*

The network layer carries a segment from the sending host to the receiving host, and every router on the way takes part. This page looks inside one router: how it splits work between the data plane and the control plane, how an input port picks the output with a longest-prefix-match lookup, how the switching fabric moves packets, where queues build up, and how the output port decides what to drop and what to send next. IP itself, its datagram format and its addresses, is [N11](n11-ip.md).

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/n10-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/n10-concepts.html" title="N10 concept map" loading="lazy"></iframe>

## Forwarding, routing and the two planes

The network layer runs in **every host and router**, unlike the transport layer (L10 p.2):

- the **sender** encapsulates segments into datagrams and passes them to the link layer;
- the **receiver** delivers the segments to the transport layer;
- a **router** examines the header fields of every IP datagram passing through it, and moves each datagram from an input port to an output port along the end-to-end path.

The two key functions (L10 p.3), first met in [N1](n01-internet-overview.md#the-network-core-forwarding-and-routing):

- **forwarding:** move a packet from a router's input link to the right output link. In the trip analogy, getting through one interchange.
- **routing:** determine the route packets take from source to destination, using **routing algorithms**. In the analogy, planning the whole trip.

They map onto two planes (L10 p.4):

| | Data plane | Control plane |
|---|---|---|
| Scope | **local**, per router | **network-wide** logic |
| Decides | how a datagram arriving on an input port is forwarded to an output port | how a datagram is routed among routers along the end-to-end path |
| Works from | values in the arriving packet's header | routing algorithms |
| Time scale (L10 p.7) | nanoseconds, in hardware | milliseconds, in software |

There are two ways to build the control plane (L10 pp.4–6):

- **Per-router control plane** (traditional): a routing-algorithm component runs in each and every router, and these components talk to each other to compute each router's forwarding table (L10 p.5).
- **Software-defined networking (SDN):** a **remote controller**, running on servers, computes the forwarding tables and installs them in the routers. Each router keeps only a small control agent (CA) that talks to the controller (L10 p.6).

Either way, the data plane is the same: look up the header, follow the table.

## Inside a router

![Router architecture: N input ports, each with line termination, link-layer receive and lookup with queueing, feed a switching fabric that delivers to N output ports, each with queueing, link-layer send and line termination; a routing processor above a dashed line forms the control plane and installs forwarding tables in the input ports](img/n10-router.svg)
*Generic router architecture, redrawn after L10 pp.7–8 and 23. The routing processor (control plane) fills the forwarding tables; everything below the dashed line is the data plane.*

A router has four parts (L10 p.7): **input ports**, a high-speed **switching fabric**, **output ports**, and a **routing processor** that runs the routing and management control plane.

### Input ports

Each input port does three jobs in sequence (L10 p.8):

```mermaid
flowchart LR
    A["line termination<br/>physical: receive bits"] --> B["link layer receive<br/>e.g. Ethernet"]
    B --> C["lookup and forwarding<br/>match plus action"]
    C --> D[("input queue")]
    D --> F["switch fabric"]
```

*Input-port pipeline, after L10 p.8. The lookup happens in the input port itself, so switching is decentralised.*

- **Decentralised switching:** the port uses header field values to look up the output port in a **forwarding table held in the input port's memory**. The slides call this "match plus action": match the header against a table entry, then do the entry's action, here "send to output $k$" (L10 p.8).
- **Goal:** finish the input-port processing at **line speed**, as fast as bits arrive.
- **Input port queueing** happens if datagrams arrive faster than the forwarding rate into the switch fabric.

Two kinds of forwarding (L10 p.9):

- **destination-based forwarding:** forward based **only on the destination IP address**. This is the traditional kind and the rest of this page uses it.
- **generalised forwarding:** forward based on **any set of header field values**.

## Destination-based forwarding and longest prefix match

A forwarding table could list ranges of destination addresses, one range per output link (L10 p.10). That is fine if the ranges divide up nicely, but the slide's table shows the problem: one small range carved out of the middle of a larger range has to go to a different link, so the big range has to be split around it.

The fix is to store **prefixes** and apply one rule (L10 p.11):

> **Longest prefix match:** when looking for the forwarding table entry for a destination address, use the **longest** address prefix that matches the destination address.

A prefix matches if the destination's leading bits equal the prefix bits; the `*` bits match anything. Here is a forwarding table with four prefixes plus a default, all in 151.64.0.0 (first two bytes `10010111 01000000`):

| Entry | Destination address range | Prefix | Link interface |
|---|---|---|---|
| a | `10010111 01000000 001***** ********` | 151.64.32.0/19 | 0 |
| b | `10010111 01000000 00101*** ********` | 151.64.40.0/21 | 1 |
| c | `10010111 01000000 00101000 ********` | 151.64.40.0/24 | 2 |
| d | `10010111 01000000 0011**** ********` | 151.64.48.0/20 | 3 |
| — | otherwise | | 4 |

*A forwarding table in the style of L10 p.11, with new prefixes. The /x after each prefix is the number of fixed bits ([CIDR notation](n11-ip.md#cidr-addresses-and-blocks)).*

Entries b, c and d all sit inside entry a, so many addresses match more than one row; the longest match decides. The slide's two examples (L10 pp.12–14) have one address that matches a single row and one that matches two, where the longer prefix wins.

**Example 1.** A router has the forwarding table above. Which link interface does it use for datagrams addressed to each of these?

(a) 151.64.36.200 (b) 151.64.43.9 (c) 151.64.40.77 (d) 151.64.50.1 (e) 151.64.64.1

??? success "Solution"
    Write the third byte in binary and compare it with each prefix; the first two bytes match every entry.

    | Destination | Third byte | Matching entries (prefix length) | Longest | Interface |
    |---|---|---|---|---|
    | (a) 151.64.36.200 | 36 = `00100100` | a (19) | a | **0** |
    | (b) 151.64.43.9 | 43 = `00101011` | a (19), b (21) | b | **1** |
    | (c) 151.64.40.77 | 40 = `00101000` | a (19), b (21), c (24) | c | **2** |
    | (d) 151.64.50.1 | 50 = `00110010` | a (19), d (20) | d | **3** |
    | (e) 151.64.64.1 | 64 = `01000000` | none | — | **4** (otherwise) |

    In (b), the bits `00101` match both a's `001` and b's `00101`; b is longer. In (c), the full third byte `00101000` matches c as well, and c's 24 bits beat b's 21. In (e), the third byte starts `010`, which fails a, b, c and d, so the default applies.

    Check with ranges: entry b covers 151.64.40.0 to 151.64.47.255 ($2^{11} = 2048$ addresses), so 151.64.43.9 is inside it, and entry c covers only 151.64.40.0 to 151.64.40.255, so 151.64.43.9 is not. ✓

**Why longest prefix?** It lets an organisation's small block be routed differently from the large block it sits in; [N11](n11-ip.md#route-aggregation-and-more-specific-routes) shows where this comes from (L10 p.15 promises that explanation for the addressing part of the lecture).

**TCAMs.** Routers often do longest prefix matching with **ternary content addressable memories** (L10 p.15). Content addressable means you present the address to the TCAM and it **retrieves the matching entry in one clock cycle, regardless of the table size**. A Cisco Catalyst holds about 1M routing table entries in TCAM.

## Switching fabrics

The fabric transfers each packet from its input link to the right output link (L10 p.16). Its **switching rate** is the rate at which it can transfer packets from inputs to outputs, often measured as a multiple of the line rate.

- With $N$ inputs each at rate $R$, a switching rate of $N$ times the line rate, $NR$, is **desirable** (L10 p.16). Then the fabric can keep up even if every input is busy at once.

There are three major types (L10 p.17):

| Fabric | How a packet crosses | Limit |
|---|---|---|
| **Memory** (first-generation routers, L10 p.18) | the CPU copies the packet into system memory, then out to the output port | memory bandwidth: **2 bus crossings per datagram** |
| **Bus** (L10 p.19) | from input-port memory to output-port memory over one **shared bus** | **bus contention**: one packet at a time, so the bus bandwidth caps the switching speed. A 32 Gb/s bus (Cisco 5600) suffices for access routers. |
| **Interconnection network** (L10 pp.20–21) | a crossbar, Clos network or multistage switch with many paths | can move packets in parallel when they go to different outputs |

```mermaid
flowchart LR
    subgraph M["memory"]
        direction TB
        mi["input port"] -->|"crossing 1"| mm[("CPU memory")]
        mm -->|"crossing 2"| mo["output port"]
    end
    subgraph B["bus"]
        direction TB
        bi["inputs 1..N"] -->|"one at a time"| bb["shared bus"]
        bb --> bo["outputs 1..N"]
    end
    subgraph X["crossbar"]
        direction TB
        xi["inputs 1..N"] -->|"many at once"| xx["grid of crosspoints"]
        xx --> xo["outputs 1..N"]
    end
    M ~~~ B ~~~ X
```

*The three fabric types, after L10 pp.17–20. A memory fabric copies each packet twice over the system bus; a bus fabric carries one packet at a time; a crossbar connects different input-output pairs simultaneously.*

**Interconnection networks** were first built to connect processors in multiprocessors (L10 p.20). A **multistage switch** builds an $n \times n$ switch from several stages of smaller switches. To exploit parallelism, the switch fragments each datagram into **fixed-length cells** on entry, switches the cells through the fabric, and reassembles the datagram at the exit. For more speed, routers run several switching **planes** in parallel: the Cisco CRS uses 8 planes, each a 3-stage interconnection network, for up to hundreds of Tb/s (L10 p.21).

**Example 2.** A router has 8 input and 8 output ports, each at 1 Gb/s.

(a) What switching rate is needed so the fabric never holds packets back, even with all inputs busy?

(b) The router switches via memory, and its memory bandwidth is 12 Gb/s (total bits per second across the system bus, reads plus writes). What is the highest rate at which it can forward datagrams? Is it enough?

(c) What memory bandwidth would make the memory fabric keep up?

(d) With 1500-byte datagrams, how many datagrams per second can the 12 Gb/s design forward?

??? success "Solution"
    (a) $NR = 8 \times 1\ \text{Gb/s} = $ **8 Gb/s** (L10 p.16).

    (b) Each datagram crosses the bus twice, once into memory and once out (L10 p.18), so every forwarded bit uses 2 bits of memory bandwidth (derived). The forwarding rate is at most $12/2 = $ **6 Gb/s**, less than the 8 Gb/s offered, so **no**: at full load, packets queue at the inputs.

    (c) $2 \times NR = 2 \times 8 = $ **16 Gb/s** (derived).

    (d) $6 \times 10^9 / (1500 \times 8) = 6 \times 10^9 / 12\,000 = $ **500,000 datagrams/s**.

    Check: at 16 Gb/s of memory bandwidth, the forwarding limit is $16/2 = 8$ Gb/s $= NR$, exactly the offered load. ✓

## Input and output queueing

Queues can form on both sides of the fabric.

**Input port queueing** (L10 p.22). If the fabric is slower than the input ports combined, packets queue at the inputs, with queueing delay and **loss** when an input buffer overflows. A second problem is **head-of-the-line (HOL) blocking**: the datagram at the front of an input queue can stop the others behind it from moving forward. It happens when two inputs' head packets want the same output in the same slot: only one can cross, and the loser blocks everything behind it, even packets bound for an output that is idle.

**Output port queueing** (L10 pp.23–24), which the slide flags as "a really important slide". Buffering is needed when datagrams arrive **from the fabric faster than the link transmission rate**. Even a fabric running at $NR$ can deliver packets from several inputs to one output in the same slot, and that output can send only one at a time at rate $R$. So output queues bring **queueing delay and loss from output buffer overflow** (L10 p.24). This is the router queue of [N2](n02-delay-throughput.md#queueing-delay-and-traffic-intensity). Two decisions follow (L10 p.23):

- a **drop policy**: which datagrams to drop when no buffers are free, so datagrams can be lost to congestion;
- a **scheduling discipline**: which queued datagram to send next, which decides who gets the best performance and raises the question of network neutrality.

![Three panels with three inputs and outputs A, B, C. (a) Input queueing, slot 1: inputs 1 and 2 both have an A packet at the head; input 1 wins, input 2 is blocked, and its C packet waits behind although output C is idle. (b) Slot 2: input 1 sends B and input 2 sends A. (c) Output queueing with a fabric at N times R: all head packets cross in slot 1 and two A packets queue at output A](img/n10-hol.svg)
*Input queueing with HOL blocking (a, b) and output queueing (c), with the queues of Example 3. Redrawn in the style of L10 pp.22 and 24. Letters name each packet's output.*

**Example 3.** A router has 3 inputs and 3 outputs, A, B and C. Each input queue is FCFS. In each time slot, each input can send its head packet across the fabric, but each output can accept **only one packet per slot**; if two head packets want the same output, the lower-numbered input wins. At the start the queues hold, head first:

| Input | Queue (head first) |
|---|---|
| 1 | A, B |
| 2 | A, C |
| 3 | B |

No other packets arrive.

(a) Give the slot in which each packet crosses the fabric. How many slots until all input queues are empty?

(b) Which packet suffers HOL blocking, and in which slot?

(c) Now suppose the fabric runs at $NR$, so several packets can reach the same output in one slot (each input still sends one packet per slot). When does each packet cross, and where does the queueing happen instead?

??? success "Solution"
    (a) Slot by slot:

    | Slot | Head packets | Crosses | Blocked |
    |---|---|---|---|
    | 1 | in 1: A, in 2: A, in 3: B | in 1's A, in 3's B | in 2's A (lost to in 1) |
    | 2 | in 1: B, in 2: A | in 1's B, in 2's A | — |
    | 3 | in 2: C | in 2's C | — |

    All queues are empty after **3 slots**.

    (b) **Input 2's C packet**, in slot 1 (L10 p.22). Output C is idle in slots 1 and 2, but the C packet sits behind input 2's A packet, which lost the contention for output A. It only crosses in slot 3.

    (c) Slot 1: all three head packets cross (in 1's A, in 2's A, in 3's B). Slot 2: in 1's B and in 2's C cross. Everything has crossed after **2 slots**, and C's packet crosses one slot earlier. But output A received two packets in slot 1 and can send only one per slot, so **one A packet waits in output A's buffer** (L10 p.24). The queueing has moved from the input to the output.

    Check: 5 packets in total; in (a), 2 + 2 + 1 = 5 crossings; in (c), 3 + 2 = 5. ✓

## Buffer management

Abstractly, the output port is a **queue** (the waiting area) in front of a **link** (the server) of rate $R$ (L10 p.25). Buffer management makes two kinds of decision:

- **drop:** which packet to add, and which to drop, when buffers are full:
    - **tail drop:** drop the arriving packet;
    - **priority:** drop or remove packets on a priority basis;
- **marking:** which packets to mark to signal congestion, as in **ECN** and **RED**. Routers mark the ECN bits of the IP header ([N11](n11-ip.md#the-ipv4-datagram), L10 p.31); the TCP header's C and E bits carry the feedback back to the sender ([N9](n09-congestion.md#two-approaches)).

## Packet scheduling

**Packet scheduling** decides which packet to send next on the link (L10 p.26). The slides list first come first served, priority, round robin and weighted fair queueing, and describe the first two.

- **FCFS** (first come, first served), also called **FIFO**: packets are transmitted in order of arrival at the output port (L10 p.26).
- **Priority** (L10 p.27):
    - arriving traffic is **classified** and queued by class; **any header fields** can be used to classify;
    - the link sends a packet from the **highest-priority queue that has buffered packets**;
    - within a priority class, packets go **FCFS**.

In the slide's timeline (L10 p.27), a packet that has started transmission finishes before the next choice is made: a high-priority arrival waits for the low-priority packet in service, but jumps ahead of low-priority packets still waiting.

**Example 4.** An output link sends one packet per time unit. Six packets arrive at these times; H is high priority, L is low. A packet in service is never interrupted, and the link is idle at $t = 0$.

| Packet | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Arrival time | 0 | 0.5 | 1.2 | 1.5 | 2.5 | 5.5 |
| Class | H | L | L | H | H | L |

(a) Give the departure order and each packet's departure time (end of transmission) under FCFS.

(b) The same under priority scheduling.

(c) Compare the average delay (departure minus arrival) of the H packets under the two disciplines.

??? success "Solution"
    At each moment the link becomes free, look at the packets already waiting.

    | Packet | Class | Arrival | FCFS start → departure | Priority start → departure |
    |---|---|---|---|---|
    | 1 | H | 0 | 0 → 1 | 0 → 1 |
    | 2 | L | 0.5 | 1 → 2 | 1 → 2 |
    | 3 | L | 1.2 | 2 → 3 | 4 → 5 |
    | 4 | H | 1.5 | 3 → 4 | 2 → 3 |
    | 5 | H | 2.5 | 4 → 5 | 3 → 4 |
    | 6 | L | 5.5 | 5.5 → 6.5 | 5.5 → 6.5 |

    ![Timeline of Example 4: arrival arrows for packets 1 to 6 at times 0, 0.5, 1.2, 1.5, 2.5 and 5.5, with packets 1, 4 and 5 high priority and 2, 3 and 6 low; below, the FCFS row serves 1, 2, 3, 4, 5 from t = 0 to 5 and 6 from 5.5 to 6.5, and the priority row serves 1, 2, 4, 5, 3 from 0 to 5 and 6 from 5.5 to 6.5](img/n10-priority.svg)
    *Arrivals and packets in service under FCFS and non-preemptive priority, in the style of L10 p.27. Red is high priority, green low.*

    (a) FCFS sends in arrival order: **1, 2, 3, 4, 5, 6**, departing at 1, 2, 3, 4, 5 and 6.5.

    (b) Priority: at $t = 1$ only packet 2 is waiting (3 arrives at 1.2 and 4 at 1.5), so the L packet 2 goes. At $t = 2$, packets 3 (L) and 4 (H) wait: 4 goes. At $t = 3$, packets 3 and 5 (H, arrived 2.5) wait: 5 goes. Packet 3 finally goes at $t = 4$. Order **1, 2, 4, 5, 3, 6**, departing at 1, 2, 3, 4, 5 and 6.5.

    (c) H delays under FCFS: $1 - 0 = 1$, $4 - 1.5 = 2.5$, $5 - 2.5 = 2.5$, average **2** time units. Under priority: $1$, $3 - 1.5 = 1.5$, $4 - 2.5 = 1.5$, average $4/3 \approx$ **1.33** time units. Packet 3 pays: its delay grows from 1.8 to 3.8.

    Check: both schedules keep the link busy from 0 to 5 and send packet 6 from 5.5, so the set of departure times is the same (1, 2, 3, 4, 5, 6.5); priority only changes which packet gets which slot. ✓

## Network neutrality

Packet scheduling and buffer management are the **mechanisms** behind network neutrality (L10 p.28). The question has three sides:

- **technical:** how an ISP should share and allocate its resources;
- **social and economic:** protecting free speech, and encouraging innovation and competition;
- **legal:** rules and policies that are enforced, and different countries take different positions.

The 2015 US FCC *Open Internet* order set three "bright line" rules (L10 p.29):

- **no blocking** of lawful content, applications, services or non-harmful devices;
- **no throttling:** no impairing or degrading lawful traffic based on its content, application or service;
- **no paid prioritisation.**

The first two are subject to "reasonable network management". The order was rolled back in 2017, the rollback was reversed in 2024, and that reversal was itself rolled back in 2025 (L10 p.29).

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"num","q":"A router's forwarding table has these entries: 88.17.0.0/16 to interface 0, 88.17.64.0/18 to interface 1, 88.17.96.0/19 to interface 2, and otherwise interface 3. A datagram arrives for 88.17.100.5. Which interface does the router use? (Destination-based forwarding with longest prefix match.)","answer":2,"rtol":0,"atol":0.5,"why":"The third byte 100 = 01100100. It matches 88.17/16, the /18 (third byte 01xxxxxx, 64 to 127) and the /19 (011xxxxx, 96 to 127). The longest matching prefix, /19, wins, so interface 2 (L10 p.11)."},
  {"type":"tf","q":"Forwarding is a network-wide function that determines the end-to-end path a datagram takes from source host to destination host. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"Forwarding is the local, per-router data-plane function of moving a datagram from an input port to the right output port; choosing the end-to-end path is routing, done in the network-wide control plane (L10 pp.3–4)."},
  {"type":"mcq","q":"The input port does its lookup by \"match plus action\". What is matched, and against what?","options":["The destination address, against a forwarding table that the routing processor consults for every arriving datagram","The datagram's header field values, against a forwarding table held in the input port's own memory; the matching entry's action picks the output port","The datagram's header, against routing messages from neighbouring routers; the action recomputes the end-to-end path","The transport-layer port numbers, against the open sockets; the action delivers the segment to the right process"],"answer":1,"why":"Decentralised switching: using header field values, the input port looks up the output port in a forwarding table in its own memory, match plus action (L10 p.8). Computing paths is the control plane's job (L10 p.4), and socket demultiplexing happens in the receiving host's transport layer."},
  {"type":"num","q":"A first-generation router switches via memory. Its memory bandwidth, counting every bit read or written over the system bus, is 20 Gb/s. What is the highest rate, in Gb/s, at which it can forward datagrams? (Ignore all other overheads.)","answer":10,"unit":"Gb/s","rtol":0,"atol":0.05,"why":"Switching via memory costs 2 bus crossings per datagram, into memory and out again (L10 p.18), so each forwarded bit uses 2 bits of memory bandwidth: 20 / 2 = 10 Gb/s (derived)."},
  {"type":"mcq","q":"At a router with input queueing, the head packet of input 2 loses the contention for output 1 to another input. The packet behind it in input 2's queue is for output 3, which is idle. What is happening to that second packet?","options":["It suffers head-of-the-line blocking: it cannot move until the packet in front of it crosses","It crosses the fabric at once, because output 3 is idle","It is dropped by tail drop, because the output buffer is full","It waits in output 3's buffer because the link is slower than the fabric"],"answer":0,"why":"Head-of-the-line blocking: a queued datagram at the front of an input queue prevents the others in the queue from moving forward, even ones bound for idle outputs (L10 p.22). Output-buffer waiting is output queueing (L10 p.24)."},
  {"type":"tf","q":"If a router's switching fabric runs at N times the line rate, packets never queue inside the router. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"Packets from several inputs can reach the same output in one slot, and the output link sends at only R, so they buffer at the output port, with queueing delay and loss if the buffer overflows (L10 pp.23–24)."},
  {"type":"mcq","q":"An output link uses non-preemptive priority scheduling and sends one packet per time unit. At t = 0 it starts sending low-priority packet P (P arrived at t = 0). Low-priority Q arrives at t = 0.2 and high-priority R at t = 0.6. In what order do they leave?","options":["P, Q, R","R, P, Q","P, R, Q","Q, R, P"],"answer":2,"why":"P is already in service and finishes at t = 1. At t = 1 the link sends from the highest-priority queue with buffered packets, so R goes before Q, which arrived earlier but is low priority (L10 p.27). FCFS would give P, Q, R (L10 p.26)."},
  {"type":"tf","q":"With a TCAM, the time to find the longest matching prefix grows with the number of entries in the forwarding table. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"A TCAM is content addressable: present the address and it retrieves the entry in one clock cycle, regardless of the table size (L10 p.15)."},
  {"type":"open","q":"Explain the difference between the data plane and the control plane of the network layer, and describe the two ways of implementing the control plane.","model":"The data plane is a local, per-router function: it decides how a datagram arriving on an input port is forwarded to an output port, using values in its header, in hardware on a nanosecond time scale (L10 pp.4, 7). The control plane is network-wide logic: it decides how datagrams are routed among routers along the end-to-end path, in software on a millisecond time scale (L10 pp.4, 7). Traditionally, a routing-algorithm component runs in every router and they interact to build each forwarding table (L10 p.5); with software-defined networking, a remote controller computes the forwarding tables and installs them through a control agent in each router (L10 p.6)."},
  {"type":"open","q":"A router's output buffer is full. Describe the buffer-management choices it can make, and explain how packet scheduling relates to network neutrality.","model":"Buffer management decides which packets to drop when buffers are full: tail drop discards the arriving packet, while priority dropping removes packets on a priority basis; it can also mark packets to signal congestion, as ECN and RED do (L10 p.25). Scheduling decides which queued packet is sent next, e.g. FCFS or priority (L10 pp.26–27). Scheduling and buffer management are the mechanisms by which an ISP shares its resources, so they decide who gets the best performance; network neutrality asks how they may be used, and the 2015 FCC order banned blocking, throttling and paid prioritisation (L10 pp.23, 28–29)."}
]
</script>
