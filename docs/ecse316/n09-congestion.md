# N9. Congestion control

*Lecture 8 (L08), Transport layer, pp. 81–98*

Congestion happens when too many sources send too much data too fast for the network to handle. This page explains what congestion costs, the two ways to control it, and how a TCP sender does it: a congestion window, cwnd, that grows by slow start and additive increase and shrinks on every loss. Midterm 2 asked for cwnd round by round, then for ssthresh and cwnd after a triple-duplicate-ACK loss and, on another connection, after a timeout, and for the number of bytes a sender may still send. The loss signals TCP reacts to, timeouts and triple duplicate ACKs, are in [N8](n08-tcp.md#fast-retransmit).

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/n09-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/n09-concepts.html" title="N9 concept map" loading="lazy"></iframe>

## Congestion and flow control

Congestion, informally, is "too many sources sending too much data too fast for the network to handle" (L08 p.81). It shows up as:

- **long delays**, from queueing in router buffers;
- **packet loss**, from buffer overflow at routers.

It is **different from flow control** (L08 p.81):

| | Flow control ([N8](n08-tcp.md#flow-control)) | Congestion control |
|---|---|---|
| Problem | one sender too fast for **one receiver** | too many senders, sending too fast for **the network** |
| What overflows | the receiver's socket buffer | router buffers along the path |
| TCP's limit | rwnd, advertised by the receiver | cwnd, chosen by the sender |

## The costs of congestion

The slides build up the costs with three scenarios (L08 pp.82–91). Notation: $\lambda_{in}$ is the rate of original application data, $\lambda'_{in}$ the rate the transport layer offers to the network, including retransmissions ($\lambda'_{in} \ge \lambda_{in}$), and $\lambda_{out}$ the throughput delivered to the receiving application.

| Scenario | Set-up | What happens | Cost |
|---|---|---|---|
| 1 (p.82) | two flows, one router with **infinite** buffers, links of capacity $R$, no retransmissions | $\lambda_{out}$ rises with $\lambda_{in}$ up to $R/2$, the most each connection can get; delay grows without bound as $\lambda_{in} \to R/2$ | **large queueing delays** as the arrival rate nears capacity |
| 2, perfect knowledge (pp.83–84) | **finite** buffers; the sender sends only when a buffer is free | $\lambda_{out} = \lambda_{in}$ all the way to $R/2$ | none: the ideal |
| 2, known loss (pp.85–86) | packets dropped at full buffers; the sender resends only packets known to be lost | at $\lambda'_{in} = R/2$, some of what is sent is needed retransmissions, so $\lambda_{out} \lt R/2$ | **more work (retransmission) for a given throughput** |
| 2, un-needed duplicates (pp.87–88) | the sender can also time out prematurely, so two copies are sent and **both are delivered** | $\lambda_{out}$ falls further below $R/2$ | the link carries several copies of a packet, **lowering the maximum throughput** |
| 3 (pp.89–90) | four senders, multi-hop paths, timeout and retransmit | as one flow's $\lambda'_{in}$ grows, every packet of a competing flow arriving at a shared full queue is dropped, and that flow's throughput $\to 0$ | when a packet is dropped, **the upstream transmission capacity and buffering spent on it were wasted** |

The summary slide (L08 p.91): throughput can never exceed capacity; delay increases as capacity is approached; loss and retransmission decrease effective throughput; un-needed duplicates decrease it further; and upstream capacity and buffering are wasted on packets lost downstream. In scenario 3 the delivered throughput even **falls** as the offered load rises, so sending harder makes things worse (L08 p.90).

## Two approaches

The slides contrast two approaches (L08 pp.92–93):

| | End-to-end | Network-assisted |
|---|---|---|
| Feedback from the network | **none explicit** | routers give **direct feedback** to the sending or receiving hosts whose flows pass through the congested router |
| How congestion is detected | **inferred** from observed loss and delay | the routers' messages may indicate the congestion level or **explicitly set the sending rate** |
| Examples | **TCP's approach** | TCP ECN, ATM, DECbit |

The C and E bits of the TCP header ([N8](n08-tcp.md#the-tcp-segment)) carry the ECN feedback. The rest of this page is the end-to-end mechanism.

## AIMD

TCP's approach: senders increase their sending rate until packet loss (congestion) occurs, then decrease it on each loss event (L08 p.94):

- **Additive Increase:** raise the sending rate by **1 MSS every RTT** until loss is detected;
- **Multiplicative Decrease:** **cut the rate in half** at each loss event.

![cwnd in MSS against time in RTTs: straight ramps of slope one MSS per RTT, each ending in a vertical drop to half its peak, giving a sawtooth whose peaks vary between 16 and 21 MSS](img/n09-aimd.svg)
*The AIMD sawtooth, after L08 p.94, with made-up loss points. TCP keeps probing for bandwidth: it climbs until a loss, halves, and climbs again.*

The multiplicative decrease depends on how the loss was detected (L08 p.95):

- **triple duplicate ACK** ([N8](n08-tcp.md#fast-retransmit)): the rate is **cut in half** (**TCP Reno**);
- **timeout**: the rate is **cut to 1 MSS** (**TCP Tahoe**).

The reason for the difference (derived from L08 p.71): a triple duplicate ACK means later segments are still getting through, while a timeout suggests nothing is. Why AIMD? As a distributed, asynchronous algorithm it has been shown to optimise congested flow rates network-wide and to have desirable stability properties (L08 p.95).

## The congestion window and the sending rate

The sender keeps a **congestion window**, cwnd, and limits its transmission (L08 p.96):

$$
\text{LastByteSent} - \text{LastByteAcked} \le \text{cwnd}.
$$

The left side is the data in flight: sent but not yet ACKed. Roughly, TCP sends cwnd bytes, waits an RTT for the ACKs, then sends more, so

$$
\text{TCP rate} \approx \frac{\text{cwnd}}{\text{RTT}} \ \text{bytes/s}.
$$

TCP adjusts cwnd dynamically in response to observed congestion; that is TCP congestion control (L08 p.96).

!!! offslides "Not on the slides"
    **Usable window** (from MT2 solutions p.2). The sender must respect both limits at once: in-flight data $\le$ cwnd (L08 p.96) and in-flight data $\le$ rwnd (L08 p.76). So the new data it may send right now is

    $$
    \text{usable} = \min(\text{cwnd}, \text{rwnd}) - \text{bytes in flight}.
    $$

    Whichever of cwnd and rwnd is smaller is the **tighter constraint**: rwnd when the receiver is the bottleneck (flow control), cwnd when the network is (congestion control). Put both windows in the same unit, bytes or segments, before taking the minimum.

!!! exam "On the exam"
    Midterm 2 Q4(d) gave cwnd in segments, the MSS in bytes, an advertised rwnd in bytes and the bytes already in flight, and asked how many new payload bytes the sender could send at once, and which window was the binding one. Convert cwnd to bytes, take the smaller window, subtract what is in flight, and name the smaller window.

**Example 1.** A TCP sender uses an MSS of 1,460 bytes and has cwnd = 9 MSS. The receiver's last advertised rwnd is 16,000 bytes. Four full segments are in flight.

(a) How many new bytes may the sender send now? Which window is the tighter constraint?

(b) The receiving application falls behind and the next ACK advertises rwnd = 8,000 bytes; cwnd and the data in flight are unchanged. Repeat (a).

(c) The RTT is 40 ms. Estimate the sending rate with cwnd = 9 MSS, in bytes/s and in Mb/s (1 Mb = 10⁶ bits).

??? success "Solution"
    (a) cwnd = 9 × 1460 = 13,140 bytes; in flight = 4 × 1460 = 5,840 bytes. Usable = min(13140, 16000) − 5840 = **7,300 bytes**, exactly 5 more full segments. **cwnd** is the tighter constraint (MT2 solutions p.2).

    (b) Usable = min(13140, 8000) − 5840 = **2,160 bytes**: one full segment and 700 bytes more. Now **rwnd** is the tighter constraint.

    (c) Rate ≈ cwnd/RTT = 13140 / 0.040 = **328,500 bytes/s** = 328,500 × 8 = **2.628 Mb/s** (L08 p.96).

    Check: in (a), in flight plus usable equals the smaller window, 5840 + 7300 = 13140 = cwnd; in (b), 5840 + 2160 = 8000 = rwnd. ✓

## Slow start

When a connection begins, TCP increases the rate **exponentially until the first loss event** (L08 p.97):

- initially **cwnd = 1 MSS**;
- cwnd **doubles every RTT**;
- this is done by **incrementing cwnd by 1 MSS for every ACK received**: a round of $n$ segments returns $n$ ACKs and adds $n$, so $n$ becomes $2n$ (derived).

The initial rate is slow, but it ramps up exponentially fast.

```mermaid
sequenceDiagram
    participant A as Host A
    participant B as Host B
    Note left of A: cwnd = 1
    A->>B: segment 1
    B->>A: ACK
    Note left of A: cwnd = 2
    A->>B: segments 2 and 3
    B->>A: 2 ACKs
    Note left of A: cwnd = 4
    A->>B: segments 4 to 7
    B->>A: 4 ACKs
    Note left of A: cwnd = 8
```

*Slow start, after L08 p.97: one segment in the first RTT, two in the second, four in the third. Each ACK adds 1 MSS to cwnd.*

## From slow start to congestion avoidance

When should the exponential increase switch to linear? When cwnd gets to half of its value before the timeout (L08 p.98). TCP keeps that value in a variable, **ssthresh** (slow-start threshold): on a loss event, ssthresh is set to **half of cwnd just before the loss**. Below ssthresh TCP is in **slow start**; at or above it, cwnd grows by 1 MSS per RTT, the additive increase of AIMD, called **congestion avoidance**. The slide's plot (L08 p.98) has ssthresh = 8: cwnd goes 1, 2, 4, 8 and then grows by one per round until a loss.

### The textbook round model

Cwnd tables like Midterm 2's use a simplified model of TCP, which this page uses too (generalising L08 pp.96–98):

- cwnd and ssthresh are counted in **MSS** (full-sized segments);
- a **transmission round** is one RTT: the sender sends a full cwnd, and every segment is ACKed, **one ACK per segment**, before the next round starts;
- "cwnd in round $k$" means cwnd at the **start** of round $k$;
- in **slow start** (cwnd < ssthresh), cwnd doubles each round, but it stops at ssthresh: next = min(2·cwnd, ssthresh) (derived: the per-ACK increase of p.97 hands over to congestion avoidance once cwnd reaches ssthresh, p.98);
- the first **congestion-avoidance** round is the first one that starts with cwnd = ssthresh; from then on cwnd grows by 1 per round;
- the sender always has data, and rwnd never limits it unless stated.

### TCP Reno: fast recovery and timeouts

!!! offslides "Not on the slides"
    **Reno's response to a loss** (from MT2 solutions p.2). The slides give only "halve on triple duplicate ACK, cut to 1 MSS on timeout" (L08 p.95) and "ssthresh = half of cwnd before the loss" (L08 p.98). The midterm used the textbook rules, simplified to the round model:

    - **Triple duplicate ACK:** set **ssthresh = (segments in flight) / 2**, retransmit the missing segment (fast retransmit), and enter **fast recovery**. When the ACK for new data arrives, covering everything that was outstanding, fast recovery ends with **cwnd = ssthresh**, and TCP continues in **congestion avoidance**, +1 MSS per round.
    - **Timeout:** set **ssthresh = (segments in flight) / 2** and **cwnd = 1 MSS**, then **slow start** again until cwnd reaches the new ssthresh.

    When a full window is outstanding, segments in flight = cwnd, and ssthresh = cwnd/2 as on L08 p.98. The slides pair the cut to 1 MSS with **TCP Tahoe** (L08 p.95); the lower branch of the plot below is that response.

The plot below extends the slide's cwnd plot past the loss, with this page's own numbers: ssthresh starts at 16, and a loss is detected after round 9, when cwnd = 20.

![cwnd in MSS against transmission rounds 1 to 15: slow start 1, 2, 4, 8, 16 in rounds 1 to 5, then linear growth to 20 in round 9 where a loss is marked; the Reno branch drops to 10 in round 10 and then grows 11, 12, 13, 14, 15; the timeout or Tahoe branch drops to 1 and goes 1, 2, 4, 8, then 10 and 11; dashed lines mark ssthresh 16 before the loss and 10 after it](img/n09-cwnd-rounds.svg)
*cwnd per transmission round extended past a loss, in the style of L08 p.98 with new numbers. After a triple duplicate ACK, Reno resumes at the new ssthresh, 10; after a timeout (or in Tahoe), cwnd restarts at 1 and slow-starts up to 10.*

!!! exam "On the exam"
    Midterm 2 Q4 used the round model with textbook Reno. Part (a) asked for cwnd at the start of six rounds from cwnd = 1, given an initial ssthresh, and for the round where congestion avoidance begins. Part (b) put a triple-duplicate-ACK loss after the last round and asked for the new ssthresh and for cwnd once fast recovery is over. Part (c) gave a separate connection hit by a timeout and asked for ssthresh and cwnd just after it. The rule that made (b) and (c) work is ssthresh = half the segments in flight.

**Example 2.** A TCP Reno sender with fast recovery follows the round model above. Initially cwnd = 1 MSS and ssthresh = 16 MSS. No loss occurs before round 9's segments are sent; a loss among them is then detected, while all of round 9's segments are in flight.

(a) Give cwnd at the start of rounds 1 to 9, and the first congestion-avoidance round.

(b) The loss is detected by a triple duplicate ACK. Give the new ssthresh, cwnd when fast recovery ends, and cwnd for rounds 10 to 15. Take round 10 as the first round after fast recovery.

(c) Instead, the loss is detected by a timeout. Give the new ssthresh and cwnd, cwnd for rounds 10 to 15, and the round in which congestion avoidance resumes.

(d) Over rounds 10 to 15, how many more segments does the sender of (b) send than the sender of (c)? Ignore the time the timeout itself takes.

??? success "Solution"
    (a) Slow start doubles cwnd each round (L08 p.97) until it reaches ssthresh = 16; then it grows by 1 per round (L08 p.98):

    | Round | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
    |---|---|---|---|---|---|---|---|---|---|
    | cwnd (MSS) | 1 | 2 | 4 | 8 | 16 | 17 | 18 | 19 | 20 |

    The first congestion-avoidance round is **round 5**, the first to start with cwnd = ssthresh = 16.

    (b) In flight = 20 segments, so ssthresh = 20/2 = **10**, and fast recovery ends with cwnd = ssthresh = **10** (MT2 solutions p.2). Congestion avoidance then adds 1 per round:

    | Round | 10 | 11 | 12 | 13 | 14 | 15 |
    |---|---|---|---|---|---|---|
    | cwnd (MSS) | 10 | 11 | 12 | 13 | 14 | 15 |

    (c) ssthresh = 20/2 = **10** again, but cwnd = **1** (MT2 solutions p.2; L08 p.95). Slow start doubles to 8; doubling again would pass ssthresh, so cwnd stops at 10 (the round-model rule above), and congestion avoidance resumes in **round 14**:

    | Round | 10 | 11 | 12 | 13 | 14 | 15 |
    |---|---|---|---|---|---|---|
    | cwnd (MSS) | 1 | 2 | 4 | 8 | 10 | 11 |

    (d) Reno: 10 + 11 + 12 + 13 + 14 + 15 = 75 segments. Timeout: 1 + 2 + 4 + 8 + 10 + 11 = 36 segments. Reno sends **39 more**, which is why it halves on a triple duplicate ACK instead of starting again from 1.

    Check: these are exactly the two branches of the plot above; both reach the new ssthresh of 10, Reno at once in round 10 and the timeout branch in round 14. ✓

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"TCP's flow control and congestion control solve the same problem, so a TCP receiver with a very large buffer never needs the sender to slow down. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"Flow control stops one sender overwhelming one receiver, while congestion control handles too many senders sending too fast for the network (L08 p.81); a big receive buffer does nothing for full router buffers along the path."},
  {"type":"mcq","q":"In standard TCP congestion control, how does the sender learn that the network is congested?","options":["Routers send it explicit messages that set its sending rate","It infers congestion from observed loss and delay, without explicit feedback from the network","The receiver lowers rwnd whenever routers along the path are congested","It cannot know, so it sends at a fixed rate chosen when the connection opens"],"answer":1,"why":"TCP's approach is end-to-end: no explicit feedback from the network, with congestion inferred from observed loss and delay (L08 p.92). Explicit router feedback is network-assisted control, as in ECN, ATM and DECbit (L08 p.93)."},
  {"type":"num","q":"In the textbook round model (cwnd in MSS, one round per RTT, one ACK per segment), a connection starts with cwnd = 1 and ssthresh = 4, always has data, and sees no loss and no rwnd limit. What is cwnd at the start of round 6?","answer":7,"unit":"MSS","rtol":0,"atol":0.5,"why":"Slow start doubles cwnd each round (L08 p.97): 1, 2, 4 in rounds 1 to 3. cwnd has reached ssthresh, so it then grows by 1 per round (L08 p.98): 5, 6, 7 in rounds 4 to 6."},
  {"type":"num","q":"A TCP Reno sender with fast recovery has 24 segments in flight when the third duplicate ACK arrives. Using the textbook rule that ssthresh becomes half the segments in flight, what is cwnd, in MSS, when fast recovery ends?","answer":12,"unit":"MSS","rtol":0,"atol":0.5,"why":"ssthresh = 24/2 = 12, and when fast recovery ends cwnd = ssthresh = 12, after which congestion avoidance adds 1 per round (MT2 solutions p.2; the halving is on L08 p.95)."},
  {"type":"mcq","q":"A TCP Reno connection has cwnd = 14 MSS, with 14 segments in flight, when its retransmission timer expires. What are ssthresh and cwnd right after the timeout?","options":["ssthresh = 7, cwnd = 7","ssthresh = 14, cwnd = 1","ssthresh = 14, cwnd = 7","ssthresh = 7, cwnd = 1"],"answer":3,"why":"On a timeout, ssthresh = 14/2 = 7 and cwnd drops to 1 MSS, followed by slow start (MT2 solutions p.2; L08 p.95). ssthresh = 7, cwnd = 7 is the triple-duplicate-ACK response."},
  {"type":"num","q":"A sender has cwnd = 5 MSS with an MSS of 1,200 bytes. The advertised rwnd is 9,000 bytes, and 3,600 bytes are in flight. How many new bytes may it send right now?","answer":2400,"unit":"bytes","rtol":0,"atol":0.5,"why":"Usable = min(cwnd, rwnd) − in flight (MT2 solutions p.2) = min(6000, 9000) − 3600 = 2,400 bytes; cwnd is the tighter constraint (L08 p.96)."},
  {"type":"num","q":"A TCP sender has cwnd = 45,000 bytes and an RTT of 120 ms. Estimate its sending rate in Mb/s (1 Mb = 10^6 bits).","answer":3,"unit":"Mb/s","why":"Rate ≈ cwnd/RTT (L08 p.96) = 45000/0.120 = 375,000 bytes/s = 3 × 10^6 bits/s = 3 Mb/s."},
  {"type":"tf","q":"When a packet is dropped at the last router on a multi-hop path, only that router's resources are wasted. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"The transmission capacity and buffering every upstream link and router spent on the dropped packet were wasted too (L08 p.90)."},
  {"type":"open","q":"Using the slides' congestion scenarios, list the costs of congestion, and say which scenario shows each.","model":"Scenario 1 (infinite buffers): throughput per connection is at most R/2 and delay grows large as the arrival rate approaches capacity (L08 p.82). Scenario 2 (finite buffers, retransmissions): needed retransmissions mean more work for the same throughput, and premature timeouts send un-needed duplicates that are also delivered, so the link carries several copies and the maximum achievable throughput falls (L08 pp.86–88). Scenario 3 (multi-hop): when a packet is dropped, the upstream transmission capacity and buffering used for it are wasted, and a flow's throughput can fall towards 0 as competing load rises (L08 pp.89–90); see the summary on L08 p.91."},
  {"type":"open","q":"Explain AIMD, and how TCP Reno's response to a triple duplicate ACK differs from its response to a timeout.","model":"Additive increase: cwnd grows by 1 MSS per RTT until loss is detected; multiplicative decrease: the rate is cut in half at each loss event, giving the sawtooth that probes for bandwidth (L08 p.94). On a triple duplicate ACK, Reno halves: ssthresh = in-flight/2 and cwnd = ssthresh when fast recovery ends, then linear growth; on a timeout, ssthresh = in-flight/2 and cwnd = 1 MSS, then slow start up to ssthresh (L08 p.95; MT2 solutions p.2)."}
]
</script>
