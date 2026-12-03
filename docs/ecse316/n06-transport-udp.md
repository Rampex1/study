# N6. Transport services, multiplexing and UDP

*Lecture 8 (L08), Transport layer, pp. 1–27*

The transport layer turns the network's host-to-host delivery into delivery between **processes**. This page covers what the transport layer does at each end, how a host uses port numbers to hand each arriving segment to the right socket (UDP and TCP do this differently), and UDP itself: its 8-byte header and the Internet checksum. Midterm 2 tested the question of reliability over UDP. The services of TCP and UDP are summarised in [N3](n03-http.md#tcp-and-udp-services), and the socket calls in [N5](n05-p2p-video-sockets.md#socket-programming).

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/n06-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/n06-concepts.html" title="N6 concept map" loading="lazy"></iframe>

## What the transport layer does

Transport protocols provide **logical communication between application processes** running on different hosts (L08 p.2). They run only in the end systems:

- the **sender** breaks application messages into **segments** and passes them to the network layer;
- the **receiver** reassembles segments into messages and passes them up to the application layer.

The **network layer** gives logical communication between **hosts**. The transport layer gives it between **processes**, and it relies on the network layer's service and enhances it (L08 pp.3–4). The slides' household analogy: twelve kids in Ann's house send letters to twelve kids in Bill's house.

| Analogy | Network term |
|---|---|
| houses | hosts |
| kids | processes |
| letters in envelopes | application messages |
| Ann and Bill, who hand letters to their siblings | the transport protocol |
| the postal service | the network-layer protocol |

At the **sender**, the transport layer is passed an application message, decides the values of the segment's header fields, builds the segment and passes it to IP. At the **receiver**, it receives the segment from IP, checks the header values, extracts the message and **demultiplexes** it up to the application through a socket (L08 pp.5–6).

The Internet offers two transport protocols (L08 p.7):

- **TCP**: reliable, in-order delivery, congestion control, flow control and connection setup;
- **UDP**: unreliable, unordered delivery, a "no-frills" extension of best-effort IP.

**Neither** offers delay guarantees or bandwidth guarantees. The full service table, with timing, throughput and security, is in [N3](n03-http.md#tcp-and-udp-services).

## Multiplexing and demultiplexing

A host runs many processes at once, a browser, a video player and a call app, but it has one IP address. When a segment arrives, how does the transport layer know which process it is for (L08 p.10)?

- **Multiplexing at the sender:** gather data from several sockets, and add a transport header to each segment. The header is later used for demultiplexing.
- **Demultiplexing at the receiver:** use the header information to deliver each received segment to the correct socket (L08 p.8).

```mermaid
flowchart LR
    P1["process P1<br/>socket, port 40001"] --> MUX(("sender transport:<br/>multiplex,<br/>add ports"))
    P2["process P2<br/>socket, port 50500"] --> MUX
    MUX -->|"segments inside<br/>IP datagrams"| DEMUX(("receiver transport:<br/>demultiplex,<br/>read ports"))
    DEMUX --> Q1["socket, port 5353<br/>process P3"]
    DEMUX --> Q2["socket, port 8443<br/>process P4"]
```

*Multiplexing at the sending host and demultiplexing at the receiving host, redrawn after L08 pp.8 and 11–13 with new port numbers. A socket is the door between a process and the transport layer.*

How it works (L08 p.15):

- the host receives IP datagrams; each carries a **source IP address** and a **destination IP address**, and one transport-layer segment;
- each segment carries a **source port number** and a **destination port number**;
- the host uses the IP addresses **and** port numbers to direct the segment to the right socket.

UDP and TCP use different subsets of these four values.

## Connectionless demultiplexing (UDP)

When a UDP socket is created, it is given a **host-local port number**, e.g. `bind(('', 5353))`. When a process sends a datagram into a UDP socket, it must give the **destination IP address and destination port number** (L08 p.16).

When the receiving host gets a UDP segment, it **checks the destination port number** and directs the segment to the socket with that port (L08 p.16). Since the segment has already reached this host's IP address, the socket is in effect identified by the pair **(destination IP address, destination port number)** (derived; KR's two-tuple). Segments with the same destination port but **different source IP addresses or source port numbers go to the same socket** (L08 p.16).

| Arriving UDP segment (src → dst) | Socket at host S |
|---|---|
| X:40001 → S:5353 | the UDP socket on port 5353 |
| Y:40001 → S:5353 | the **same** socket |
| Y:40002 → S:5353 | the **same** socket |
| X:40001 → S:6000 | the socket on port 6000 (if one exists) |

*UDP demultiplexing with new numbers, after the example on L08 p.17. Only the destination fields matter.*

The **source port** still matters: it is the return address. In the slide's example (L08 p.17), a segment from port 9157 to port 6428 is answered by a segment from 6428 to 9157; the reply simply swaps the two ports. That is why `recvfrom()` returns the sender's address in the [UDP socket code of N5](n05-p2p-video-sockets.md#udp).

## Connection-oriented demultiplexing (TCP)

A TCP socket is identified by a **4-tuple** (L08 p.18):

1. source IP address,
2. source port number,
3. destination IP address,
4. destination port number.

The receiver uses **all four values** to direct a segment to its socket. A server can support many simultaneous TCP sockets, each identified by its own 4-tuple and each tied to a different connecting client. In the slide's example (L08 p.19), three segments all go to server B, port 80, yet they reach three different sockets: two come from the same host C with different source ports, and the third comes from host A with the same source port as one of C's.

| Arriving TCP segment (src → dst) | Socket at server S |
|---|---|
| X:50500 → S:8443 | connection socket 1 |
| Y:50500 → S:8443 | connection socket 2 (source IP differs from 1) |
| X:50501 → S:8443 | connection socket 3 (source port differs from 1) |
| X:50500 → S:8443 again | connection socket 1 again (same 4-tuple) |

*TCP demultiplexing with new numbers, after L08 p.19. Change any one of the four values and you have a different socket.*

These are the per-client sockets that `accept()` returns, besides the welcoming socket ([N5](n05-p2p-video-sockets.md#tcp)).

**Example 1.** Host S runs a UDP server bound to port 5353 and a TCP server listening on port 8443. Client hosts X and Y each have one IP address. These five segments arrive at S; each TCP segment belongs to a connection that is already set up.

| # | Protocol | Source IP:port | Destination IP:port |
|---|---|---|---|
| 1 | UDP | X:40001 | S:5353 |
| 2 | UDP | Y:40001 | S:5353 |
| 3 | TCP | X:50500 | S:8443 |
| 4 | TCP | Y:50500 | S:8443 |
| 5 | TCP | X:50501 | S:8443 |

(a) Which header values does S use to pick each segment's socket? Which segments share a socket?

(b) How many sockets does S have open for this traffic, counting the TCP server's welcoming socket?

(c) S's UDP server answers segment 2. Give the source and destination IP address and port of the reply. How does the server process learn them?

(d) Host X opens a second UDP socket, gets port 40002, and sends a query to S:5353. Does S need a new socket for it?

??? success "Solution"
    (a) UDP segments 1 and 2: S looks at the destination port (on its own IP address), 5353, so **both go to the one UDP socket**, even though the source IPs differ (L08 p.16). TCP segments 3, 4 and 5: S uses the whole 4-tuple (L08 p.18). Segment 4 differs from 3 in the source IP, and 5 differs from 3 in the source port, so **3, 4 and 5 go to three different sockets**.

    (b) UDP: 1 socket. TCP: 3 connection sockets plus the welcoming socket, 4. Total **5 sockets**.

    (c) The reply swaps the addresses: source **S:5353**, destination **Y:40001** (as in L08 p.17). The server gets Y's address and port from `recvfrom()`, which returns the sender's address with the data ([N5](n05-p2p-video-sockets.md#udp)).

    (d) **No.** The destination is still S:5353, so the segment goes to the same UDP socket; the new source port only changes where the reply goes.

    Check: count the distinct demultiplexing keys. UDP has one key, (S, 5353). TCP has three distinct 4-tuples. Adding the welcoming socket gives $1 + 3 + 1 = 5$. ✓

## UDP

UDP is a "no-frills", "bare-bones" transport protocol with a **best-effort** service (L08 p.20):

- UDP segments may be **lost** or **delivered out of order** to the application;
- it is **connectionless**: there is no handshaking between sender and receiver, and each segment is handled independently of the others.

**Why is there a UDP?** (L08 p.20)

- **No connection establishment**, which can add an RTT of delay.
- **Simple**: no connection state at the sender or the receiver.
- **Small header** (8 bytes, below).
- **No congestion control**: UDP can send as fast as the application wants, and it keeps working when the network is congested.

**Uses** (L08 p.21): streaming multimedia (loss tolerant, rate sensitive), DNS, SNMP and HTTP/3.

**Reliability over UDP.** If an application over UDP needs reliable transfer, for example HTTP/3, it **adds the reliability at the application layer**, and congestion control too (L08 p.21). HTTP/3 does exactly this through QUIC ([N3](n03-http.md#http2-http3-and-quic)). The mechanisms it needs, checksums, sequence numbers, ACKs, timers and retransmission, are the subject of [N7](n07-rdt-gbn-sr.md). So "UDP is unreliable" describes the transport service, not what the application can build on top of it.

!!! exam "On the exam"
    Midterm 2 Q1(a) was a true/false item: it claimed that an application running over UDP can never have reliable data transfer, because UDP itself is unreliable. It is false: the application can number its messages, acknowledge them and resend lost ones itself, as HTTP/3 does. One sentence naming those mechanisms was enough.

### The UDP header

The UDP segment format comes from RFC 768, which the slides reproduce (L08 pp.22–23). The header has **four fields of 16 bits each**:

![UDP segment format: a 32-bit-wide box with source port and destination port on the first row, length and checksum on the second, each 16 bits, followed by the payload; the two header rows are bracketed as 8 bytes](img/n06-udp-header.svg)
*UDP segment format, redrawn after L08 pp.22–23. The bit positions 0–15 and 16–31 are those of the RFC 768 layout on p.22.*

| Field | Bits | Meaning |
|---|---|---|
| source port | 16 | the sender's port: the return address |
| destination port | 16 | used to demultiplex at the receiver |
| length | 16 | length of the **whole UDP segment in bytes, header included** (L08 p.23) |
| checksum | 16 | error detection over the segment (next section) |

So the header is $4 \times 16 = 64$ bits $= 8$ bytes (derived), and the length field equals the payload length plus 8. A payload of 500 bytes gives a length field of 508.

## The Internet checksum

The checksum's goal is to **detect errors**, i.e. flipped bits, in a transmitted segment (L08 p.24). The idea on that slide: send two numbers and their sum. If 5 and 6 are sent with the sum 11, but 4 and 6 arrive with 11, the receiver's own sum, 10, differs from the sum it received, so it knows something went wrong.

**Sender** (L08 p.25):

1. Treat the segment's contents, **including the UDP header fields and the IP addresses**, as a sequence of 16-bit integers.
2. Add them with **one's complement addition**: whenever the sum carries out of the most significant bit, **wrap the carry around** and add it to the lowest bit (L08 p.26).
3. The checksum is the **one's complement of the sum**: flip every bit (L08 p.26). Put it in the checksum field.

**Receiver** (L08 p.25): compute the checksum of the received segment and compare it with the checksum field.

- **Not equal:** an error is detected.
- **Equal:** no error is detected. But there may be errors nonetheless.

Equivalently (derived), the receiver can add all the 16-bit words **and** the checksum field: with no error the result is sixteen 1s, because a number plus its complement is all 1s.

**Weak protection** (L08 p.27). The checksum misses some errors. If one word's bit flips from 1 to 0 and another word's bit in the **same position** flips from 0 to 1, the sum does not change, so the checksum does not change either. The slide's example flips the last two bits of both words.

**Example 2.** A segment is made of these three 16-bit words (for simplicity, ignore the header and the IP addresses):

| Word | Binary |
|---|---|
| $w_1$ | `1100 0011 1010 0101` |
| $w_2$ | `1001 1110 0011 1100` |
| $w_3$ | `0100 1011 0001 0111` |

(a) Compute the one's complement sum of the three words, showing every carry out of the top bit and its wraparound, and then the checksum.

(b) The segment arrives without errors. Show how the receiver confirms that.

(c) In transit, bit 0 (the rightmost bit) of $w_1$ flips from 1 to 0, and bit 0 of $w_2$ flips from 0 to 1. Does the receiver detect the error?

(d) Instead, only bit 0 of $w_1$ flips. What does the receiver compute now?

??? success "Solution"
    (a) Add $w_1$ and $w_2$, then add $w_3$ to the wrapped result (L08 p.26):

    | Step | Value |
    |---|---|
    | $w_1$ | `1100 0011 1010 0101` |
    | $+\ w_2$ | `1001 1110 0011 1100` |
    | 17-bit result | `1 0110 0001 1110 0001` |
    | wraparound: drop the carry, add 1 | `0110 0001 1110 0010` |
    | $+\ w_3$ | `0100 1011 0001 0111` |
    | 17-bit result | `0 1010 1100 1111 1001` (no carry) |
    | **sum** | `1010 1100 1111 1001` |
    | **checksum** (flip every bit) | `0101 0011 0000 0110` |

    In hexadecimal: $w_1 + w_2 = $ `C3A5` + `9E3C` = `161E1`, wrapped to `61E2`; adding `4B17` gives `ACF9`; the checksum is `5306`.

    (b) The receiver adds the three received words the same way and gets the sum `1010 1100 1111 1001`. Its complement, `0101 0011 0000 0110`, equals the checksum field, so **no error is detected** (L08 p.25). Equivalently, sum + checksum = `1111 1111 1111 1111`.

    (c) $w_1$ becomes `…0100` (1 less) and $w_2$ becomes `…1101` (1 more). The sum is unchanged at `ACF9`, so the computed checksum still matches the field: **the error is not detected**. This is the weakness shown on L08 p.27.

    (d) The words now add to `ACF8` (the 17-bit sum `161E0` wraps to `61E1`, and adding `4B17` gives `ACF8`). The complement is `0101 0011 0000 0111` (`5307`), which **differs** from the field `5306`, so the error **is detected**.

    Check: in (a), the bit-wise complement of the sum plus the sum must be all 1s: `ACF9` + `5306` = `FFFF`. ✓

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"Since UDP never retransmits a lost segment, an application such as HTTP/3 that runs over UDP has no way to recover from packet loss. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"If reliable transfer is needed over UDP, the application adds it at the application layer, with its own sequence numbers, ACKs and retransmissions (and its own congestion control); HTTP/3 does this through QUIC (L08 p.21)."},
  {"type":"num","q":"A UDP segment carries 1,372 bytes of application data. What value, in bytes, does the length field of its header hold? (Assume the standard UDP header.)","answer":1380,"unit":"bytes","rtol":0,"atol":0.5,"why":"The length field counts the whole UDP segment, header included (L08 p.23). The header has four 16-bit fields, 8 bytes, so the length is 1372 + 8 = 1380 bytes (L08 pp.22–23)."},
  {"type":"mcq","q":"A host receives a UDP segment. Which header values does it use to decide which UDP socket gets the segment?","options":["The destination IP address and destination port number only","All four: source and destination IP addresses and port numbers","The source IP address and source port number only","The source and destination port numbers only"],"answer":0,"why":"The receiving host checks the destination port number and directs the segment to the socket with that port (L08 p.16); the destination IP is already this host's, so in effect the socket is identified by destination IP and port (derived), and segments from different source IPs or source ports with the same destination port reach the same socket. The 4-tuple is TCP's rule (L08 p.18)."},
  {"type":"tf","q":"A web server on port 443 receives TCP segments from two different client hosts, both sent from source port 51000 to the server's port 443. These segments are delivered to the same socket. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"A TCP socket is identified by the 4-tuple of source IP, source port, destination IP and destination port; the two source IP addresses differ, so the segments go to two different connection sockets (L08 pp.18–19)."},
  {"type":"mcq","q":"A segment consists of the two 16-bit words 8F21 and A4C7 (hexadecimal). What is its Internet checksum, in hexadecimal?","options":["33E9","CC17","CC16","33E8"],"answer":2,"why":"8F21 + A4C7 = 133E8; the carry out of the top bit wraps around, giving 33E9; the checksum is its one's complement, CC16 (L08 p.26). 33E9 forgets to complement, and CC17 and 33E8 forget the wraparound."},
  {"type":"tf","q":"If the checksum a UDP receiver computes equals the checksum field, the segment arrived with no bit errors. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"Equal means only that no error was detected: if a bit flips from 1 to 0 in one word and the same bit position flips from 0 to 1 in another word, the sum and hence the checksum are unchanged (L08 pp.25, 27)."},
  {"type":"open","q":"Give three reasons an application developer might choose UDP rather than TCP, and explain how an application using UDP can still obtain reliable data transfer.","model":"UDP has no connection establishment, so no RTT is spent on setup; it is simple, with no connection state at sender or receiver; its header is small (8 bytes); and it has no congestion control, so the application can send as fast as it wants and keep working during congestion (L08 p.20). Loss-tolerant, rate-sensitive streaming, DNS, SNMP and HTTP/3 use it (L08 p.21). For reliable transfer, the application adds reliability (and congestion control) at the application layer, for example sequence numbers, ACKs, timers and retransmissions, as HTTP/3 does with QUIC (L08 p.21)."}
]
</script>
