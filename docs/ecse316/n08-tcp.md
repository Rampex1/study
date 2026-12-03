# N8. TCP: segments, sequence numbers, timeouts and connections

*Lecture 8 (L08), Transport layer, pp. 62–80*

TCP is the Internet's reliable transport protocol. It takes the ideas of [N7](n07-rdt-gbn-sr.md), sequence numbers, cumulative ACKs, a timer and pipelining, and applies them to a stream of **bytes**. This page covers the segment format, how sequence and ACK numbers count bytes, how TCP sets its timeout, its retransmission rules (including fast retransmit), flow control, and opening and closing a connection. Midterm 1 asked about TCP's byte stream and Midterm 2 asked for an ACK number. Congestion control, the other half of TCP's sender, is [N9](n09-congestion.md).

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/n08-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/n08-concepts.html" title="N8 concept map" loading="lazy"></iframe>

## TCP at a glance

The overview slide (L08 p.62) lists TCP's properties:

- **point-to-point:** one sender, one receiver;
- **reliable, in-order byte stream**, with **no "message boundaries"**;
- **full duplex:** data flows in both directions in the same connection;
- **MSS**, the maximum segment size, caps the data in one segment;
- **cumulative ACKs**, as in Go-Back-N ([N7](n07-rdt-gbn-sr.md#go-back-n));
- **pipelining:** congestion control and flow control set the window size;
- **connection-oriented:** a handshake initialises the state of sender and receiver before any data moves;
- **flow controlled:** the sender will not overwhelm the receiver.

**No message boundaries.** The application writes bytes into the socket, and TCP numbers and delivers *bytes*, not the application's writes. Two writes of 20 and 50 bytes may reach the receiving application as one read of 70 bytes, or as reads of 45 and 25. TCP guarantees the bytes and their order, nothing about how they are grouped. An application that needs records must mark them itself, for example with a length field or a delimiter (derived).

!!! exam "On the exam"
    Midterm 1 Q1(b) had an application make two writes of different lengths on one TCP connection, and asked whether the receiver's reads were sure to return the same two pieces. They are not: TCP gives a byte stream and keeps no trace of where one write ended and the next began. A yes/no and one sentence naming the byte stream earned the marks.

## The TCP segment

![TCP segment format: a 32-bit-wide box with rows for source and destination port, sequence number, acknowledgement number, then header length, unused bits, flags C E U A P R S F and receive window, then checksum and urgent data pointer, then options and application data; the first five rows are bracketed as a 20-byte header](img/n08-tcp-header.svg)
*TCP segment format, redrawn after L08 p.63, with field widths from RFC 793 (listed on L08 p.62). Field widths in bits are in brackets; the 20-byte figure is derived from the five fixed 32-bit rows.*

| Field | Bits | Purpose (L08 p.63) |
|---|---|---|
| source port, dest. port | 16 each | demultiplexing with the 4-tuple ([N6](n06-transport-udp.md#connection-oriented-demultiplexing-tcp)) |
| sequence number | 32 | counts **bytes** of data in the byte stream, not segments |
| acknowledgement number | 32 | the sequence number of the **next byte expected**; valid when the A bit is set |
| head len | 4 | length of the TCP header (it varies with the options) |
| C, E | 1 each | congestion notification (network-assisted congestion control, [N9](n09-congestion.md#two-approaches)) |
| A | 1 | "this segment carries an ACK" |
| R, S, F | 1 each | RST, SYN, FIN: connection management (below) |
| U, P | 1 each | urgent and push (names from RFC 793); greyed out on the slide |
| receive window | 16 | flow control: the number of bytes the receiver is willing to accept |
| checksum | 16 | the Internet checksum, as in UDP ([N6](n06-transport-udp.md#the-internet-checksum)) |
| options | variable | TCP options |
| data | variable | the bytes the application wrote into the socket |

With no options the header is five 32-bit rows, $5 \times 4 = 20$ bytes (derived), against UDP's 8.

## Sequence numbers and ACKs

Both definitions count bytes (L08 p.64):

- **Sequence number:** the byte-stream "number" of the **first byte** in the segment's data.
- **Acknowledgement number:** the sequence number of the **next byte expected** from the other side. The ACK is **cumulative**: ACK $= n$ says every byte before $n$ has arrived.

Two consequences (derived from these definitions):

$$
\text{next Seq} = \text{Seq} + \text{payload bytes}, \qquad \text{ACK for an in-order segment} = \text{Seq} + \text{payload bytes}.
$$

What a receiver does with **out-of-order** segments is not fixed: the TCP specification leaves it to the implementor (L08 p.64). Either way, it keeps sending the ACK number of the first missing byte, because that is the next byte it expects.

Because TCP is full duplex, each direction has its own byte numbering, and a segment carrying data one way can also carry the ACK for the other way. The slide's "simple telnet scenario" (L08 p.65) shows this: one host sends a typed character, the other ACKs it and echoes it back in the same segment, and the first host ACKs the echo.

```mermaid
sequenceDiagram
    participant A as Host A
    participant B as Host B
    Note left of A: user types 'K'
    A->>B: Seq=1730, ACK=640, data='K'
    Note right of B: ACKs 'K', echoes it
    B->>A: Seq=640, ACK=1731, data='K'
    Note left of A: ACKs the echo
    A->>B: Seq=1731, ACK=641
```

*Telnet-style echo with new numbers, after L08 p.65. Each 1-byte segment moves its sender's sequence number on by 1, and each ACK names the next byte expected from the other side. The last segment carries no data, so it only acknowledges.*

!!! exam "On the exam"
    Midterm 2 Q1(c) gave a receiver that already held an unbroken run of bytes and then accepted the next in-order segment, which had no SYN or FIN flag, and asked for the ACK number it returns and what that number means. The answer is the segment's sequence number plus its payload length: the number of the next byte the receiver expects, which also says that every earlier byte has arrived.

**Example 1.** Host A's application writes 2,400 bytes into a TCP connection to host B. The byte numbering in this direction starts so that the first data byte is numbered 8,301. The MSS is 600 bytes and A sends full segments. B sends one ACK per segment it receives, and it buffers out-of-order segments.

(a) Give the sequence number of each segment A sends.

(b) Nothing is lost. Give the ACK number B sends after each segment.

(c) Instead, the second segment is lost and the others arrive. Give B's ACKs for the three segments that arrive, and the ACK after the retransmitted second segment arrives.

(d) After everything has arrived, B replies with 250 bytes of its own, whose first byte is numbered 77,001 in the B-to-A direction. Give the Seq and ACK fields of B's segment, and the ACK number A then returns.

??? success "Solution"
    (a) Four segments of 600 bytes. Each starts where the last ended (L08 p.64): Seq = **8301, 8901, 9501, 10101**.

    (b) Each ACK is Seq + 600, the next byte expected: **8901, 9501, 10101, 10701**.

    (c) Segment 1 arrives: ACK **8901**. Segments 3 and 4 arrive out of order; byte 8901 is still missing, so B repeats ACK **8901** twice (cumulative ACK, L08 p.64). When the retransmitted segment 2 (Seq = 8901) arrives, B holds bytes 8301 to 10700 in order and sends ACK **10701**.

    (d) B's segment: **Seq = 77001**, **ACK = 10701**; the ACK rides on B's data segment, as the echo does on L08 p.65. A then ACKs **77001 + 250 = 77251**.

    Check: 2,400 bytes starting at 8,301 end at byte $8301 + 2400 - 1 = 10700$, so the final ACK, the next byte expected, is 10701. ✓

## Round-trip time and the timeout

TCP retransmits a segment when its timer expires. How long should the timeout be (L08 p.66)?

- **longer than the RTT**, but the RTT varies;
- **too short:** premature timeouts and unnecessary retransmissions;
- **too long:** slow reaction to a lost segment.

TCP measures **SampleRTT**, the time from sending a segment until its ACK arrives, and **ignores retransmitted segments** when it measures, since their ACK could belong to either copy (L08 p.66). SampleRTT jumps around, so TCP smooths it with an **exponentially weighted moving average (EWMA)** (L08 p.67):

$$
\text{EstimatedRTT} = (1-\alpha)\,\text{EstimatedRTT} + \alpha\,\text{SampleRTT}, \qquad \alpha = 0.125 \text{ (typical)}.
$$

The influence of a past sample decreases exponentially fast. The timeout adds a **safety margin** that grows when the RTT varies a lot (L08 p.68):

$$
\text{DevRTT} = (1-\beta)\,\text{DevRTT} + \beta\,\lvert \text{SampleRTT} - \text{EstimatedRTT} \rvert, \qquad \beta = 0.25 \text{ (typical)},
$$

$$
\text{TimeoutInterval} = \text{EstimatedRTT} + 4\,\text{DevRTT}.
$$

The slides don't say which estimate DevRTT uses; this page updates EstimatedRTT first and uses the new value. Follow the order a question states.

![SampleRTT for 60 samples fluctuating around 120 ms with a few spikes up to about 200 ms, the smoother EstimatedRTT curve staying between about 115 and 145 ms, and the TimeoutInterval curve above it, jumping up after each spike and decaying afterwards](img/n08-rtt-ewma.svg)
*SampleRTT, EstimatedRTT and TimeoutInterval for a made-up series, with α = 0.125 and β = 0.25, in the style of L08 p.67. EstimatedRTT barely moves on a single spike; the timeout reacts more because DevRTT jumps.*

**Example 2.** A TCP sender has EstimatedRTT = 120 ms and DevRTT = 10 ms. It then measures three SampleRTTs in turn: 136 ms, 104 ms and 152 ms. Use α = 0.125 and β = 0.25. Update EstimatedRTT first, then DevRTT with the new estimate.

(a) Update EstimatedRTT and DevRTT after each sample.

(b) Give the TimeoutInterval after each sample.

(c) A fourth segment is retransmitted after a timeout, and an ACK arrives 300 ms after the first copy was sent. Should 300 ms be used as a SampleRTT?

??? success "Solution"
    (a) and (b), with the formulas of L08 pp.67–68:

    | Sample (ms) | EstimatedRTT (ms) | $\lvert$Sample − Est$\rvert$ | DevRTT (ms) | TimeoutInterval (ms) |
    |---|---|---|---|---|
    | 136 | $0.875(120) + 0.125(136) = 122$ | 14 | $0.75(10) + 0.25(14) = 11$ | $122 + 44 = 166$ |
    | 104 | $0.875(122) + 0.125(104) = 119.75$ | 15.75 | $0.75(11) + 0.25(15.75) = 12.1875$ | $119.75 + 48.75 = 168.5$ |
    | 152 | $0.875(119.75) + 0.125(152) = 123.78$ | 28.22 | $0.75(12.1875) + 0.25(28.22) = 16.20$ | $123.78 + 64.78 = 188.56$ |

    So after three samples, EstimatedRTT ≈ **123.8 ms**, DevRTT ≈ **16.2 ms** and TimeoutInterval ≈ **188.6 ms**.

    (c) **No.** The ACK may answer either the original or the retransmission, so the measurement is ambiguous; SampleRTT ignores retransmissions (L08 p.66).

    Check: the 104 ms sample pulled EstimatedRTT *down*, yet the timeout went *up* (166 → 168.5 ms), because the sample was far from the estimate and DevRTT grew. That is the safety margin of L08 p.68 at work. ✓

## Retransmission scenarios

TCP's sender keeps **SendBase**, the oldest byte not yet ACKed, and the timeout in the scenarios runs for the oldest unACKed segment. A cumulative ACK of $n$ moves SendBase to $n$ (L08 p.69). The slides' three scenarios (L08 pp.69–70), redrawn with new numbers; a cross marks a lost message.

```mermaid
sequenceDiagram
    participant A as Host A
    participant B as Host B
    Note over A,B: (a) lost ACK
    A->>B: Seq=500, 40 bytes
    B-xA: ACK=540 (lost)
    Note left of A: timeout: resend
    A->>B: Seq=500, 40 bytes
    Note right of B: already has 500 to 539
    B->>A: ACK=540
```

```mermaid
sequenceDiagram
    participant A as Host A
    participant B as Host B
    Note over A,B: (b) premature timeout
    Note left of A: SendBase=500
    A->>B: Seq=500, 40 bytes
    A->>B: Seq=540, 60 bytes
    Note right of B: sends ACK=540, ACK=600
    Note left of A: ACKs slow: timeout
    A->>B: Seq=500, 40 bytes
    B->>A: ACK=540 (slow one)
    Note left of A: SendBase=540
    B->>A: ACK=600 (slow one)
    Note left of A: SendBase=600
    B->>A: ACK=600 (cumulative)
    Note left of A: SendBase stays 600
```

```mermaid
sequenceDiagram
    participant A as Host A
    participant B as Host B
    Note over A,B: (c) cumulative ACK
    A->>B: Seq=500, 40 bytes
    A->>B: Seq=540, 60 bytes
    B-xA: ACK=540 (lost)
    B->>A: ACK=600
    Note left of A: 600 covers 500 to 599
    A->>B: Seq=600, 30 bytes
```

*TCP retransmission scenarios, after L08 pp.69–70. (a) The ACK is lost, the timer expires and the segment is resent; B ACKs it again. (b) The ACKs are only late: A resends needlessly, and B answers the duplicate with a cumulative ACK for everything it holds. (c) A later cumulative ACK arrives before the timeout and covers the lost one, so nothing is resent.*

Scenario (b) shows why only the **oldest** segment is resent: the slow ACKs then cover both segments, so the second one never needs a retransmission. In (b), B's duplicate-triggered ACK says 600, not 540, because the ACK names the next byte B expects, whatever segment triggered it.

## Fast retransmit

A timeout can be long, so TCP also uses duplicate ACKs as a loss signal (L08 p.71). If the sender receives **3 additional ACKs for the same data** ("triple duplicate ACKs"), it **resends the unACKed segment with the smallest sequence number** without waiting for the timeout. Three duplicates mean three segments arrived after a gap, so the segment at the gap is likely lost.

```mermaid
sequenceDiagram
    participant A as Host A
    participant B as Host B
    A->>B: Seq=1000, 100 bytes
    A-xB: Seq=1100, 100 bytes (lost)
    A->>B: Seq=1200, 100 bytes
    A->>B: Seq=1300, 100 bytes
    A->>B: Seq=1400, 100 bytes
    B->>A: ACK=1100
    B->>A: ACK=1100 (duplicate 1)
    B->>A: ACK=1100 (duplicate 2)
    B->>A: ACK=1100 (duplicate 3)
    Note left of A: 3 dup ACKs: resend now
    A->>B: Seq=1100, 100 bytes
    B->>A: ACK=1500
```

*Fast retransmit with new numbers, after L08 p.71. The first ACK=1100 answers the segment at 1000; the three after it are the duplicates. The final ACK=1500 assumes B buffered the segments at 1200 to 1400.*

The same three-duplicate event is also a congestion signal: TCP Reno halves its window on it rather than restarting from one segment ([N9](n09-congestion.md#tcp-reno-fast-recovery-and-timeouts)).

**Example 3.** Host A sends five 200-byte segments back to back, with sequence numbers 3000, 3200, 3400, 3600 and 3800. The segment at 3200 is lost; the others arrive. B sends one ACK per segment and buffers out-of-order data. The timeout is long.

(a) List B's ACK numbers in order, and say which of them are duplicates.

(b) When does A retransmit, and which segment does it resend?

(c) What does B send when the retransmission arrives?

(d) Suppose A had sent only the first four segments (3000 to 3600), with the same loss. Would fast retransmit happen?

(e) In a separate run, A sends only the segments at 3000 and 3200, with SendBase = 3000, and both arrive. B's ACK for the first is lost, and its ACK for the second is delayed until after A's timer expires. What does A resend, what does B answer, and how does SendBase move?

??? success "Solution"
    (a) The segment at 3000 gives ACK **3200**. The segments at 3400, 3600 and 3800 each find byte 3200 still missing, so each gives ACK **3200** again (L08 p.64). The ACKs are 3200, 3200, 3200, 3200: the first is a normal ACK and the last three are **duplicates**.

    (b) On the **third duplicate** (the fourth ACK of 3200), A resends the unACKed segment with the smallest sequence number, **Seq = 3200**, 200 bytes, before the timer expires (L08 p.71).

    (c) B now holds bytes 3000 to 3999 in order: ACK **4000**.

    (d) **No.** B would send ACK 3200 three times: one normal ACK and only **two** duplicates. A would wait for the timeout to resend 3200.

    (e) The lost ACK 3200 never reaches A, so SendBase stays **3000** and the timer for the oldest unACKed segment expires. A resends only **Seq = 3000**, 200 bytes (L08 pp.69–70). The delayed ACK **3400** then arrives and moves SendBase to **3400**: it covers both segments, as on L08 p.70. B already holds bytes 3000 to 3399, so it answers the duplicate with ACK **3400** again, the next byte it expects; SendBase stays 3400 and nothing else is resent.

    Check: five segments of 200 bytes from 3000 end at byte 3999, so once nothing is missing the ACK must be 4000. ✓

## Flow control

What if the network layer delivers data faster than the application removes it from the socket buffer (L08 pp.72–74)? **Flow control**: the receiver controls the sender, so that the sender won't overflow the receiver's buffer by sending too much, too fast (L08 p.75).

![The receive buffer of size RcvBuffer drawn as a bar: buffered data received but not yet read on the left, free space on the right labelled rwnd and advertised to the sender; segment payloads enter from the right and data leaves to the application on the left](img/n08-rwnd-buffer.svg)
*TCP receive-side buffering, redrawn after L08 p.76.*

How it works (L08 p.76):

- The receiver **advertises its free buffer space** in the **rwnd** (receive window) field of every segment it sends.
- **RcvBuffer**, the buffer size, is set through socket options (a typical default is 4096 bytes); many operating systems auto-adjust it.
- The **sender limits its unACKed ("in-flight") data to the last rwnd it received.** This guarantees the receive buffer will not overflow.

From the figure (derived):

$$
\text{rwnd} = \text{RcvBuffer} - (\text{bytes received but not yet read by the application}).
$$

If the application stops reading, rwnd shrinks to 0 and the sender must stop sending new data. Congestion control adds a second limit, cwnd; the sender respects the smaller of the two ([N9](n09-congestion.md#the-congestion-window-and-the-sending-rate)).

## Connection management

Before exchanging data, the two sides **handshake** (L08 p.77):

- they agree to establish the connection, each knowing the other is willing;
- they agree on connection parameters, such as the **starting sequence numbers** in each direction.

Each side then holds the connection state ESTAB and variables such as both sequence numbers and the buffer sizes (L08 p.77). In the socket code of [N5](n05-p2p-video-sockets.md#tcp), the client's `connect()` starts the handshake and the server's `accept()` returns the new connection socket.

### The 3-way handshake

The handshake (L08 p.78):

1. **SYN.** The client chooses an initial sequence number $x$ and sends a SYN segment: SYNbit = 1, Seq = $x$. Client state: SYNSENT.
2. **SYNACK.** The server chooses its own initial sequence number $y$ and replies with SYNbit = 1, Seq = $y$, ACKbit = 1, ACKnum = $x + 1$. Server state: SYN RCVD. Receiving it tells the client the server is live; client state: ESTAB.
3. **ACK.** The client sends ACKbit = 1, ACKnum = $y + 1$. **This segment may already carry client-to-server data.** Receiving it tells the server the client is live; server state: ESTAB.

ACKnum = $x + 1$ means the SYN itself uses up sequence number $x$, so the client's first data byte is numbered $x + 1$ (derived from the ACK rule above). The same holds for $y$ in the other direction. The slides' human version is a climbing exchange: "On belay?", "Belay on.", "Climbing." (L08 p.79).

### Closing

Each side closes its own half of the connection (L08 p.80):

- it sends a TCP segment with the **FIN bit = 1**;
- the other side responds to the FIN with an **ACK**; that ACK can be combined with its own FIN;
- simultaneous FIN exchanges can be handled.

A FIN, like a SYN, uses one sequence number (RFC 793 §3.3, one of the RFCs listed on L08 p.62), so a segment with neither flag needs no adjustment.

```mermaid
sequenceDiagram
    participant C as client
    participant S as server
    Note right of S: LISTEN
    Note left of C: choose x: SYNSENT
    C->>S: SYN=1, Seq=x
    Note right of S: choose y: SYN RCVD
    S->>C: SYN=1, Seq=y, ACK=1, ACKnum=x+1
    Note left of C: ESTAB
    C->>S: ACK=1, ACKnum=y+1, may carry data
    Note right of S: ESTAB
    Note over C,S: data flows both ways
    C->>S: FIN=1
    S->>C: ACK
    S->>C: FIN=1
    C->>S: ACK
    Note over C,S: both halves closed
```

*3-way handshake with the states of L08 p.78, followed by a close as described on L08 p.80. The server may instead send its ACK and FIN in one segment.*

**Example 4.** A client opens a TCP connection to a server. The client's initial sequence number is 27,000 and the server's is 91,500. The client's third handshake segment carries the first 1,000 bytes of a request. The server's RcvBuffer is 4,096 bytes, and its application reads nothing until the whole request has arrived. Ignore congestion control.

(a) Give the SYN, SYNACK and ACK flags and the Seq and ACK numbers of the three handshake segments.

(b) What ACK number and what rwnd does the server send after it receives the third segment?

(c) The request has 5,000 more bytes. How many bytes may the client have in flight right after reading that ACK?

(d) After the reply, the client closes and then the server closes. How many segments does the close take, and how could it take fewer?

??? success "Solution"
    (a) Following L08 p.78:

    | Segment | Flags | Seq | ACKnum |
    |---|---|---|---|
    | SYN, client → server | SYN = 1 | 27000 | none |
    | SYNACK, server → client | SYN = 1, ACK = 1 | 91500 | 27001 |
    | ACK, client → server | ACK = 1 | 27001 | 91501 |

    The third segment's Seq is 27001 because the SYN used number 27000 (derived above), and its 1,000 data bytes are numbered 27001 to 28000.

    (b) ACK = 27001 + 1000 = **28001**, the next byte expected. Those 1,000 bytes sit unread in the buffer, so rwnd = 4096 − 1000 = **3096 bytes** (L08 p.76).

    (c) In-flight data is limited to rwnd (L08 p.76): at most **3,096 bytes**, so the client sends only part of the 5,000 and waits for ACKs that reopen the window.

    (d) Each side sends a FIN and the other ACKs it: **4 segments** (FIN, ACK, FIN, ACK). If the server combines its ACK with its own FIN, the close takes **3** (L08 p.80).

    Check: the client's bytes so far run from 27001 to 28000, and the server's ACK of 28001 is one past the last, as a next-byte-expected number must be. ✓

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"A client writes a 300-byte record and then a 200-byte record into one TCP socket. With no loss, the server's first read of up to 1,000 bytes returns exactly the 300-byte record. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"TCP delivers a reliable, in-order byte stream with no message boundaries, so the read may return 500 bytes, or any other split, because TCP does not record where one write ended (L08 p.62)."},
  {"type":"num","q":"Host B has received, in order, every byte of a connection up to and including byte 6,499, and nothing later. A segment with Seq = 7,300 and 800 bytes of data now arrives intact. What acknowledgement number does B send?","answer":6500,"rtol":0,"atol":0.5,"why":"The ACK is cumulative and names the next byte expected (L08 p.64). Bytes 6,500 to 7,299 are still missing, so B repeats ACK 6,500 even though it got new data; how it handles the out-of-order segment is up to the implementation (L08 p.64)."},
  {"type":"num","q":"A TCP sender has EstimatedRTT = 80 ms and DevRTT = 6 ms. It measures SampleRTT = 96 ms. With α = 0.125 and β = 0.25, updating EstimatedRTT first and then DevRTT with the new estimate, what is the new TimeoutInterval in ms?","answer":114,"unit":"ms","rtol":0,"atol":0.5,"why":"EstimatedRTT = 0.875(80) + 0.125(96) = 82 ms (L08 p.67). DevRTT = 0.75(6) + 0.25|96 − 82| = 4.5 + 3.5 = 8 ms, and TimeoutInterval = 82 + 4(8) = 114 ms (L08 p.68)."},
  {"type":"mcq","q":"A TCP sender has several segments outstanding and then receives four ACKs in a row, all with acknowledgement number 5,000, and no timer has expired. What does it do?","options":["Nothing yet: it waits for its timer before resending anything","Resend every outstanding segment from byte 5,000 onwards, as Go-Back-N does","Resend only the unACKed segment that starts at byte 5,000, right away","Treat the ACKs as confirming byte 5,000 and send new data instead"],"answer":2,"why":"The second, third and fourth ACKs are three duplicates of the first, so fast retransmit resends the unACKed segment with the smallest sequence number, the one at 5,000, without waiting for the timeout (L08 p.71). An ACK of 5,000 means byte 5,000 is the next one expected, not one received (L08 p.64)."},
  {"type":"tf","q":"When an ACK arrives for a segment that was retransmitted, the time since the retransmission is a good SampleRTT, because it is the most recent measurement. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"SampleRTT ignores retransmissions: the ACK could answer either copy, so the measured time is ambiguous (L08 p.66)."},
  {"type":"num","q":"A TCP receiver has RcvBuffer = 8,192 bytes. So far 5,000 bytes have arrived in order, and the application has read 2,000 of them. What rwnd, in bytes, does the receiver advertise?","answer":5192,"unit":"bytes","rtol":0,"atol":0.5,"why":"rwnd is the free buffer space (L08 p.76): 5,000 − 2,000 = 3,000 bytes are buffered and unread, so rwnd = 8,192 − 3,000 = 5,192 bytes (derived from the figure on L08 p.76)."},
  {"type":"mcq","q":"In a TCP 3-way handshake, the client's initial sequence number is 610 and the server's is 2,900. What acknowledgement number does the client put in the third segment?","options":["2,900","2,901","611","610"],"answer":1,"why":"The SYNACK has Seq = y = 2,900, and the client answers with ACKnum = y + 1 = 2,901 (L08 p.78). 611 is the ACKnum the server puts in the SYNACK."},
  {"type":"open","q":"Describe the TCP 3-way handshake, with the flags, sequence numbers and states on each side, and explain what each side learns from it. Then describe how the connection is closed.","model":"The client picks an initial sequence number x and sends SYNbit = 1, Seq = x (state SYNSENT). The server picks y and replies with SYNbit = 1, Seq = y, ACKbit = 1, ACKnum = x + 1 (state SYN RCVD); this tells the client the server is live, and the client enters ESTAB. The client sends ACKbit = 1, ACKnum = y + 1, which may carry data; this tells the server the client is live, and it enters ESTAB (L08 p.78). Both sides thereby agree to connect and agree on the starting sequence numbers (L08 p.77). To close, each side sends a segment with FIN = 1 and the other ACKs it; an ACK can be combined with the receiver's own FIN, and simultaneous FINs are handled (L08 p.80)."},
  {"type":"open","q":"Why must TCP's timeout be longer than the RTT but not much longer, and how does TCP compute it from its RTT measurements?","model":"Too short a timeout causes premature timeouts and unnecessary retransmissions; too long a timeout reacts slowly to loss (L08 p.66). TCP measures SampleRTT from sending a segment to receiving its ACK, ignoring retransmissions, and smooths it: EstimatedRTT = (1 − α)EstimatedRTT + α SampleRTT with α = 0.125 (L08 p.67). It tracks the variation as DevRTT = (1 − β)DevRTT + β|SampleRTT − EstimatedRTT| with β = 0.25, and sets TimeoutInterval = EstimatedRTT + 4 DevRTT, a safety margin that grows when the RTT varies (L08 p.68)."}
]
</script>
