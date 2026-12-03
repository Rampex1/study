# N1. Internet overview, edge, core and switching

*Lecture 1 (L01), Introduction, pp. 1–36*

This page is the map for the networks half: what the Internet is made of, where the edge ends and the core begins, and the two ways a core can share its links (packet switching and circuit switching). The calculations are short: rate per user under FDM and TDM, and how many users each kind of switching can carry, which takes one binomial probability. Store-and-forward is introduced here and worked properly in [N2](n02-delay-throughput.md).

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/n01-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/n01-concepts.html" title="N1 concept map" loading="lazy"></iframe>

## What the Internet is

**The "nuts and bolts" view** (L01 pp.2–3) lists the parts:

- **Hosts**, also called **end systems**: laptops, phones, servers. They run the network applications and sit at the Internet's **edge**.
- **Packet switches**: **routers** and link-layer **switches**. They forward **packets**, the chunks a message is cut into.
- **Communication links**: fibre, copper, radio, satellite. A link's **transmission rate** in bits per second is often called its **bandwidth**.
- **Networks**: collections of devices, routers and links managed by one organisation. The Internet is a **network of networks**: interconnected **ISPs** (Internet Service Providers).

**The services view** (L01 p.4): the Internet is an infrastructure that provides services to distributed applications (Web, streaming, email, games), plus a programming interface that lets an application hand data to the network and receive it, much as a postal service offers several delivery options.

**Protocols** are everywhere: HTTP, TCP, IP, WiFi, Ethernet. Internet standards are published as **RFCs** (Request for Comments) by the **IETF** (Internet Engineering Task Force) (L01 p.3).

> A **protocol** defines the **format** and the **order** of messages sent and received among network entities, and the **actions** taken when a message is sent or received (L01 p.5).

L01 p.6 sets a human exchange ("Hi" / "Hi" / "Got the time?" / "2:00") beside a computer one (TCP connection request, TCP connection response, an HTTP GET, the file). Both have agreed message formats, a fixed order, and a defined reaction to each message.

## Edge, access networks and core

The lecture splits the Internet into three parts (L01 pp.7–9):

| Part | What it contains | Examples |
|---|---|---|
| **Network edge** | hosts: clients and servers | laptops, phones; servers, often in data centres |
| **Access network** | the link(s) from a host to its first ("edge") router; wired or wireless | home cable or DSL, campus Ethernet, WiFi, 4G/5G |
| **Network core** | the mesh of interconnected routers; the network of networks | ISP backbones |

**Access networks** (L01 pp.10–15):

| Access type | How it works | Shared or dedicated | Rates on the slides |
|---|---|---|---|
| Cable (p.11) | homes on a neighbourhood cable, to the **cable headend**; video, data and control use separate frequency channels (**FDM**) | shared by the homes on the cable | — |
| DSL (p.12) | the existing telephone line to the central office's **DSLAM**; voice and data on different frequencies; data goes to the Internet, voice to the telephone network | dedicated line per home | 24–52 Mb/s down, 3.5–16 Mb/s up |
| Home network (p.13) | cable or DSL modem, a router with firewall and NAT, a WiFi access point, wired Ethernet; often one box | — | WiFi 54, 450 Mb/s; Ethernet 1 Gb/s |
| Wireless LAN (p.14) | access point within about 100 ft, 802.11b/g/n (WiFi) | shared | 11, 54, 450 Mb/s |
| Cellular (p.14) | base station run by a mobile operator, tens of km | shared | tens of Mb/s (4G/5G) |
| Enterprise (p.15) | companies, universities: a mix of Ethernet switches, routers and WiFi | — | Ethernet 100 Mb/s, 1, 10 Gb/s |

Wireless access is shared by definition: every host in range of a base station (access point) competes for it (L01 p.14).

## The network core: forwarding and routing

The core is a **mesh of interconnected routers**. With **packet switching**, hosts break application messages into packets, and the network passes each packet from router to router along a path from source to destination (L01 p.16).

A router does two jobs (L01 p.17):

| | Forwarding | Routing |
|---|---|---|
| Scope | **local**, inside one router | **global**, across the network |
| What it does | moves an arriving packet from the input link to the right output link | decides the source-to-destination paths packets take |
| How | look up a header value (the destination address) in the **local forwarding table** and read off the output link | **routing algorithms** compute the paths, and their result fills the forwarding tables |
| Other name | "switching" | — |

On L01 p.17 the table maps header values to output links, for instance `0111 → 2`: a packet whose header holds `0111` leaves on link 2. The road-trip analogy (L01 pp.18–19): **routing** is planning the whole route across the country; **forwarding** is choosing the right exit at each interchange you reach.

## Packet switching: store-and-forward, queueing and loss

**Transmission delay.** Pushing all $L$ bits of a packet onto a link of rate $R$ bits/s takes (L01 p.20)

$$
d_{\text{trans}} = \frac{L}{R} \ \text{seconds}.
$$

L01 p.20's one-hop example: $L = 10$ kbit on $R = 100$ Mb/s takes $10^4 / 10^8 = 10^{-4}$ s $= 0.1$ ms.

**Store-and-forward.** A router must receive the **entire** packet before it can start sending it on the next link (L01 p.20). So a packet pays the full $L/R$ on every link it crosses, not once.

![Timeline with two rows, link 1 and link 2. Packets 1, 2 and 3 occupy link 1 during the first, second and third L/R intervals and link 2 one interval later each, so packet 1 starts on link 2 at L/R and packet 3 finishes at 4L/R](img/n01-store-forward.svg)
*Three packets of $L$ bits over two links of rate $R$ (the picture on L01 p.20, redrawn as a timeline). Packet 1 starts on link 2 only once its last bit has arrived. While it crosses link 2, packet 2 crosses link 1: the links work in parallel.*

Reading the timeline, ignoring propagation and processing (derived from the store-and-forward rule; not stated on the slides):

- one packet over $N$ equal links arrives after $N\dfrac{L}{R}$;
- $P$ packets sent back to back over $N$ equal links finish after $(N + P - 1)\dfrac{L}{R}$: the first packet takes $N L/R$, and each later one arrives $L/R$ behind it. In the figure, $N = 2$ and $P = 3$ give $4L/R$.

When the two links have different rates, packets can pile up at the router; [N2](n02-delay-throughput.md) works that case with a timing table.

!!! exam "On the exam"
    Midterm 1 had a 12-mark packet-timing question built on store-and-forward: one packet's arrival time, then several packets, then the same message sent as a single packet, with an explanation of how many bits the router must hold before it can begin forwarding. [N2](n02-delay-throughput.md) works the full pattern with new numbers.

**Queueing and loss** (L01 pp.21–22). On L01 p.21, hosts A and B send over 100 Mb/s links into a router whose output link runs at 1.5 Mb/s. If the arrival rate in bits/s exceeds the output link's rate for a while:

- packets **queue** in the router's buffer, waiting for the output link (queueing delay);
- if the buffer fills, arriving packets are **dropped** (lost).

```mermaid
flowchart LR
    A["host A"] -->|"R = 100 Mb/s"| Q
    B["host B"] -->|"R = 100 Mb/s"| Q
    Q["router: queue of packets<br/>waiting for the output link<br/>▮ ▮ ▮ ▮ ▮"] -->|"R = 1.5 Mb/s"| C["host C"]
    Q -.->|"buffer full"| X["packet dropped"]
```

*The picture on L01 p.21, redrawn: two fast input links feed one slow output link, so packets wait in the router's buffer; L01 p.22 adds the loss when that buffer is full.*

Queueing happens whenever work arrives faster than it can be served, like cars at a toll plaza or people at a bus stop.

## Circuit switching, FDM and TDM

**Circuit switching** reserves end-to-end resources for a "call" between source and destination (L01 p.23):

- In the slide's network every link carries four circuits; one call holds the 2nd circuit on the top link and the 1st on the right link.
- The resources are **dedicated**: no sharing, so performance is guaranteed, like a circuit.
- A reserved circuit sits **idle** when its call has nothing to send; nobody else can use it.
- Traditional telephone networks work this way.

A link's capacity is split into circuits in one of two ways (L01 p.24):

- **FDM** (frequency division multiplexing): the frequency range is cut into narrow bands. Each call owns one band **all the time** and can send at that narrow band's maximum rate.
- **TDM** (time division multiplexing): time is cut into repeating **frames** of slots. Each call owns periodic slot(s) and sends at the **full** rate of the wide band, but only during its own slots.

![Left: a frequency-time plane cut into four horizontal bands labelled user A to D. Right: the same plane cut into vertical slots cycling A, B, C, D, with one frame of four slots marked](img/n01-fdm-tdm.svg)
*FDM gives each user a narrow strip of frequency for all time; TDM gives each user the whole band for a strip of time (the idea on L01 p.24, redrawn). With equal shares the long-run rate per user is the same.*

**Rate per user** (derived from L01 p.24). Take a link of rate $R$ shared by $n$ circuits:

- **FDM**, $n$ equal bands: each user gets $R/n$, continuously.
- **TDM**, $n$ slots per frame, one each: each user sends at $R$ during its slot, which is a fraction $1/n$ of the time, so its average rate is $R/n$. A user that owns $m$ of the $n$ slots averages $mR/n$.

Bits sent in one slot of length $\tau$ are $R\tau$; one slot per frame of length $T_f$ gives a rate $R\tau/T_f$.

**Example 1.** A circuit-switched link runs at 2.4 Mb/s (1 Mb/s $= 10^6$ b/s) and uses TDM with 12 slots per frame. Each slot lasts 0.5 ms, so a frame lasts 6 ms. Setting up a circuit takes 400 ms, and a user's circuit is one slot per frame.

(a) How many bits does a user send in one slot, and what is its average rate?

(b) How long does it take to send a 1.5 Mbit file ($1.5 \times 10^6$ bits), from the start of circuit setup until the last bit is sent, using the user's average rate?

(c) An FDM link of the same total rate is split into 12 equal bands. What rate does one user get, and how long does the same file take with the same setup time?

(d) Repeat (b) for a user granted 3 of the 12 slots.

??? success "Solution"
    (a) Bits per slot: $R\tau = (2.4 \times 10^6)(0.5 \times 10^{-3}) = 1200$ bits. One slot every 6 ms gives

    $$
    \frac{1200 \text{ bits}}{6 \times 10^{-3} \text{ s}} = 2 \times 10^5 \text{ b/s} = 0.2 \text{ Mb/s},
    $$

    the same as $R/n = 2.4/12 = 0.2$ Mb/s.

    (b) Setup, then the file at the user's average rate:

    $$
    t = 0.4 + \frac{1.5 \times 10^6}{0.2 \times 10^6} = 0.4 + 7.5 = 7.9 \text{ s}.
    $$

    (c) One band carries $2.4/12 = 0.2$ Mb/s continuously, the same average as TDM, so the time is again $7.9$ s. FDM and TDM differ in *how* the share is delivered (a narrow band all the time versus the full band in bursts), not in the long-run rate.

    (d) $m = 3$ slots: rate $3 \times 0.2 = 0.6$ Mb/s, and $t = 0.4 + 1.5/0.6 = 0.4 + 2.5 = 2.9$ s.

    Check: in (b), 7.5 s of sending is 1250 frames, and $1250 \times 1200 = 1.5 \times 10^6$ bits. ✓ Note also that the user's slots stay reserved even when the user stops sending: that is the idle-circuit cost of circuit switching.

## Packet switching versus circuit switching

L01 p.25 sets up the comparison:

- one 1 Gb/s link;
- each user sends at 100 Mb/s when **active**, and is active 10% of the time.

**Circuit switching** must reserve 100 Mb/s for every user, active or not: $1000 / 100 = 10$ users.

**Packet switching** reserves nothing. Trouble (queueing, then loss) comes only when more than 10 users are active at the same moment, since $11 \times 100$ Mb/s exceeds the link. With 35 users, the slide says this happens with probability "less than .0004", and asks how that value was obtained.

**The binomial model** (derived; the binomial formula is not on the slides). Using the rules on L01 p.26 (independent events multiply; $P(\text{not } A) = 1 - P(A)$), assume users are active independently, each with probability $p$. The number active, $X$, out of $N$ users, is binomial:

$$
P(X = k) = \binom{N}{k} p^k (1 - p)^{N - k}, \qquad \binom{N}{k} = \frac{N!}{k!\,(N - k)!}.
$$

Choose $k$ active users in $\binom{N}{k}$ ways; each specific choice has probability $p^k(1-p)^{N-k}$. If the link carries $n$ simultaneous active users, the overload probability is the tail

$$
P(X > n) = \sum_{k = n + 1}^{N} \binom{N}{k} p^k (1 - p)^{N - k} = 1 - \sum_{k = 0}^{n} \binom{N}{k} p^k (1 - p)^{N - k}.
$$

Use whichever sum is shorter. For the slide's numbers ($N = 35$, $p = 0.1$, $n = 10$) the exact tail is $P(X \ge 11) \approx 0.00042$, so the slide's "less than .0004" is a rounded figure: read it as "about 0.0004".

**Why packet switching wins for bursty traffic** (L01 p.27):

- it shares resources: an idle user costs nothing, so far more users fit;
- there is no call setup;
- but heavy congestion is possible, giving delay and loss when buffers overflow; protocols for reliable transfer and congestion control are needed to cope (transport layer, later sections).

Circuit switching is the reverse: guaranteed rate and delay, at the price of idle reserved capacity and setup time.

**Example 2.** A 400 Mb/s link is shared by users who each send at 50 Mb/s while active and are active 15% of the time, independently of one another.

(a) With circuit switching, how many users can the link support?

(b) With packet switching and 20 users, find the probability that the active users need more than the link's rate. Write the expression before evaluating it.

(c) On average, how many of the 20 users are active, and what load do they offer?

(d) What is the largest number of users packet switching can admit while keeping the probability in (b) below 0.01?

??? success "Solution"
    (a) Each circuit reserves 50 Mb/s whether or not it is used: $400/50 = 8$ users.

    (b) The link carries 8 active users at once ($8 \times 50 = 400$ Mb/s). Overload means $X > 8$, with $X \sim \text{Binomial}(20, 0.15)$:

    $$
    P(X > 8) = \sum_{k = 9}^{20} \binom{20}{k} (0.15)^k (0.85)^{20 - k} = 1 - \sum_{k = 0}^{8} \binom{20}{k} (0.15)^k (0.85)^{20 - k} \approx 0.00133 .
    $$

    The first terms dominate: $P(X = 9) \approx 0.00108$ and $P(X = 10) \approx 0.00021$; the rest add about $0.00004$.

    (c) The mean of a binomial is $Np = 20 \times 0.15 = 3$ active users, offering $3 \times 50 = 150$ Mb/s on average, well under 400 Mb/s.

    (d) Recompute the tail $P(X > 8)$ as $N$ grows: $N = 25$ gives $0.00797$ and $N = 26$ gives $0.0106$. So the limit is $N = 25$ users, more than three times the 8 of circuit switching.

    Check: the probabilities in (b) are small because 9 or more active users is far above the mean of 3; and the tail grows with $N$, as it must, since more users means more chances of a crowd.

## A network of networks

Hosts reach the Internet through **access ISPs**, and the access ISPs must be interconnected so that any two hosts can exchange packets. The structure grew step by step, driven by economics and national policy (L01 pp.28–36):

1. **Connect every access ISP to every other directly?** That needs $O(N^2)$ links for $N$ ISPs: it does not scale (p.30).
2. **Connect each access ISP to one global transit ISP.** The access ISP is the **customer** and pays the **provider** ISP (p.31).
3. **Competing global ISPs** appear (p.32). They must interconnect too, through **peering links** and **IXPs** (Internet exchange points, where many ISPs meet) (p.33).
4. **Regional ISPs** arise between access ISPs and the large ISPs (p.34).
5. **Content provider networks** (Google, Microsoft, Akamai) run their own private networks to bring services and content close to users (p.35).

```mermaid
flowchart TB
    T1a["Tier-1 ISP"] --- IXP1(("IXP"))
    T1b["Tier-1 ISP"] --- IXP1
    T1b --- IXP2(("IXP"))
    CP["Content provider network"] --- IXP2
    T1a --- A5["access ISP"]
    T1a --- RA["Regional ISP"]
    IXP1 --- RA
    T1b --- RB["Regional ISP"]
    IXP2 --- RB
    RA --- A1["access ISP"]
    RA --- A2["access ISP"]
    RB --- A3["access ISP"]
    RB --- A4["access ISP"]
    CP --- A4
```

*The hierarchy on L01 p.36, simplified. Lines are connections between networks; the top-level networks interconnect at IXPs, and some access ISPs connect straight to a tier-1 ISP or a content provider, skipping a level.*

At the centre sits a small number of large, well-connected networks (L01 p.36):

- **Tier-1 commercial ISPs** (e.g. Level 3, Sprint, AT&T, NTT), with national and international coverage;
- **content provider networks** (e.g. Google, Facebook): private networks that connect their data centres to the Internet, often **bypassing** tier-1 and regional ISPs.

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"mcq","q":"A router reads the destination address in an arriving packet, looks it up in its table, and sends the packet out on link 3. Which network-core function is this?","options":["Routing, because it uses the destination address","Forwarding, a local per-packet action","Multiplexing, because several packets share link 3","Circuit setup, because the output link is chosen in advance"],"answer":1,"why":"Moving a packet from an input link to the right output link by a table lookup is forwarding (also called switching), a local action. Routing is the global computation of paths that fills those tables (L01 p.17)."},
  {"type":"tf","q":"With DSL, each home's line to the central office is shared with its neighbours' lines, the way a cable network is shared. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"DSL uses each home's own existing telephone line, a dedicated line to the DSLAM at the central office, with dedicated downstream and upstream rates; it is cable that puts many homes on one shared cable (L01 pp.11–12)."},
  {"type":"num","q":"A 600 Mb/s link uses circuit switching. Each user needs 40 Mb/s while active and is active 10% of the time. How many users can the link support?","answer":15,"unit":"users","why":"Circuit switching reserves each user's full rate whether or not the user is active: 600 / 40 = 15 users (the reasoning of L01 p.25)."},
  {"type":"num","q":"Five users share a packet-switched link that can carry 2 active users at once. Each is active with probability 0.1, independently. Find the probability that more than 2 are active.","answer":0.00856,"why":"\\(P(X \\gt 2) = \\binom{5}{3}(0.1)^3(0.9)^2 + \\binom{5}{4}(0.1)^4(0.9) + (0.1)^5 = 0.0081 + 0.00045 + 0.00001 = 0.00856\\) (binomial model, derived; it answers the question posed on L01 p.25)."},
  {"type":"num","q":"A 4.8 Mb/s link uses TDM with 16 slots per frame, and each user owns one slot per frame. What is one user's average rate, in Mb/s?","answer":0.3,"unit":"Mb/s","why":"The user sends at the full 4.8 Mb/s during one slot in 16, so its average is 4.8 / 16 = 0.3 Mb/s (TDM on L01 p.24)."},
  {"type":"tf","q":"Under TDM, a user transmits at only a fraction of the link's rate, but does so all the time. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"That describes FDM. Under TDM a user sends at the full rate of the (wide) band, but only during its own periodic slots (L01 p.24)."},
  {"type":"mcq","q":"Why is the Internet not built by connecting every access ISP directly to every other access ISP?","options":["Direct links would need a circuit-switched core","Access ISPs are forbidden to exchange traffic directly","The number of links grows as the square of the number of ISPs, so it does not scale","Direct links cannot carry packets between different countries"],"answer":2,"why":"With N access ISPs a full mesh needs on the order of N² links, which does not scale; instead ISPs connect through transit providers, IXPs and peering (L01 p.30)."},
  {"type":"open","q":"Name the three parts of the Internet the lecture distinguishes (edge, access, core), give one example of each, and say where an IXP and a content provider network fit.","model":"Edge: hosts (end systems), the clients and servers that run applications, e.g. a laptop or a server in a data centre. Access network: the links from a host to its first router, e.g. home cable or DSL, campus Ethernet, WiFi or 4G/5G. Core: the mesh of interconnected routers, a network of networks run by ISPs (L01 pp.7–9). An IXP is a meeting point in the core where several ISPs interconnect and peer (L01 p.33). A content provider network such as Google's is a private network linking its data centres to the Internet, often bypassing tier-1 and regional ISPs to get close to users (L01 pp.35–36)."},
  {"type":"open","q":"Explain why packet switching can admit many more users than circuit switching on the same link, and what it gives up in exchange.","model":"Circuit switching reserves each user's peak rate for the whole call, even while the user is idle, so the user count is link rate divided by per-user rate. Packet switching reserves nothing: idle users cost nothing, and trouble arises only when more users are active at once than the link can carry, which for bursty users is rare (a binomial tail). In exchange it loses the guarantee: when too many users are active, packets queue (delay) and can be dropped when the buffer fills (loss), so protocols for reliable transfer and congestion control are needed (L01 pp.25, 27)."}
]
</script>
