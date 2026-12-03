# N2. Delay, loss, throughput and layering

*Lecture 1 (L01), Introduction, pp. 37–56*

How long does a packet take to cross a network, how fast can a file get through, and which layer of the protocol stack does what? This page works the delay calculations that Midterm 1 spent 12 marks on: one packet over two links, several packets through a router with a timing table, and throughput before and after a link upgrade. It ends with the five-layer stack and encapsulation. No networking formulas were on the midterm formula sheets, so learn the ones here.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/n02-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/n02-concepts.html" title="N2 concept map" loading="lazy"></iframe>

## How delay and loss occur

Packets wait in router buffers for their turn on the output link. The queue grows whenever the arrival rate to a link temporarily exceeds the link's capacity. The buffer is finite: when it is full, an arriving packet is **dropped** (lost) (L01 p.37).

## Four sources of delay

At each node (router) a packet meets four delays (L01 pp.38–39):

$$
d_{\text{nodal}} = d_{\text{proc}} + d_{\text{queue}} + d_{\text{trans}} + d_{\text{prop}} .
$$

```mermaid
flowchart LR
    IN["packet arrives<br/>at router A"] --> P["processing<br/>check bit errors,<br/>choose output link"]
    P --> Q["queueing<br/>wait in the buffer<br/>for the output link"]
    Q --> T["transmission<br/>push L bits onto<br/>the link: L/R"]
    T --> PR["propagation<br/>travel the link:<br/>d/s"]
    PR --> OUT["reaches<br/>router B"]
```

*The four delays of one hop, in the order a packet meets them (the picture on L01 p.38, redrawn). The first three happen inside router A; propagation happens on the link.*

| Delay | What it is | Size |
|---|---|---|
| $d_{\text{proc}}$, processing | check bit errors, choose the output link | typically microseconds or less |
| $d_{\text{queue}}$, queueing | wait at the output link until it is free | depends on congestion; from 0 to large |
| $d_{\text{trans}}$, transmission | push all $L$ bits onto a link of rate $R$ bits/s: $d_{\text{trans}} = L/R$ | depends on packet length and link rate |
| $d_{\text{prop}}$, propagation | one bit travels the link's length $d$ at speed $s$: $d_{\text{prop}} = d/s$, with $s \approx 2 \times 10^8$ m/s | depends on distance only |

**Transmission and propagation are very different** (L01 p.39):

- $d_{\text{trans}} = L/R$ is about the **packet and the link rate**. It has nothing to do with distance.
- $d_{\text{prop}} = d/s$ is about **distance**. It has nothing to do with the packet length or the rate.

For a path of several links, add the delays of each hop. With store-and-forward (see [N1](n01-internet-overview.md)), each router waits for the whole packet, so the packet pays $L/R$ on **every** link.

**One packet over two links**, with no queueing and no processing: the last bit reaches the destination at

$$
t = \frac{L}{R_1} + d_{\text{prop},1} + \frac{L}{R_2} + d_{\text{prop},2} .
$$

The first term is the time to push the packet out; the router has all of it once its last bit has propagated across link 1; then the router pushes it onto link 2, and its last bit propagates to the destination.

!!! exam "On the exam"
    Midterm 1 question 2 opened with exactly this: the time the last bit of the first packet reaches the receiver over a two-link path with unequal rates, written as a sum of the four transmission and propagation terms before evaluating it.

**Example 1.** A 12,000-bit packet goes from host A through one router to host B. Link A–router: 20 Mb/s, 600 km long. Link router–B: 4 Mb/s, 1,000 km long. Signals propagate at $2 \times 10^8$ m/s. Take 1 Mb/s $= 10^6$ b/s, no processing delay, and no other traffic. Times are in ms from the moment A starts sending.

(a) Find the transmission and propagation delay on each link.

(b) When does the first bit reach the router? When does the last bit? When can the router start sending on the second link, and why not earlier?

(c) Write an expression for the time the last bit reaches B, and evaluate it.

(d) Which delay dominates the total?

??? success "Solution"
    (a) Transmission: $L/R_1 = 12000 / (20 \times 10^6) = 0.6$ ms and $L/R_2 = 12000 / (4 \times 10^6) = 3$ ms. Propagation: $d_1/s = 6 \times 10^5 / (2 \times 10^8) = 3$ ms and $d_2/s = 10^6 / (2 \times 10^8) = 5$ ms.

    (b) The first bit leaves A at $t = 0$ and arrives after one propagation delay: $3$ ms. The last bit leaves A at $0.6$ ms and arrives at $0.6 + 3 = 3.6$ ms. The router is store-and-forward, so it starts on link 2 only when the whole packet is in: $3.6$ ms.

    (c)

    $$
    t = \frac{L}{R_1} + d_{\text{prop},1} + \frac{L}{R_2} + d_{\text{prop},2} = 0.6 + 3 + 3 + 5 = 11.6 \text{ ms}.
    $$

    (d) Propagation: $3 + 5 = 8$ ms of the $11.6$ ms. Transmission adds $3.6$ ms.

    Check: on link 2 the last bit leaves the router at $3.6 + 3 = 6.6$ ms and arrives $5$ ms later, at $11.6$ ms. ✓

## The caravan analogy

L01 pp.40–41 pictures a packet as a caravan of cars:

| Caravan | Network |
|---|---|
| a car | a bit |
| the caravan | a packet |
| a toll booth serving one car | the link transmitting one bit |
| driving between booths | propagation |

On L01 p.40, ten cars, a booth takes 12 s per car, and the booths are 100 km apart at 100 km/h. The whole caravan is pushed through the first booth in $10 \times 12 = 120$ s, and the last car then needs 1 hour to reach the second booth: the caravan is lined up there after 62 minutes. On L01 p.41 the cars drive at 1000 km/h and a booth takes one minute per car. The first car reaches the second booth after 7 minutes, while three cars are still at the first booth.

The lesson of p.41: **bits of a packet can reach the next router before the sender has finished transmitting the packet.** That happens whenever $d_{\text{prop}} < d_{\text{trans}}$. Store-and-forward still holds: the router can't forward until the last bit arrives.

**Example 2.** An 8-car caravan drives through toll booths 60 km apart. Measure time from when the first car starts service at booth 1.

(a) Each booth takes 15 s per car and the cars drive at 90 km/h. When is the whole caravan lined up in front of booth 2?

(b) Now cars drive at 600 km/h and each booth takes 2.5 min per car. When does the first car reach booth 2? How many cars have not yet left booth 1 at that moment?

(c) Translate (b) into packets: which is larger here, the transmission delay or the propagation delay?

```mermaid
flowchart LR
    C["caravan<br/>8 cars"] --> B1["toll booth 1<br/>15 s per car<br/>(transmission)"]
    B1 -->|"60 km at 90 km/h<br/>(propagation)"| B2["toll booth 2"]
```

*Example 2(a) as on L01 p.40: the booth serves one car at a time, like a link sending one bit at a time, and the drive between booths is propagation.*

??? success "Solution"
    (a) Pushing the caravan through booth 1 takes $8 \times 15 = 120$ s $= 2$ min (transmission). The last car then drives $60 / 90$ h $= 40$ min (propagation). Total: $2 + 40 = 42$ min.

    (b) The first car leaves booth 1 after its 2.5 min of service and drives $60/600$ h $= 6$ min, so it reaches booth 2 at $2.5 + 6 = 8.5$ min. By then booth 1 has finished cars at 2.5, 5 and 7.5 min: 3 cars have left, and $8 - 3 = 5$ cars (one in service, four waiting) are still at booth 1.

    (c) The "transmission delay" of the caravan is $8 \times 2.5 = 20$ min, and the "propagation delay" is 6 min. Since $d_{\text{prop}} < d_{\text{trans}}$, the first bits reach the next node long before the last bit has left.

    Check: with the slide's numbers the same method gives $120\text{ s} + 1\text{ h} = 62$ min, and $1 + 6 = 7$ min with $10 - 7 = 3$ cars left, matching L01 pp.40–41. ✓

## Queueing delay and traffic intensity

Let $a$ be the average packet arrival rate (packets/s), $L$ the packet length (bits) and $R$ the link rate (bits/s). The **traffic intensity** is (L01 p.42)

$$
\frac{La}{R} = \frac{\text{arrival rate of bits}}{\text{service rate of bits}} .
$$

- $La/R \approx 0$: the average queueing delay is small.
- $La/R \to 1$: the average queueing delay becomes large.
- $La/R > 1$: more work arrives than the link can serve. The queue grows without bound and the average delay is infinite; in a real router the buffer fills and packets are lost.

The delay blows up **before** the intensity reaches 1 (L01 p.42 shows the curve). The reason is not on the slides: arrivals are random and bunch up (derived; KR 7e §1.4.2). Design for $La/R$ comfortably below 1.

![Average queueing delay against traffic intensity La/R: almost flat near 0, about 1 at 0.5, 3 at 0.75, then rising steeply toward infinity as La/R approaches 1; a dashed line at 1 marks where the queue grows without bound](img/n02-traffic-intensity.svg)
*The shape on L01 p.42. The lecture gives no formula for the curve; this one is drawn as $I/(1 - I)$ times $L/R$ with $I = La/R$ (the average wait of the standard M/M/1 queue), only to show the shape. You are not expected to use it.*

**Example 3.** A router's output link runs at 24 Mb/s. Packets of 1,500 bytes (1 byte = 8 bits) arrive for it at an average of 1,500 packets/s.

(a) Find the traffic intensity.

(b) What average arrival rate, in packets/s, would make the intensity exactly 1?

(c) A second flow of 500-byte packets at 400 packets/s joins the same link. Find the new intensity.

(d) Suppose instead that the 1,500-byte packets arrive steadily at 2,200 packets/s, and the buffer holds 6 MB (1 MB $= 10^6$ bytes, so $48 \times 10^6$ bits) and starts empty. Treating the traffic as a steady flow, how long until the buffer is full, and what happens next?

??? success "Solution"
    (a) $L = 1500 \times 8 = 12000$ bits.

    $$
    \frac{La}{R} = \frac{12000 \times 1500}{24 \times 10^6} = \frac{18 \times 10^6}{24 \times 10^6} = 0.75 .
    $$

    (b) $a = R/L = 24 \times 10^6 / 12000 = 2000$ packets/s.

    (c) Add the bit rates: $18 \times 10^6 + (500 \times 8)(400) = 18 \times 10^6 + 1.6 \times 10^6 = 19.6 \times 10^6$ b/s. Intensity $19.6/24 \approx 0.817$. The average queueing delay rises, since the intensity has moved further up the curve.

    (d) Arrivals bring $12000 \times 2200 = 26.4$ Mb/s and the link removes 24 Mb/s, so the backlog grows at $2.4$ Mb/s (intensity $1.1 > 1$). The buffer fills after $48 \times 10^6 / (2.4 \times 10^6) = 20$ s. After that, the excess packets are dropped: about $2.4 \times 10^6 / 12000 = 200$ packets/s are lost.

    Check: in (b), $La/R = 12000 \times 2000 / (24 \times 10^6) = 1$. ✓

## Several packets through a router: the timing table

When a message is split into packets and the second link is slower than the first, packets reach the router faster than it can send them. They queue, and each waits longer than the one before. The lecture gives the single-packet case; the multi-packet bookkeeping below is what the midterm used.

!!! offslides "Not on the slides"
    The rule for several packets is not in Lecture 1; it generalises the method of the Midterm 1 solutions (MT1 solutions p.1). Packets $k = 1, 2, \dots$ cross a store-and-forward router R that serves them first-come first-served, one at a time on its output link, while it keeps receiving on its input link. Let

    - $a_k$ = time the **last bit** of packet $k$ reaches R;
    - $s_k$ = time R **starts** sending packet $k$ on link 2.

    Then

    $$
    s_1 = a_1, \qquad s_k = \max\!\left(a_k,\ s_{k-1} + \frac{L}{R_2}\right) .
    $$

    R starts packet $k$ when two things are true: the packet has fully arrived ($a_k$), and link 2 has finished the previous packet ($s_{k-1} + L/R_2$). The packet then waits

    $$
    d_{\text{queue},k} = s_k - a_k ,
    $$

    and its last bit reaches the destination at $s_k + L/R_2 + d_{\text{prop},2}$.

For back-to-back packets of equal length $L$ sent from $t = 0$, $a_k = kL/R_1 + d_{\text{prop},1}$. Two cases follow from the recurrence:

- **$R_2 < R_1$** (link 2 slower): the second term wins from packet 2 on, link 2 is never idle, and each packet waits $L/R_2 - L/R_1$ longer than the one before.
- **$R_2 \ge R_1$**: $a_k$ wins every time, and no packet waits.

Either way, the last of $P$ packets reaches the destination at (derived from the recurrence)

$$
t_P = d_{\text{prop},1} + d_{\text{prop},2} + \frac{L}{R_1} + \frac{L}{R_2} + (P - 1)\frac{L}{\min(R_1, R_2)} .
$$

With equal rates and no propagation this is the $(P + 1)L/R$ of the store-and-forward timeline in [N1](n01-internet-overview.md).

!!! exam "On the exam"
    Midterm 1 question 2 asked, for the last of three packets on a two-link path with a slower second link: when its last bit reaches the router, when the router starts sending it, when its last bit reaches the receiver, and its queueing delay, all entered in a table. The next part sent the whole message as one packet, asked for its arrival time, and asked why splitting lets the router start sooner, counting how much of the message the router has to hold before it can send anything in each case. A last part asked for the highest steady end-to-end rate before and after the faster link was upgraded, naming the link that sets it each time.

**Example 4.** Host S sends an 18,000-bit message to host D through one router R.

- Link S–R: 9 Mb/s, propagation 1 ms. Link R–D: 3 Mb/s, propagation 2 ms. 1 Mb/s $= 10^6$ b/s.
- S splits the message into four 4,500-bit packets, P1 to P4, and sends them back to back starting at $t = 0$.
- No other traffic, no processing delay, no loss, enough buffer; ignore headers.
- R is store-and-forward, serves packets in arrival order, sends one packet at a time on each link, and can keep receiving from S while it sends to D.
- Give all times in ms from $t = 0$.

(a) Find the transmission delay of one packet on each link.

(b) Complete a table for P1 to P4: when the last bit reaches R, when R starts sending to D, when the last bit reaches D, and the queueing delay at R.

(c) S instead sends the whole message as one 18,000-bit packet. When does its last bit reach D? How much of the message must R hold before it sends its first bit to D, in each case, and why is the four-packet version faster?

(d) Back in the four-packet case, link R–D is upgraded to 18 Mb/s. Find each packet's queueing delay and when P4 reaches D.

(e) S now has an endless supply of 4,500-bit packets (original rates). What is the long-run end-to-end throughput, and which link limits it?

??? success "Solution"
    (a) $L/R_1 = 4500 / (9 \times 10^6) = 0.5$ ms. $L/R_2 = 4500 / (3 \times 10^6) = 1.5$ ms.

    (b) Last bit of P$k$ leaves S at $0.5k$ ms and reaches R 1 ms later: $a_k = 0.5k + 1$. Then $s_k = \max(a_k,\ s_{k-1} + 1.5)$, arrival at D $= s_k + 1.5 + 2$, and queueing $= s_k - a_k$.

    | Packet | Last bit reaches R, $a_k$ | R starts sending to D, $s_k$ | Last bit reaches D | Queueing delay at R |
    |---|---|---|---|---|
    | P1 | $0.5 + 1 = 1.5$ | $1.5$ | $1.5 + 1.5 + 2 = 5$ | $0$ |
    | P2 | $1 + 1 = 2$ | $\max(2,\ 1.5 + 1.5) = 3$ | $3 + 3.5 = 6.5$ | $3 - 2 = 1$ |
    | P3 | $1.5 + 1 = 2.5$ | $\max(2.5,\ 3 + 1.5) = 4.5$ | $4.5 + 3.5 = 8$ | $4.5 - 2.5 = 2$ |
    | P4 | $2 + 1 = 3$ | $\max(3,\ 4.5 + 1.5) = 6$ | $6 + 3.5 = 9.5$ | $6 - 3 = 3$ |

    From P2 on, link 2 is busy without a break, and each packet waits $1.5 - 0.5 = 1$ ms longer than the one before. The closed form agrees: $1 + 2 + 0.5 + 1.5 + 3(1.5) = 9.5$ ms.

    ![Space-time diagram. Three vertical lines S, R and D with time running down from 0 to 10 ms. Four thin slanted bands cross from S to R between 0 and 3 ms. Four thick slanted bands cross from R to D back to back, finishing at D at 5, 6.5, 8 and 9.5 ms. Orange bars at R show P2, P3 and P4 waiting 1, 2 and 3 ms](img/n02-timing.svg)
    *Example 4 as a space-time diagram. Each band is one packet: its top edge is the first bit and its bottom edge the last bit, so the band's height at a node is the transmission time there and its slant is the propagation delay. Orange: time spent in R's queue.*

    (c) One 18,000-bit packet: $18000 / (9 \times 10^6) = 2$ ms on link 1, $18000 / (3 \times 10^6) = 6$ ms on link 2.

    $$
    t = 2 + 1 + 6 + 2 = 11 \text{ ms}.
    $$

    R must receive all 18,000 bits before its first transmission (at $2 + 1 = 3$ ms). With four packets it needs only the first 4,500 bits, so it starts at $1.5$ ms, and link 2 works on P1 while link 1 is still carrying P2 to P4. The links run in parallel: the message arrives at $9.5$ ms instead of 11 ms.

    (d) $L/R_2 = 4500 / (18 \times 10^6) = 0.25$ ms. Now $s_{k-1} + 0.25 \le a_k$ every time, so $s_k = a_k$ and every queueing delay is 0. P4 reaches D at $3 + 0.25 + 2 = 5.25$ ms.

    (e) $\min(9, 3) = 3$ Mb/s, limited by link R–D. In (b) the growing queue shows the same thing: R receives a packet every 0.5 ms but can send one only every 1.5 ms.

    Check: P4 leaves R at $6 + 1.5 = 7.5$ ms. Link 2 was busy from 1.5 to 7.5 ms, which is $4 \times 1.5 = 6$ ms, exactly four transmissions with no gap. ✓

## Throughput

**Throughput** is the rate (bits per unit time) at which bits travel from sender to receiver (L01 p.43):

- **instantaneous**: the rate at a given moment;
- **average**: the rate over a longer period.

Picture each link as a pipe that carries fluid at its rate. For a server sending through a link of rate $R_s$ and then a link of rate $R_c$ (L01 p.44):

$$
\text{throughput} = \min(R_s, R_c) .
$$

```mermaid
flowchart LR
    S["server"] -->|"pipe of rate Rs"| RT["router"]
    RT -->|"pipe of rate Rc"| C["client"]
```

*The two-pipe picture of L01 p.44: fluid can't flow faster than the narrower pipe allows.*

The **bottleneck link** is the link on the path that limits the end-to-end throughput. Upgrading any other link changes nothing. For a path of several links, the throughput is the minimum of all the link rates (generalising L01 p.44).

**Shared links** (L01 p.45). When 10 connections share a backbone link of rate $R$ fairly, each gets $R/10$ of it, so each connection's throughput is

$$
\min\left(R_c,\ R_s,\ \frac{R}{10}\right) .
$$

In general (generalising L01 p.45), $n$ connections sharing $R$ fairly each get $\min(R_c, R_s, R/n)$. In practice the access links $R_c$ or $R_s$ are often the bottleneck.

**Example 5.** A server sends a large file to a client through one router. The server's link runs at 30 Mb/s and the client's link at 12 Mb/s. Ignore propagation, headers and other traffic.

(a) What is the end-to-end throughput, and which link is the bottleneck?

(b) The server's link is upgraded to 60 Mb/s. What is the throughput now?

(c) Instead, with the server's link back at 30 Mb/s, the client's link is upgraded to 50 Mb/s. Throughput and bottleneck?

(d) With the links of (c), eight such server–client pairs now also share one 160 Mb/s backbone link, fairly. What is each connection's throughput, and where is the bottleneck?

(e) In (d), roughly how long does a 40 MB file (1 MB $= 10^6$ bytes) take?

??? success "Solution"
    (a) $\min(30, 12) = 12$ Mb/s. The client link is the bottleneck.

    (b) $\min(60, 12) = 12$ Mb/s. Unchanged: the upgrade was not on the bottleneck.

    (c) $\min(30, 50) = 30$ Mb/s. The bottleneck has moved to the server link.

    (d) Each connection gets $160/8 = 20$ Mb/s of the backbone: $\min(50, 30, 20) = 20$ Mb/s. The shared backbone is now the bottleneck.

    (e) $40 \times 10^6 \times 8 = 320 \times 10^6$ bits at $20 \times 10^6$ b/s: $16$ s.

    Check: in every part, the answer equals the smallest rate on the path and never exceeds any single link's rate. ✓

## Protocol layers

A network has many pieces: hosts, routers, links of various media, applications, protocols, hardware and software (L01 p.46). **Layering** organises them. L01 pp.47–48 uses air travel: ticketing, baggage, gates, runway, airplane routing. Each layer implements a service through its own actions, and relies on the service of the layer below.

**Why layer** (L01 p.49):

- explicit structure lets you identify the pieces and how they relate (a reference model);
- modularity eases maintenance and updates: changing how one layer implements its service is invisible to the rest, as a new gate procedure does not affect the rest of air travel.

**The Internet protocol stack** has five layers (L01 p.50). The data-unit names come from L01 pp.51–55.

| Layer | Job | Protocols | Data unit |
|---|---|---|---|
| **Application** | support network applications | HTTP, IMAP, SMTP, DNS | message |
| **Transport** | process-to-process data transfer | TCP, UDP | segment |
| **Network** | route datagrams from source host to destination host | IP, routing protocols | datagram |
| **Link** | transfer data between neighbouring network elements | Ethernet, 802.11 (WiFi), PPP | frame |
| **Physical** | bits "on the wire" | — | bits |

**Which layer does a task?** Ask *between whom* the task works:

- between two **processes** (applications) on two hosts: transport; the application layer is the processes' own exchange (HTTP, DNS);
- between two **hosts**, across many routers: network;
- between two **neighbours** on one link: link;
- individual bits on a medium: physical.

Devices implement different parts of the stack (L01 p.56): hosts all five layers; a **router** network, link and physical; a link-layer **switch** only link and physical. So anything a router does to an IP datagram, such as forwarding it, is a network-layer task.

!!! exam "On the exam"
    Midterm 1 question 1(a) gave two tasks, one done at a destination host and one at a router, and asked which of the five layers is responsible for each.

## Encapsulation

On the way down at the source, each layer takes the unit from the layer above and adds its own **header** (L01 pp.51–55):

- the application produces a **message** $M$;
- transport adds $H_t$: **segment** $[H_t \mid M]$;
- network adds $H_n$: **datagram** $[H_n \mid H_t \mid M]$;
- link adds $H_l$: **frame** $[H_l \mid H_n \mid H_t \mid M]$.

Each header carries what that layer's protocol needs to provide its service. On the way up at the destination, each layer strips its header and passes the rest up. Like nested dolls (L01 p.54): message inside segment inside datagram inside frame.

```mermaid
flowchart LR
    subgraph S["source host"]
        direction TB
        sa["application: message M"] --> st["transport: segment Ht + M"]
        st --> sn["network: datagram Hn + Ht + M"]
        sn --> sl["link: frame Hl + Hn + Ht + M"]
        sl --> sp["physical: bits"]
    end
    subgraph W["switch"]
        direction BT
        wp["physical"] --> wl["link: reads Hl"]
    end
    subgraph R["router"]
        direction BT
        rp["physical: bits in and out"] --> rl["link: strips Hl,<br/>adds a new Hl going out"]
        rl --> rn["network: reads Hn, forwards"]
    end
    subgraph D["destination host"]
        direction BT
        dp["physical"] --> dl["link: strips Hl"]
        dl --> dn["network: strips Hn"]
        dn --> dt["transport: strips Ht"]
        dt --> da["application: M"]
    end
    S --> W
    W --> R
    R --> D
```

*The end-to-end view on L01 p.56, simplified. Each box is one device's stack, application at the top; arrows inside a box show the frame climbing up or down that stack. The router goes up to the network layer to read $H_n$, then comes back down, adding a new link header for the next link; the switch only goes up to the link layer.*

**Example 6.** An application passes a 1,200-byte message to TCP. Assume a 20-byte transport header, a 20-byte network header and 18 bytes of link-layer header (these sizes are given, not from the slides).

(a) Name the unit at each layer and give its size in bytes.

(b) What fraction of the frame is application data?

(c) What is the frame's transmission delay on a 10 Mb/s link?

(d) The frame passes through a router. Which headers does the router remove and add, and which does it leave alone?

??? success "Solution"
    (a) Message $M$: 1,200 bytes. Segment $[H_t \mid M]$: $1200 + 20 = 1220$ bytes. Datagram $[H_n \mid H_t \mid M]$: $1220 + 20 = 1240$ bytes. Frame $[H_l \mid H_n \mid H_t \mid M]$: $1240 + 18 = 1258$ bytes.

    (b) $1200 / 1258 \approx 0.954$: about 95% data, 5% headers.

    (c) $d_{\text{trans}} = L/R = (1258 \times 8) / 10^7 = 1.0064$ ms. Transmission counts every bit on the link, headers included.

    (d) The router removes $H_l$, reads $H_n$ to choose the output link, and adds a new link header for the next link. $H_t$ and $M$ pass through untouched: the router does not implement the transport or application layer (L01 p.56).

    Check: the three headers add $20 + 20 + 18 = 58$ bytes, and $1200 + 58 = 1258$. ✓

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"mcq","q":"In the Internet protocol stack, which layer moves a frame from a laptop to the WiFi access point it is associated with?","options":["Network","Transport","Link","Physical"],"answer":2,"why":"Moving a frame between neighbouring network elements over one link is the link layer's job; 802.11 (WiFi) is a link-layer protocol (L01 p.50)."},
  {"type":"mcq","q":"What is the unit \\([H_n \\mid H_t \\mid M]\\) called?","options":["A segment","A datagram","A frame","A message"],"answer":1,"why":"The network layer adds \\(H_n\\) to the transport-layer segment \\([H_t \\mid M]\\) to make a network-layer datagram (L01 p.52)."},
  {"type":"num","q":"How long does it take to transmit a 1,500-byte packet (1 byte = 8 bits) onto a 100 Mb/s link (1 Mb/s = \\(10^6\\) b/s)? Answer in ms.","answer":0.12,"unit":"ms","why":"\\(d_{\\text{trans}} = L/R = 12000 / 10^8\\) s \\(= 0.12\\) ms (L01 p.39)."},
  {"type":"num","q":"A link is 2,400 km long and signals travel at \\(2 \\times 10^8\\) m/s. What is its propagation delay, in ms?","answer":12,"unit":"ms","why":"\\(d_{\\text{prop}} = d/s = 2.4 \\times 10^6 / (2 \\times 10^8)\\) s \\(= 12\\) ms, whatever the packet length or link rate (L01 p.39)."},
  {"type":"num","q":"Three 10,000-bit packets leave a host back to back from t = 0 on a 10 Mb/s link (propagation 1 ms) to a store-and-forward router, whose output link runs at 5 Mb/s. The router serves packets in arrival order (FIFO), can receive while it sends, and has no processing delay. There is no other traffic and no loss; ignore headers; 1 Mb/s = \\(10^6\\) b/s. What is the third packet's queueing delay at the router, in ms?","answer":2,"unit":"ms","why":"Transmission: 1 ms on link 1, 2 ms on link 2. Last bits arrive at \\(a_k = k + 1\\): 2, 3, 4 ms. Starts: \\(s_1 = 2\\), \\(s_2 = \\max(3, 4) = 4\\), \\(s_3 = \\max(4, 6) = 6\\). Queueing \\(s_3 - a_3 = 2\\) ms (the method of MT1 solutions p.1)."},
  {"type":"num","q":"Packets of 8,000 bits arrive at a 10 Mb/s link (1 Mb/s = \\(10^6\\) b/s) at an average of 900 packets/s. What is the traffic intensity?","answer":0.72,"why":"\\(La/R = 8000 \\times 900 / 10^7 = 0.72\\): below 1, so the queue is stable (L01 p.42)."},
  {"type":"tf","q":"On a two-link path, upgrading the faster of the two links always raises the end-to-end throughput. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"Throughput is the minimum of the link rates, set by the bottleneck: with links of 12 and 3 Mb/s, raising the 12 to 24 leaves the throughput at 3 Mb/s (L01 p.44)."},
  {"type":"num","q":"Four connections share a 100 Mb/s backbone link fairly. Each server's access link runs at 20 Mb/s and each client's at 15 Mb/s. What is each connection's end-to-end throughput, in Mb/s?","answer":15,"unit":"Mb/s","why":"Each connection gets 100/4 = 25 Mb/s of the backbone, so its throughput is \\(\\min(R_c, R_s, R/4) = \\min(15, 20, 25) = 15\\) Mb/s: the client link is the bottleneck (generalising the R/10 of L01 p.45)."},
  {"type":"open","q":"A message crosses one store-and-forward router. Explain why splitting it into several packets can make the last bit arrive sooner than sending it as one packet.","model":"With store-and-forward the router must receive a whole packet before it can send any of it (L01 p.20). As one big packet, link 2 stays idle until every bit of the message has crossed link 1, so the two transmission times add in full. Split into packets, the router starts forwarding as soon as the first small packet is in, and link 2 carries early packets while link 1 is still carrying later ones: the links work in parallel. Only one small packet's transmission time on the faster link is not overlapped, so the total drops (L01 p.20, derived)."},
  {"type":"open","q":"Describe how the average queueing delay at a router's output link depends on the traffic intensity La/R, and what happens when La/R exceeds 1.","model":"La/R is the ratio of the bit arrival rate to the link's service rate (L01 p.42). Near 0 the average queueing delay is small. As La/R approaches 1 it grows steeply (L01 p.42); the reason, derived rather than on the slide, is that random arrivals bunch up and the link has little spare capacity to clear them. Above 1 more work arrives than the link can serve, so the queue grows without bound and the average delay is infinite; with a finite buffer, the buffer fills and packets are dropped (loss, L01 p.37)."}
]
</script>
