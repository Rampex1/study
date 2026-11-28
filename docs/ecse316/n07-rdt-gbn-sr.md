# N7. Reliable data transfer: rdt, Go-Back-N and Selective Repeat

*Lecture 8 (L08), Transport layer, pp. 28–61*

How do you deliver data reliably over a channel that corrupts and loses packets? This page builds the answer one fault at a time, from rdt1.0 to rdt3.0, using checksums, ACKs, sequence numbers and a timer. It then measures how slow stop-and-wait is, and fixes that with the two pipelined protocols, Go-Back-N and Selective Repeat. Midterm 2 tested rdt3.0's handling of a duplicate, a full GBN-against-SR comparison, and the SR window-size rule. The transport services and UDP are in [N6](n06-transport-udp.md).

## The problem and the notation

The application sees a **reliable channel** (the service abstraction). Underneath, the transport layer implements it over an **unreliable channel**, with a sender side and a receiver side of a reliable data transfer protocol (L08 pp.28–29). How complex that protocol must be depends strongly on what the channel can do: lose, corrupt or reorder data (L08 p.30).

The interfaces (L08 p.31):

| Call | Called by | Purpose |
|---|---|---|
| `rdt_send()` | the application, above | pass data to deliver to the receiver's upper layer |
| `udt_send()` | rdt, at either side | send a packet over the unreliable channel |
| `rdt_rcv()` | the channel | a packet has arrived at this side |
| `deliver_data()` | rdt, at the receiver | deliver data to the upper layer |

The slides develop the protocol for **one-way data transfer**, but control information (ACKs, NAKs) flows **both ways** (L08 p.32). Each side is a **finite state machine (FSM)**: on each transition, the **event** that causes it is written above a line and the **actions** taken below it; Λ means no action. The diagrams below write a transition as "event / action" and use plain words for the calls: "data" for `rdt_send(data)`, "send pkt" for `udt_send`, "deliver" for `deliver_data`.

## rdt1.0: a reliable channel

If the channel has no bit errors and loses no packets, the sender simply sends whatever it is given (one state: wait for data from above, then make a packet and send it), and the receiver simply extracts and delivers whatever arrives (L08 p.33). There is nothing to recover from.

## rdt2.0: bit errors, ACKs and NAKs

Now the channel may **flip bits** (L08 p.34). The sender adds a **checksum** to detect errors, and the receiver gives feedback:

- **ACK** (acknowledgement): the receiver says the packet arrived OK;
- **NAK** (negative acknowledgement): the receiver says the packet had errors, and the sender **retransmits** it.

This is **stop-and-wait**: the sender sends one packet, then waits for the receiver's response.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> WaitData
    state "Wait for call from above" as WaitData
    state "Wait for ACK or NAK" as WaitAck
    WaitData --> WaitAck : data / make pkt with checksum, send
    WaitAck --> WaitAck : NAK / resend pkt
    WaitAck --> WaitData : ACK / Λ
```

```mermaid
stateDiagram-v2
    direction LR
    [*] --> WaitBelow
    state "Wait for call from below" as WaitBelow
    WaitBelow --> WaitBelow : corrupt pkt / send NAK<br/>good pkt / deliver, send ACK
```

*rdt2.0 sender (top) and receiver (bottom), redrawn after L08 pp.35–36.*

The receiver's state (did my packet get there correctly?) is unknown to the sender unless it is communicated back, which is why a protocol is needed at all (L08 p.36).

**The fatal flaw** (L08 p.37). What if the **ACK or NAK itself is corrupted**? The sender doesn't know what happened at the receiver. It can't just retransmit, because if the garbled response was an ACK, the retransmission is a **duplicate** and the receiver would deliver the same data twice.

## rdt2.1: sequence numbers

The fix (L08 p.37):

- the sender **retransmits the current packet** if the ACK/NAK is corrupted;
- the sender adds a **sequence number** to each packet;
- the receiver **discards (does not deliver) a duplicate**.

```mermaid
stateDiagram-v2
    [*] --> W0
    state "Wait for call 0 from above" as W0
    state "Wait for ACK or NAK 0" as A0
    state "Wait for call 1 from above" as W1
    state "Wait for ACK or NAK 1" as A1
    W0 --> A0 : data / send pkt0
    A0 --> A0 : corrupt or NAK / resend pkt0
    A0 --> W1 : good ACK / Λ
    W1 --> A1 : data / send pkt1
    A1 --> A1 : corrupt or NAK / resend pkt1
    A1 --> W0 : good ACK / Λ
```

*rdt2.1 sender, redrawn after L08 p.38. "Good" means not corrupted.*

```mermaid
stateDiagram-v2
    direction LR
    [*] --> R0
    state "Wait for 0 from below" as R0
    state "Wait for 1 from below" as R1
    R0 --> R1 : good pkt0 / deliver, ACK
    R1 --> R0 : good pkt1 / deliver, ACK
    note left of R0
        stays here on:
        corrupt / send NAK
        good pkt1 (dup) / send ACK
    end note
    note right of R1
        stays here on:
        corrupt / send NAK
        good pkt0 (dup) / send ACK
    end note
```

*rdt2.1 receiver, redrawn after L08 p.39. The notes list each state's two self-loops: a corrupted packet gets a NAK, and an uncorrupted duplicate gets an ACK but is not delivered.*

Points to note (L08 p.40):

- **Two sequence numbers (0 and 1) suffice.** Why (derived): with stop-and-wait, the sender never moves to new data until the current packet is ACKed, so the only packets that can arrive are the current one and the one before it. One bit tells them apart.
- The sender must check whether the ACK/NAK is corrupted, and it has **twice as many states**: each state remembers whether the expected packet has sequence number 0 or 1.
- The receiver must check whether a packet is a **duplicate**: its state says whether 0 or 1 is expected. It **cannot know** whether its last ACK/NAK reached the sender intact, so it ACKs a duplicate again rather than staying silent.

## rdt2.2: a NAK-free protocol

rdt2.2 has the same function as rdt2.1 but uses **ACKs only** (L08 p.41):

- instead of a NAK, the receiver sends an **ACK for the last packet received OK**, so the ACK must carry the **sequence number** of the packet it acknowledges;
- a **duplicate ACK** at the sender means the same as a NAK: retransmit the current packet.

| Event (L08 p.42) | rdt2.1 | rdt2.2 |
|---|---|---|
| receiver, waiting for 0, gets a corrupted packet | send NAK | resend ACK1 (the last good packet) |
| receiver, waiting for 0, gets a good packet 1 (duplicate) | send ACK | resend ACK1 |
| receiver gets the good packet it expects | deliver, send ACK | deliver, send ACK with its number, e.g. ACK1 for packet 1 |
| sender, waiting for the ACK of pkt0, gets a corrupted response | resend pkt0 | resend pkt0 |
| sender, waiting for the ACK of pkt0, gets a NAK (2.1) or ACK1 (2.2) | resend pkt0 | resend pkt0 |

TCP uses this NAK-free approach (L08 p.41).

## rdt3.0: errors and loss

Now the channel can also **lose** packets, data or ACKs (L08 p.43). Checksums, sequence numbers, ACKs and retransmissions help, but they are not enough: if a packet is lost, nothing ever comes back to react to.

The approach (L08 p.44): the sender waits a "reasonable" amount of time for an ACK and **retransmits if none arrives**. It uses a **countdown timer** that interrupts after that time. If the packet or ACK was only delayed, not lost, the retransmission is a duplicate, but the sequence numbers already handle that. The receiver must say which packet it is ACKing. rdt3.0 is a stop-and-wait protocol whose one-bit sequence number alternates 0, 1, 0, 1, which is why it is also called alternating-bit stop-and-wait.

```mermaid
stateDiagram-v2
    [*] --> W0
    state "Wait for call 0 from above" as W0
    state "Wait for ACK0" as A0
    state "Wait for call 1 from above" as W1
    state "Wait for ACK1" as A1
    W0 --> A0 : data / send pkt0, start timer
    A0 --> A0 : timeout / resend pkt0, start timer<br/>corrupt or ACK1 / Λ
    A0 --> W1 : good ACK0 / stop timer
    W1 --> W1 : any ACK / Λ
    W1 --> A1 : data / send pkt1, start timer
    A1 --> A1 : timeout / resend pkt1, start timer<br/>corrupt or ACK0 / Λ
    A1 --> W0 : good ACK1 / stop timer
    W0 --> W0 : any ACK / Λ
```

*rdt3.0 sender, redrawn after L08 pp.45–46.*

Two differences from rdt2.2 matter for exam reasoning:

- **A wrong or corrupted ACK is ignored** (Λ), not answered with a retransmission. Only the **timeout** triggers a resend (L08 p.46).
- **An ACK that arrives while waiting for data from above** (a late or duplicate ACK) is ignored (L08 p.46).

The slides give no separate rdt3.0 receiver. Its behaviour in the scenarios of L08 p.48 is the rdt2.2 receiver's: deliver a new packet and ACK it with its number; on a duplicate, do not deliver, but **send the ACK again**.

### rdt3.0 in action

The four scenarios of L08 pp.47–48, redrawn. A cross on an arrow marks a lost message.

```mermaid
sequenceDiagram
    participant S as sender
    participant R as receiver
    Note over S,R: (a) no loss
    S->>R: pkt0
    R->>S: ack0
    S->>R: pkt1
    R->>S: ack1
    S->>R: pkt0
    R->>S: ack0
```

```mermaid
sequenceDiagram
    participant S as sender
    participant R as receiver
    Note over S,R: (b) packet loss
    S->>R: pkt0
    R->>S: ack0
    S-xR: pkt1 (lost)
    Note left of S: timeout: resend pkt1
    S->>R: pkt1
    R->>S: ack1
    S->>R: pkt0
    R->>S: ack0
```

```mermaid
sequenceDiagram
    participant S as sender
    participant R as receiver
    Note over S,R: (c) ACK loss
    S->>R: pkt0
    R->>S: ack0
    S->>R: pkt1
    R-xS: ack1 (lost)
    Note left of S: timeout: resend pkt1
    S->>R: pkt1
    Note right of R: duplicate: no delivery
    R->>S: ack1
    S->>R: pkt0
    R->>S: ack0
```

```mermaid
sequenceDiagram
    participant S as sender
    participant R as receiver
    Note over S,R: (d) premature timeout
    S->>R: pkt0
    R->>S: ack0
    S->>R: pkt1
    Note right of R: deliver, ack1 is slow
    Note left of S: timeout: resend pkt1
    S->>R: pkt1
    R->>S: ack1 (the slow one)
    Note left of S: send pkt0
    Note right of R: duplicate pkt1: ack1
    R->>S: ack1 (second)
    S->>R: pkt0
    Note left of S: second ack1: ignore
    R->>S: ack0
```

*rdt3.0 scenarios (a) to (d), after L08 pp.47–48. In (c) and (d), the receiver detects the duplicate pkt1, does not deliver it again, and still sends ack1. In (d), the sender ignores the second ack1 because it is now waiting for ack0.*

!!! exam "On the exam"
    Midterm 2 Q1(b) described an rdt3.0 receiver that had already delivered a packet whose ACK went missing, and that then got the sender's retransmitted copy. It asked what the receiver sends back, and what the sender ends up doing when the receiver drops the copy without answering. The answer has two parts: do not deliver it again but re-send the ACK for that sequence number; with no ACK, the sender keeps timing out and resending the same packet instead of moving on to new data.

**Example 1.** An rdt3.0 sender has four messages, m1 to m4, sent in packets with sequence numbers 0, 1, 0, 1. No packet is ever corrupted. The only mishap is that the ACK the receiver sends for the **first** copy of m2's packet is lost. The timeout is long enough that no timer expires except after that loss.

(a) List in order every packet and ACK that is sent, and what the receiver delivers.

(b) When the second copy of m2's packet arrives, which state is the receiver in, and what does it do? Why must it send something?

(c) How many data packets and how many ACKs are transmitted in total?

(d) Suppose instead that the ACK was only delayed: it reaches the sender just after the timer has expired and m2's packet has been resent. What does the sender do when this late ACK arrives? What does it do when the receiver's ACK for the duplicate arrives later?

??? success "Solution"
    (a) The sequence, which is scenario (c) of L08 p.48:

    | # | Sender | Receiver |
    |---|---|---|
    | 1 | send pkt0 (m1) | deliver m1, send ack0 |
    | 2 | get ack0, send pkt1 (m2) | deliver m2, send ack1, **lost** |
    | 3 | timeout, resend pkt1 (m2) | duplicate: no delivery, send ack1 |
    | 4 | get ack1, send pkt0 (m3) | deliver m3, send ack0 |
    | 5 | get ack0, send pkt1 (m4) | deliver m4, send ack1 |

    Each message is delivered exactly once.

    (b) After delivering m2, the receiver expects sequence number 0: it is in **"Wait for 0 from below"**. An uncorrupted packet with sequence number 1 is a **duplicate**, so it does **not** deliver it, but it **sends ack1 again** (L08 p.42 self-loop; L08 p.48 (c)). If it stayed silent, the sender, stuck in "Wait for ACK1", would time out and resend pkt1 over and over, and m3 would never be sent.

    (c) Data packets: m1, m2, m2 again, m3, m4, so **5**. ACKs: ack0, ack1 (lost), ack1, ack0, ack1, so **5**, one of which is lost.

    (d) The late ack1 arrives while the sender is in "Wait for ACK1": it is a good ACK1, so the sender **stops the timer**, moves on and sends m3 as pkt0. The receiver ACKs the duplicate pkt1 with ack1. When that second ack1 arrives, the sender is in "Wait for ACK0", where a corrupted response or ACK1 has the action Λ: it is **ignored** (L08 p.46; scenario (d) on p.48). There are still 5 data transmissions, and no message is delivered twice.

    Check: the sender's sequence numbers in (a) are 0, 1, 1, 0, 1. The repeat is the retransmission, and between new messages the numbers alternate. ✓

## Performance: stop-and-wait against pipelining

The **sender utilisation** $U_{\text{sender}}$ is the fraction of time the sender is busy sending (L08 p.49). Stop-and-wait sends one packet of $L$ bits at rate $R$, which takes $L/R$. The last bit reaches the receiver half an RTT later, and the ACK takes the other half back, so the next packet can start at $t = \text{RTT} + L/R$ (L08 p.50). Hence (L08 p.51):

$$
U_{\text{sender}} = \frac{L/R}{\text{RTT} + L/R} .
$$

The slides' example (L08 pp.49–51): a 1 Gb/s link, 15 ms propagation delay and an 8000-bit packet give $L/R = 8\ \mu$s, RTT = 30 ms and $U = 0.008/30.008 = 0.00027$. The protocol, not the link, limits the performance: rdt3.0's performance "stinks".

**Pipelining** lets the sender have several **in-flight**, not-yet-acknowledged packets (L08 p.52). This needs a larger range of sequence numbers, and buffering at the sender and/or receiver. With $N$ packets sent back to back in each round (L08 p.53 works $N = 3$, giving $U = 0.0024/30.008 = 0.00081$):

$$
U_{\text{sender}} = \frac{N \cdot L/R}{\text{RTT} + L/R} ,
$$

generalising L08 p.53. This holds while the $N$ packets fit into one round, $N \cdot L/R \le \text{RTT} + L/R$; beyond that, the sender is busy all the time and $U = 1$ (derived). So to reach a target utilisation $U^*$ you need $N \ge U^* (\text{RTT} + L/R)/(L/R)$, rounded up (derived).

![Two space-time diagrams with time 0 to 8 ms going down. Left, stop-and-wait: one packet from 0 to 1 ms, its ACK back at 5 ms, the next packet from 5 to 6 ms; U = 1/5. Right, three pipelined packets from 0 to 3 ms, ACKs back at 5, 6 and 7 ms, sending resumes at 5 ms; U = 3/5](img/n07-stop-wait-pipeline.svg)
*Stop-and-wait against 3-packet pipelining, after L08 pp.50 and 53, with new numbers: $L/R = 1$ ms and a 2 ms one-way delay, so RTT = 4 ms and a round lasts RTT + L/R = 5 ms. The orange bars mark when the sender is busy: 1 ms in 5 for stop-and-wait, 3 ms in 5 with pipelining. Five packets per round would keep the sender busy all the time.*

**Example 2.** A sender and a receiver are joined by a 500 Mb/s link with a one-way propagation delay of 9 ms. Packets are 1500 bytes. Ignore ACK transmission time, processing and queueing, so RTT = 18 ms (1 Mb/s $= 10^6$ b/s).

(a) Find the transmission time $L/R$, the stop-and-wait utilisation, and the stop-and-wait throughput in kb/s.

(b) The sender pipelines 25 packets per round. Find the utilisation and the throughput in Mb/s.

(c) What is the smallest window $N$ that gives a utilisation of at least 0.8? What window keeps the sender busy all the time?

(d) The window from the 0.8 target is used by both GBN and SR (for SR, the sender and receiver windows are equal). What is the fewest number of sequence-number bits $k$ each protocol needs? Use the window rules at the end of this page.

??? success "Solution"
    (a) $L = 1500 \times 8 = 12\,000$ bits, so

    $$
    \frac{L}{R} = \frac{12\,000}{500 \times 10^6} = 24\ \mu\text{s}, \qquad
    U = \frac{0.024}{18 + 0.024} = \frac{0.024}{18.024} \approx 1.332 \times 10^{-3}
    $$

    (times in ms, L08 p.51). The throughput is one packet per round: $L/(\text{RTT} + L/R) = 12\,000/0.018024 \approx 665.8$ kb/s, which equals $U \cdot R$.

    (b) $U = 25 \times 0.024/18.024 \approx 0.0333$, and the throughput is $25 \times 665.8 \approx 16.64$ Mb/s (generalising L08 p.53). Still only about 3% of the link.

    (c) The round lasts $(\text{RTT} + L/R)/(L/R) = 18.024/0.024 = 751$ transmission times. For $U \ge 0.8$: $N \ge 0.8 \times 751 = 600.8$, so $N = 601$, which gives $U = 601/751 \approx 0.8003$. Full utilisation needs $N \ge 751$.

    (d) GBN needs $N \le 2^k - 1$: $2^9 - 1 = 511 < 601$ but $2^{10} - 1 = 1023 \ge 601$, so **$k = 10$**. SR needs $2W \le 2^k$, i.e. $2^k \ge 1202$: $2^{10} = 1024$ is too small and $2^{11} = 2048$ works, so **$k = 11$**.

    Check: with $N = 600$, $U = 600/751 \approx 0.7989 < 0.8$, so 601 is indeed the smallest window. ✓

## Go-Back-N

**Sender** (L08 p.54):

- a **window** of up to $N$ consecutive transmitted but unACKed packets;
- a **$k$-bit sequence number** in the packet header;
- **cumulative ACK**: ACK($n$) acknowledges **all packets up to and including** $n$; on receiving it, the window moves forward to begin at $n + 1$;
- **one timer**, for the oldest in-flight packet;
- **timeout($n$)**: retransmit packet $n$ **and all higher-numbered packets** in the window.

![Two rows of sequence-number boxes 0 to 15. In both, the window of size 6 runs from the send base at 4 to 9, and the next sequence number is 8. GBN row: 0 to 3 ACKed, 4 to 7 sent but not ACKed, 8 and 9 usable, 10 to 15 not usable. SR row: the same, except that 5 and 7 are ACKed inside the window](img/n07-windows.svg)
*Sender view of the sequence numbers, after L08 pp.54 and 58, with $N = 6$, send base 4 and next sequence number 8. In GBN, everything below the base is ACKed and everything from the base up is not. In SR, individual packets inside the window can already be ACKed (5 and 7 here); the base waits at 4 until packet 4 itself is ACKed.*

**Receiver** (L08 p.55):

- it always sends an ACK for the correctly received packet with the **highest in-order** sequence number. This can produce **duplicate ACKs**;
- it needs to remember only **rcv_base**, the next sequence number it expects;
- an **out-of-order** packet may be discarded or buffered (an implementation decision), and the receiver **re-ACKs** the highest in-order packet. The protocol run in class, on L08 p.56, **discards** it, and so does this page.

The run below uses $N = 3$ and six packets, and the first copy of packet 1 is lost.

```mermaid
sequenceDiagram
    participant S as GBN sender, N = 3
    participant R as receiver
    S->>R: pkt0
    S-xR: pkt1 (lost)
    S->>R: pkt2
    Note right of R: pkt0: deliver, ack0
    R->>S: ack0
    Note right of R: pkt2: discard, ack0 again
    R->>S: ack0
    Note left of S: ack0: window 1-3, send pkt3
    S->>R: pkt3
    Note left of S: duplicate ack0: ignore
    Note right of R: pkt3: discard, ack0 again
    R->>S: ack0
    Note left of S: pkt1 timeout: resend 1, 2, 3
    S->>R: pkt1, pkt2, pkt3
    Note right of R: deliver 1, 2, 3 in turn
    R->>S: ack1, ack2, ack3
    Note left of S: window slides: send 4, then 5
```

*Go-Back-N in action with new numbers, after L08 p.56. Total data transmissions: 6 + 3 = 9.*

## Selective Repeat

**Selective Repeat** (L08 p.57):

- pipelining: multiple packets in flight;
- the **receiver individually ACKs every correctly received packet**, and **buffers** packets as needed so that it can deliver them in order to the upper layer;
- the sender keeps (conceptually) **a timer for each unACKed packet**; a timeout retransmits **only that one packet**;
- the sender keeps (conceptually) a window over $N$ consecutive sequence numbers, which limits the in-flight packets.

The same run with SR:

```mermaid
sequenceDiagram
    participant S as SR sender, N = 3
    participant R as receiver
    S->>R: pkt0
    S-xR: pkt1 (lost)
    S->>R: pkt2
    Note right of R: pkt0: deliver, ack0
    R->>S: ack0
    Note right of R: pkt2: buffer, ack2
    R->>S: ack2
    Note left of S: ack0: window 1-3, send pkt3
    S->>R: pkt3
    Note left of S: ack2: mark 2 as ACKed
    Note right of R: pkt3: buffer, ack3
    R->>S: ack3
    Note left of S: pkt1 timeout: resend pkt1 only
    S->>R: pkt1
    Note right of R: deliver 1, 2, 3, then ack1
    R->>S: ack1
    Note left of S: base jumps to 4: send 4, 5
```

*Selective Repeat in action with new numbers, after L08 p.59. Total data transmissions: 6 + 1 = 7.*

| Arrival at receiver | GBN: ACK sent | GBN: action | SR: ACK sent | SR: action |
|---|---|---|---|---|
| pkt0 | ack0 | deliver 0 | ack0 | deliver 0 |
| pkt2 | ack0 (duplicate) | discard | ack2 | buffer |
| pkt3 | ack0 (duplicate) | discard | ack3 | buffer |
| pkt1 (resent) | ack1 | deliver 1 | ack1 | deliver 1, 2, 3 |
| pkt2 (resent, GBN only) | ack2 | deliver 2 | | |
| pkt3 (resent, GBN only) | ack3 | deliver 3 | | |

*Receiver actions in the two runs above. GBN's receiver throws away good packets and the sender sends them again; SR's receiver keeps them.*

!!! exam "On the exam"
    Midterm 2 Q3 ran one short transfer twice, with GBN and with SR, with one data packet lost. Part (a) asked, for each protocol, which ACK the receiver sends and what it does with each out-of-order arrival (deliver, buffer or discard). Part (b) asked for each sender's window base and its unACKed packets once the first ACKs were in. Part (c) asked which packets each sender resends on the timeout and the total number of data transmissions. Part (d) asked what SR delivers when the missing packet finally arrives, and whether a given window size was allowed for the sequence-number range (the rule in the last section).

**Example 3.** A sender has six packets, numbered 0 to 5, and sequence numbers run from 0 to 15, so no number is reused. The transfer is run once with GBN (window $N = 5$) and once with SR (sender and receiver windows of 5). GBN ACKs are cumulative; SR ACKs acknowledge a single packet. In both runs:

- the sender starts by sending packets 0 to 4 back to back;
- the first copy of packet 2 is lost, and so is the ACK the receiver sends when packet 0 first arrives; nothing else is lost or corrupted;
- every surviving ACK caused by those first five copies reaches the sender before any timer expires, and the sender sends a packet as soon as its window allows it;
- timers expire in the order their packets were sent, and in the SR run packet 2's timer expires before the ACK of any retransmission gets back.

(a) For the first arrivals of packets 0, 1, 3 and 4, give the ACK each receiver sends and its action: deliver, buffer or discard.

(b) Once those ACKs have arrived, give each sender's window base (the oldest packet not yet acknowledged), its sent packets that are still unACKed, and any new packet it sends.

(c) When the timers expire, what does each sender send again, and how many data-packet transmissions does each run need in total?

(d) In the SR run, what does the receiver do when the resent packet 0 arrives? Why must it reply?

(e) In the SR run, what does the receiver deliver when the resent packet 2 arrives?

??? success "Solution"
    (a)

    | First arrival | GBN: ACK | GBN: action | SR: ACK | SR: action |
    |---|---|---|---|---|
    | pkt0 | ack0 (lost) | deliver | ack0 (lost) | deliver |
    | pkt1 | ack1 | deliver | ack1 | deliver |
    | pkt3 | ack1 | discard | ack3 | buffer |
    | pkt4 | ack1 | discard | ack4 | buffer |

    GBN re-ACKs the highest in-order packet, 1 (L08 p.55); SR ACKs each packet and buffers it (L08 p.57).

    (b) **GBN:** ack1 is cumulative, so it also covers packet 0, whose own ACK was lost. The base moves to **2**, the window becomes 2 to 6, and the sender **sends packet 5**. The two duplicate ack1s are ignored. UnACKed: **{2, 3, 4, 5}**.
    **SR:** ack1, ack3 and ack4 mark those packets, but packet 0 is never ACKed, so the base stays at **0**. The window 0 to 4 is fully used, so **no new packet** is sent. UnACKed: **{0, 2}**.

    (c) **GBN:** the single timer belongs to the oldest unACKed packet, 2. On timeout the sender resends **2, 3, 4 and 5** (L08 p.54). (The first copy of 5 arrived out of order and was discarded.) Total: $6 + 4 = 10$ transmissions.
    **SR:** packet 0's timer expires, then packet 2's; each resends **only its own packet** (L08 p.57). When ack0 returns, the base moves to 2 and packet 5 is sent for the first time. Total: $6 + 2 = 8$ transmissions.

    (d) Packet 0 is below rcv_base (which is 2): it was already delivered. The receiver **does not deliver it again but sends ack0**. Without that ACK, packet 0 would never be acknowledged, its timer would keep expiring, and the base would stay stuck at 0, so packet 5 could never be sent (derived; it is the rdt3.0 duplicate of L08 p.48 again).

    (e) Packets 3 and 4 are waiting in the buffer, so the receiver **delivers 2, 3 and 4** in order and sends ack2. Packet 5 then arrives in order and is delivered with ack5.

    Check: a discrete-event simulation of both protocols, with the timing above and with two other timer lengths, gives 10 and 8 transmissions and delivers 0 to 5 exactly once. The lost ACK cost SR one extra transmission but cost GBN nothing, thanks to cumulative ACKs. The lost packet cost GBN four retransmissions and SR one. ✓

## Window size and sequence numbers

Sequence numbers are reused: with $k$ bits they run from 0 to $2^k - 1$ and wrap around (L08 p.54). If the window is too large, the receiver cannot tell a new packet from an old retransmission. The slides show this for SR with sequence numbers 0 to 3 and a window of 3 (L08 pp.60–61). Here is the same dilemma with sequence numbers **0 to 5** (counting modulo 6) and a window of **4**. In both runs, packets 0 to 3 arrive, and the receiver delivers them and moves its window to {4, 5, 0, 1}.

```mermaid
sequenceDiagram
    participant S as sender, window 4
    participant R as receiver
    Note over S,R: (a) no problem
    S->>R: pkt0, pkt1, pkt2, pkt3
    Note right of R: deliver 0-3, window 4,5,0,1
    R->>S: ack0, ack1, ack2, ack3
    Note left of S: window 4,5,0,1
    S-xR: pkt4, pkt5 (both lost)
    S->>R: pkt0 (NEW data)
    Note right of R: accept 0: correct
```

```mermaid
sequenceDiagram
    participant S as sender, window 4
    participant R as receiver
    Note over S,R: (b) oops
    S->>R: pkt0, pkt1, pkt2, pkt3
    Note right of R: deliver 0-3, window 4,5,0,1
    R-xS: ack0, ack1, ack2, ack3 (all lost)
    Note left of S: pkt0 timeout
    S->>R: pkt0 (OLD data, resent)
    Note right of R: accept 0 as new: WRONG
```

*The SR dilemma with new numbers, after L08 pp.60–61. The receiver sees exactly the same arrivals in (a) and (b): a packet numbered 0 after 0 to 3. It can't see the sender, so in (b) it buffers old data as if it were new.*

The fix is to make the receiver's window and the set of numbers the sender might still resend **disjoint**. After the receiver delivers through some packet, its window holds the next $W$ numbers; but if every ACK was lost, the sender may still resend any of the previous $W$ numbers. Those $2W$ numbers must all be different.

!!! offslides "Not on the slides"
    **SR window rule** (source: MT2 solutions p.2). With sender and receiver windows of size $W$ and a sequence-number space of $2^k$ numbers,

    $$
    2W \le 2^k, \qquad\text{i.e.}\qquad W \le 2^{k-1} .
    $$

    In the example above, $2 \times 4 = 8 > 6$, so a window of 4 fails; with $W = 3$, the receiver's window after 0 to 2 is {3, 4, 5}, which does not contain 0, so a resent packet 0 is recognised as old and simply re-ACKed.

!!! offslides "Not on the slides"
    **GBN window rule** (derived from the $k$-bit sequence numbers of L08 p.54, by the reasoning of the SR dilemma on L08 pp.60–61; GBN is treated in KR 7e §3.4.3). The GBN receiver accepts only the **one** number it expects next, but the sender may still resend any of the $N$ numbers before it. Those $N + 1$ numbers must be distinct:

    $$
    N + 1 \le 2^k, \qquad\text{i.e.}\qquad N \le 2^k - 1 .
    $$

    With $N = 2^k$, the sender could send $0, \dots, 2^k - 1$, have every ACK lost, and resend packet 0, exactly when the receiver expects a new packet 0.

!!! exam "On the exam"
    Midterm 2 Q3(d) gave a sequence-number range and proposed equal sender and receiver windows for SR, and asked whether that size works, citing the inequality between the window and the sequence space. Compare $2W$ with the number of sequence numbers (not with the largest sequence number).

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"In rdt2.0, if an ACK or NAK arrives corrupted, the sender can safely just retransmit the current packet. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"rdt2.0 packets carry no sequence numbers, so if the garbled response was an ACK, the retransmission is a duplicate that the receiver cannot recognise and would deliver twice; that is rdt2.0's fatal flaw (L08 p.37)."},
  {"type":"mcq","q":"An rdt2.1 receiver is in the state \"Wait for 1 from below\" and receives an uncorrupted packet with sequence number 0. What does it do?","options":["Deliver the data, send an ACK and move to \"Wait for 0 from below\"","Send a NAK so that the sender resends packet 1","Send an ACK without delivering the data, and stay in \"Wait for 1 from below\"","Discard the packet silently and stay in the same state"],"answer":2,"why":"Packet 0 is a duplicate of the packet already delivered, so the receiver does not deliver it again but re-sends an ACK, because its earlier ACK may have been garbled (L08 pp.39–40)."},
  {"type":"mcq","q":"An rdt3.0 sender is in \"Wait for ACK0\" and receives an uncorrupted ACK1. What does it do?","options":["Retransmit pkt0 immediately, as a duplicate ACK means a NAK","Nothing: it keeps waiting, and only a timeout makes it resend pkt0","Stop the timer and move to \"Wait for call 1 from above\"","Send pkt1, since ACK1 acknowledges the next packet"],"answer":1,"why":"In rdt3.0 the transition for a corrupted response or isACK(rcvpkt,1) in \"Wait for ACK0\" has the action Λ; retransmission happens only on timeout (L08 p.46). Retransmitting at once is the rdt2.2 rule (L08 p.42)."},
  {"type":"num","q":"A stop-and-wait (rdt3.0) sender uses an 800 Mb/s link with an RTT of 30 ms and sends 9600-bit packets. Ignore ACK transmission time and processing. What is the sender utilisation (a fraction, not a percentage)?","answer":0.0003998,"why":"L/R = 9600/(800×10^6) = 12 μs, so U = (L/R)/(RTT + L/R) = 0.012/30.012 ≈ 0.0003998 (L08 p.51)."},
  {"type":"num","q":"For the same link (800 Mb/s, RTT 30 ms, 9600-bit packets, ACK transmission time ignored), what is the smallest number of pipelined packets per round that gives a utilisation of at least 0.5?","answer":1251,"unit":"packets","rtol":0,"atol":0.5,"why":"U = N(L/R)/(RTT + L/R), so N ≥ 0.5 × 30.012/0.012 = 1250.5, which rounds up to 1251 (generalising L08 p.53)."},
  {"type":"num","q":"Go-Back-N uses 4-bit sequence numbers. What is the largest sender window N that is safe?","answer":15,"unit":"packets","rtol":0,"atol":0.5,"why":"The receiver's expected number and the N numbers the sender might resend must be distinct, so N + 1 ≤ 2^k and N ≤ 2^4 − 1 = 15 (derived from the k-bit sequence numbers of L08 p.54 and the dilemma of L08 p.60)."},
  {"type":"num","q":"Selective Repeat uses 5-bit sequence numbers, with equal sender and receiver windows W. What is the largest safe W?","answer":16,"unit":"packets","rtol":0,"atol":0.5,"why":"SR needs 2W ≤ sequence space (MT2 solutions p.2): 2W ≤ 2^5 = 32, so W ≤ 16."},
  {"type":"tf","q":"When a Go-Back-N sender's timer expires, it retransmits only the oldest unacknowledged packet. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"On timeout(n), GBN retransmits packet n and all higher-numbered packets in the window; resending only the timed-out packet is Selective Repeat's behaviour (L08 pp.54, 57)."},
  {"type":"open","q":"Explain why rdt2.1 and rdt3.0 can manage with just two sequence numbers, 0 and 1, while a pipelined protocol cannot.","model":"With stop-and-wait, the sender does not move on until the current packet is ACKed, so the receiver can only see the packet it expects or a retransmission of the previous one; one bit tells those apart, and the receiver's state records which number it expects (L08 p.40; reasoning derived). A pipelined sender has many unACKed packets in flight, so the range of sequence numbers must grow (L08 p.52): the receiver must tell new packets from retransmissions of any of the last N, which needs N + 1 distinct numbers for GBN and 2W for SR (MT2 solutions p.2)."},
  {"type":"open","q":"Using the SR dilemma, explain why a Selective Repeat receiver can mistake an old packet for a new one when the window is too large, and state the rule that prevents it.","model":"After delivering a full window, the receiver moves its window forward to the next W numbers. If every ACK was lost, the sender times out and resends the first packet of the old window. With too few sequence numbers, that number also lies in the receiver's new window, and since the receiver cannot see the sender side, the arrival looks identical to a genuinely new packet with that number, so it accepts old data as new (L08 pp.60–61). The receiver's window and the sender's W possible retransmissions must be disjoint, so 2W ≤ sequence-number space (MT2 solutions p.2)."}
]
</script>
