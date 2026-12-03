# N7. Reliable data transfer: rdt, Go-Back-N and Selective Repeat

*Lecture 8 (L08), Transport layer, pp. 28–61*

This page builds reliable transfer over a channel that corrupts and loses packets, one fault at a time from rdt1.0 to rdt3.0, then measures how slow stop-and-wait is and fixes it with the pipelined protocols Go-Back-N and Selective Repeat. Midterm 2 tested rdt3.0's handling of a duplicate, a full GBN-against-SR comparison, and the SR window-size rule. The transport services and UDP are in [N6](n06-transport-udp.md).

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/n07-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/n07-concepts.html" title="N7 concept map" loading="lazy"></iframe>

## The problem and the notation

The application sees a **reliable channel** (the service abstraction). Underneath, the transport layer implements it over an **unreliable channel**, with a sender side and a receiver side of a reliable data transfer protocol (L08 pp.28–29). Its complexity depends on whether the channel can lose, corrupt or reorder data (L08 p.30).

The interfaces (L08 p.31):

| Call | Called by | Purpose |
|---|---|---|
| `rdt_send()` | the application, above | pass data to deliver to the receiver's upper layer |
| `udt_send()` | rdt, at either side | send a packet over the unreliable channel |
| `rdt_rcv()` | the channel | a packet has arrived at this side |
| `deliver_data()` | rdt, at the receiver | deliver data to the upper layer |

The slides develop the protocol for **one-way data transfer**, but control information (ACKs, NAKs) flows **both ways** (L08 p.32). Each side is a **finite state machine (FSM)**: the **event** causing a transition is written above a line and the **actions** below it; Λ means no action. The diagrams here write "event / action", with "data" for `rdt_send(data)`, "send pkt" for `udt_send` and "deliver" for `deliver_data`.

## rdt1.0: a reliable channel

With no bit errors and no loss, the sender just packetises and sends whatever it is given, and the receiver extracts and delivers whatever arrives; each side has one state (L08 p.33).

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

*rdt2.0 sender (top) and receiver (bottom; its one arc carries two self-loops), redrawn after L08 pp.35–36.*

The sender cannot know whether its packet arrived correctly unless the receiver tells it, which is why a protocol is needed at all (L08 p.36).

**The fatal flaw** (L08 p.37): if the **ACK or NAK itself is corrupted**, the sender doesn't know what happened. It can't just retransmit: if the garbled response was an ACK, the retransmission is a **duplicate** and the receiver would deliver it twice.

## rdt2.1: sequence numbers

The fix (L08 p.37):

- the sender **retransmits the current packet** if the ACK/NAK is corrupted;
- the sender adds a **sequence number** to each packet;
- the receiver **discards (does not deliver) a duplicate**.

```mermaid
stateDiagram-v2
    direction LR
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

- **Two sequence numbers (0 and 1) suffice.** Why (derived): a stop-and-wait sender never moves on until the current packet is ACKed, so only the current packet or the previous one can arrive, and one bit tells them apart.
- The sender must check for a corrupted ACK/NAK, and has **twice as many states**: each remembers whether 0 or 1 is expected.
- The receiver must check for a **duplicate**: its state says whether 0 or 1 is expected. It **cannot know** whether its last ACK/NAK arrived intact, so it re-ACKs a duplicate rather than staying silent.

## rdt2.2: a NAK-free protocol

rdt2.2 has the same function as rdt2.1 but uses **ACKs only** (L08 p.41):

- instead of a NAK, the receiver sends an **ACK for the last packet received OK**, so ACKs carry a **sequence number**;
- a **duplicate ACK** at the sender acts as a NAK: retransmit the current packet.

| Event (L08 p.42) | rdt2.1 | rdt2.2 |
|---|---|---|
| receiver, waiting for 0, gets a corrupted packet or a duplicate packet 1 | NAK or ACK | ACK1 in both cases (the last good packet) |
| receiver gets the good packet it expects | deliver, send ACK | deliver, send ACK with its number |
| sender, waiting for the ACK of pkt0, gets a NAK (2.1) or ACK1 (2.2) | resend pkt0 | resend pkt0 |

TCP uses this NAK-free approach (L08 p.41).

## rdt3.0: errors and loss

Now the channel can also **lose** data or ACKs (L08 p.43). Checksums, sequence numbers, ACKs and retransmissions are not enough: after a loss, nothing comes back to react to.

The approach (L08 p.44): the sender waits a "reasonable" time, set by a **countdown timer**, and **retransmits if no ACK arrives**. If the packet or ACK was only delayed, the retransmission is a duplicate, which the sequence numbers already handle; the receiver must say which packet it is ACKing. Its one-bit sequence number alternates 0, 1, 0, 1, which is why rdt3.0 it is also called alternating-bit stop-and-wait (the name Midterm 2 and KR §3.4.1 use; not on the slides).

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

Two differences from rdt2.2 matter (L08 p.46):

- **a wrong or corrupted ACK is ignored** (Λ); only the **timeout** triggers a resend;
- **an ACK arriving while waiting for data from above** (late or duplicate) is ignored.

The slides give no rdt3.0 receiver; in the scenarios of L08 p.48 it behaves like rdt2.2's: deliver a new packet and ACK it with its number; on a duplicate, don't deliver, but **send the ACK again**.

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

*rdt3.0 scenarios (a) to (d), after L08 pp.47–48. In (c) and (d) the receiver does not deliver the duplicate pkt1 but still sends ack1; in (d) the sender ignores the second ack1, as it now waits for ack0.*

!!! exam "On the exam"
    Midterm 2 Q1(b): an rdt3.0 receiver has delivered a packet whose ACK went missing, then gets the retransmitted copy. What does it send back, and what happens if it drops the copy silently? Don't deliver it again, but re-send the ACK for that number; with no ACK, the sender keeps timing out and resending the same packet instead of moving on.

**Example 1.** An rdt3.0 sender has four messages, m1 to m4, sent in packets with sequence numbers 0, 1, 0, 1. No packet is ever corrupted. The only mishap is that the ACK the receiver sends for the **first** copy of m2's packet is lost. The timeout is long enough that no timer expires except after that loss.

(a) List in order every packet and ACK that is sent, and what the receiver delivers.

(b) When the second copy of m2's packet arrives, which state is the receiver in, and what does it do? Why must it send something?

(c) How many data packets and how many ACKs are transmitted in total?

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

    (b) Having delivered m2, the receiver is in **"Wait for 0 from below"**. A good packet 1 is a **duplicate**: it does **not** deliver it but **sends ack1 again** (L08 p.42 self-loop; L08 p.48 (c)). Silent, it would leave the sender in "Wait for ACK1", resending pkt1 forever, and m3 would never be sent.

    (c) Data packets: m1, m2, m2 again, m3, m4, so **5**. ACKs: ack0, ack1 (lost), ack1, ack0, ack1, so **5**, one of which is lost.

    Check: the sender's numbers are 0, 1, 1, 0, 1: one repeat (the retransmission), otherwise alternating. ✓

## Performance: stop-and-wait against pipelining

The **sender utilisation** $U_{\text{sender}}$ is the fraction of time the sender is busy sending (L08 p.49). Stop-and-wait sends one $L$-bit packet in $L/R$; its last bit arrives half an RTT later and the ACK takes the other half, so the next packet starts at $t = \text{RTT} + L/R$ (L08 p.50). Hence (L08 p.51):

$$
U_{\text{sender}} = \frac{L/R}{\text{RTT} + L/R} .
$$

The slides' example (L08 pp.49–51): 1 Gb/s, 15 ms propagation delay and 8000-bit packets give $L/R = 8\ \mu$s, RTT = 30 ms and $U = 0.008/30.008 = 0.00027$. The protocol, not the link, limits performance.

**Pipelining** allows several **in-flight**, unACKed packets (L08 p.52), which needs more sequence numbers and buffering at the sender and/or receiver. With $N$ packets sent back to back in each round (L08 p.53 works $N = 3$, giving $U = 0.0024/30.008 = 0.00081$):

$$
U_{\text{sender}} = \frac{N \cdot L/R}{\text{RTT} + L/R} ,
$$

generalising L08 p.53. This holds while $N \cdot L/R \le \text{RTT} + L/R$; beyond that, $U = 1$ (derived). A target $U^*$ needs $N \ge U^* (\text{RTT} + L/R)/(L/R)$, rounded up (derived).

![Two space-time diagrams with time 0 to 8 ms going down. Left, stop-and-wait: one packet from 0 to 1 ms, its ACK back at 5 ms, the next packet from 5 to 6 ms; U = 1/5. Right, three pipelined packets from 0 to 3 ms, ACKs back at 5, 6 and 7 ms, sending resumes at 5 ms; U = 3/5](img/n07-stop-wait-pipeline.svg)
*Stop-and-wait against 3-packet pipelining, after L08 pp.50 and 53, with new numbers: $L/R = 1$ ms and a 2 ms one-way delay, so a round lasts RTT + L/R = 5 ms. Orange bars mark when the sender is busy: 1 ms in 5, against 3 ms in 5. Five packets per round would keep it busy all the time.*

**Example 2.** A sender and a receiver are joined by a 500 Mb/s link with a one-way propagation delay of 9 ms. Packets are 1500 bytes. Ignore ACK transmission time, processing and queueing, so RTT = 18 ms (1 Mb/s $= 10^6$ b/s).

(a) Find the transmission time $L/R$, the stop-and-wait utilisation, and the stop-and-wait throughput in kb/s.

(b) What is the smallest window $N$ that gives a utilisation of at least 0.8? What window keeps the sender busy all the time?

(c) The window from the 0.8 target is used by both GBN and SR (for SR, the sender and receiver windows are equal). What is the fewest number of sequence-number bits $k$ each protocol needs? Use the window rules at the end of this page.

??? success "Solution"
    (a) $L = 1500 \times 8 = 12\,000$ bits, so

    $$
    \frac{L}{R} = \frac{12\,000}{500 \times 10^6} = 24\ \mu\text{s}, \qquad
    U = \frac{0.024}{18 + 0.024} = \frac{0.024}{18.024} \approx 1.332 \times 10^{-3}
    $$

    (times in ms, L08 p.51). The throughput is one packet per round: $L/(\text{RTT} + L/R) = 12\,000/0.018024 \approx 665.8$ kb/s, which equals $U \cdot R$.

    (b) The round lasts $(\text{RTT} + L/R)/(L/R) = 18.024/0.024 = 751$ transmission times. For $U \ge 0.8$: $N \ge 0.8 \times 751 = 600.8$, so $N = 601$, which gives $U = 601/751 \approx 0.8003$. Full utilisation needs $N \ge 751$.

    (c) GBN needs $N \le 2^k - 1$: $2^9 - 1 = 511 < 601$ but $2^{10} - 1 = 1023 \ge 601$, so **$k = 10$**. SR needs $2W \le 2^k$, i.e. $2^k \ge 1202$: $2^{10} = 1024$ is too small and $2^{11} = 2048$ works, so **$k = 11$**.

    Check: with $N = 600$, $U = 600/751 \approx 0.7989 < 0.8$, so 601 is indeed the smallest window. ✓

## Go-Back-N

**Sender** (L08 p.54):

- a **window** of up to $N$ consecutive transmitted but unACKed packets;
- a **$k$-bit sequence number** in the packet header;
- **cumulative ACK**: ACK($n$) acknowledges **all packets up to and including** $n$; on receiving it, the window moves forward to begin at $n + 1$;
- **one timer**, for the oldest in-flight packet;
- **timeout($n$)**: retransmit packet $n$ **and all higher-numbered packets** in the window.

![Two rows of sequence-number boxes 0 to 15. In both, the window of size 6 runs from the send base at 4 to 9, and the next sequence number is 8. GBN row: 0 to 3 ACKed, 4 to 7 sent but not ACKed, 8 and 9 usable, 10 to 15 not usable. SR row: the same, except that 5 and 7 are ACKed inside the window](img/n07-windows.svg)
*Sender view of the sequence numbers, after L08 pp.54 and 58, with $N = 6$, send base 4 and next sequence number 8. In GBN, nothing from the base up is ACKed; in SR, packets inside the window can be (5 and 7 here), but the base waits at 4 until packet 4 is ACKed.*

**Receiver** (L08 p.55):

- it always sends an ACK for the correctly received packet with the **highest in-order** sequence number. This can produce **duplicate ACKs**;
- it needs to remember only **rcv_base**, the next sequence number it expects;
- an **out-of-order** packet may be discarded or buffered (an implementation decision), and the receiver **re-ACKs** the highest in-order packet. The run on L08 p.56, and this page, **discard** it.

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

*Selective Repeat in action with new numbers, after L08 p.59. Total data transmissions: 6 + 1 = 7. GBN's receiver threw away the good packets 2 and 3, to be resent; SR's buffered them.*

!!! exam "On the exam"
    Midterm 2 Q3 ran one short transfer with GBN and with SR, one data packet lost. Part (a) asked each receiver's ACK and action (deliver, buffer or discard) per out-of-order arrival; (b) each sender's window base and unACKed packets after the first ACKs; (c) what each sender resends on timeout and the total data transmissions; (d) what SR delivers when the missing packet arrives, and whether a proposed SR window suited the sequence-number range (last section): compare $2W$ with the count of sequence numbers, not the largest one.

**Example 3.** Six packets, 0 to 5, are sent with sequence numbers 0 to 15 (none reused), once with GBN (window $N = 5$, cumulative ACKs) and once with SR (both windows 5). In both runs:

- the sender starts by sending 0 to 4 back to back;
- the first copy of packet 2 is lost, and so is the ACK for packet 0's first arrival; nothing else is lost or corrupted;
- every surviving ACK for those first five copies arrives before any timer expires, and the sender sends as soon as its window allows;
- timers expire in sending order, and in SR packet 2's timer expires before any retransmission's ACK returns.

(a) For the first arrivals of packets 0, 1, 3 and 4, give the ACK each receiver sends and its action: deliver, buffer or discard.

(b) Once those ACKs are in, give each sender's window base (oldest unACKed packet), its unACKed packets, and any new packet it sends.

(c) When the timers expire, what does each sender resend, and how many data transmissions does each run need in total?

(d) In the SR run, what does the receiver deliver when the resent packet 2 arrives?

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
    **SR:** ack1, ack3 and ack4 mark those packets, but packet 0 is not yet ACKed, so the base stays at **0**. The window 0 to 4 is fully used, so **no new packet** is sent. UnACKed: **{0, 2}**.

    (c) **GBN:** the one timer belongs to the oldest unACKed packet, 2; on timeout the sender resends **2, 3, 4 and 5** (L08 p.54). Total: $6 + 4 = 10$.
    **SR:** packet 0's timer expires, then packet 2's; each resends **only its own packet** (L08 p.57). The receiver does not deliver the duplicate 0 again but re-sends ack0 (as in rdt3.0, L08 p.48); the base moves to 2 and packet 5 is sent for the first time. Total: $6 + 2 = 8$.

    (d) With 3 and 4 buffered, it **delivers 2, 3 and 4** in order and sends ack2. Packet 5 later arrives in order and is delivered.

    Check: at timeout GBN resends its whole outstanding window, {2, 3, 4, 5}, so 4 extra; SR resends only its unACKed packets, {0, 2}, so 2 extra. The lost ACK cost SR one retransmission but GBN none, thanks to cumulative ACKs. ✓

## Window size and sequence numbers

Sequence numbers are reused: with $k$ bits they run from 0 to $2^k - 1$ and wrap around (L08 pp.54, 60). If the window is too large, the receiver cannot tell a new packet from an old retransmission. The slides show this for SR with numbers 0 to 3 and a window of 3 (L08 pp.60–61). Here is the same dilemma with numbers **0 to 5** (modulo 6) and a window of **4**; in both runs, the receiver delivers 0 to 3 and moves its window to {4, 5, 0, 1}.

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

*The SR dilemma with new numbers, after L08 pp.60–61. The receiver sees the same arrivals in (a) and (b), a packet 0 after 0 to 3, so in (b) it accepts old data as new.*

The fix is to make the receiver's window and the numbers the sender might still resend **disjoint**: the receiver's window holds the next $W$ numbers, but if every ACK was lost, the sender may resend any of the previous $W$. Those $2W$ numbers must all differ.

!!! offslides "Not on the slides"
    **SR window rule** (source: MT2 solutions p.2). With sender and receiver windows of size $W$,

    $$
    2W \le \text{the number of sequence numbers},
    $$

    which with $k$-bit numbers is $2W \le 2^k$, i.e. $W \le 2^{k-1}$.

    Above, $2 \times 4 = 8 > 6$, so a window of 4 fails; with $W = 3$, the receiver's window after 0 to 2 is {3, 4, 5}, so a resent packet 0 is recognised as old and re-ACKed.

!!! offslides "Not on the slides"
    **GBN window rule** (derived from the $k$-bit sequence numbers of L08 p.54, by the reasoning of the SR dilemma on L08 pp.60–61; GBN is treated in KR 7e §3.4.3). The GBN receiver accepts only the **one** number it expects next, but the sender may resend any of the $N$ before it, so those $N + 1$ numbers must differ:

    $$
    N + 1 \le 2^k, \qquad\text{i.e.}\qquad N \le 2^k - 1 .
    $$

    With $N = 2^k$, the sender could send $0, \dots, 2^k - 1$, lose every ACK, and resend packet 0 just when the receiver expects a new packet 0.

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
  {"type":"open","q":"Explain why rdt2.1 and rdt3.0 can manage with just two sequence numbers, 0 and 1, while a pipelined protocol cannot.","model":"A stop-and-wait sender does not move on until the current packet is ACKed, so the receiver sees only the packet it expects or a retransmission of the previous one, and one bit tells them apart (L08 p.40; reasoning derived). A pipelined sender has many unACKed packets in flight, so the sequence-number range must grow (L08 p.52): new packets must be told apart from retransmissions of any of the last N, which needs N + 1 distinct numbers for GBN (derived from the k-bit numbers of L08 p.54) and 2W for SR (MT2 solutions p.2)."},
  {"type":"open","q":"Using the SR dilemma, explain why a Selective Repeat receiver can mistake an old packet for a new one when the window is too large, and state the rule that prevents it.","model":"After delivering a full window, the receiver moves its window to the next W numbers. If every ACK was lost, the sender times out and resends the first packet of the old window. With too few sequence numbers, that number also lies in the receiver's new window, and the arrival looks identical to a new packet, so old data is accepted as new (L08 pp.60–61). The receiver's window and the sender's W possible retransmissions must be disjoint, so 2W ≤ sequence-number space (MT2 solutions p.2)."}
]
</script>
