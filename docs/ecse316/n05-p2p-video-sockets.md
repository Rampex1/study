# N5. P2P distribution, video streaming and sockets

*Lecture 2 (L02), Network applications, pp. 73–102*

This page finishes the application layer. It starts with the one calculation from this lecture that Midterm 1 tested: the minimum time to distribute a file to $N$ peers, client-server against peer-to-peer, and how each bound grows with $N$. Then it covers video streaming (encoding, playout buffering, DASH and CDNs) and the socket calls that a UDP or TCP client and server make. The architectures and the TCP/UDP services are those of [N3](n03-http.md); the rates and times are the transmission-time ideas of [N2](n02-delay-throughput.md).

## P2P architecture

A **pure P2P** architecture has **no always-on server** (L02 p.74). Arbitrary end systems communicate directly, and peers are connected only intermittently and change IP addresses. The slide's examples are file distribution (BitTorrent), streaming (KanKan) and VoIP (Skype). The comparison with client-server is in [N3](n03-http.md#application-architectures); the key property is **self-scalability**: every new peer brings demand, but it also brings upload capacity.

## The file distribution model

How long does it take to get a file of $F$ bits from one server to $N$ peers, so that every peer has a full copy? The model of L02 p.75 is:

- the server holds the file and has **upload rate $u_s$**;
- peer $i$ has **upload rate $u_i$** and **download rate $d_i$**;
- the **network core has abundant bandwidth**, so only the access rates limit the transfer.

```mermaid
flowchart LR
    S["server<br/>file of F bits<br/>upload u_s"] -->|"u_s"| NET(("network core<br/>abundant bandwidth"))
    NET <-->|"u_1 up, d_1 down"| P1["peer 1"]
    NET <-->|"u_2 up, d_2 down"| P2["peer 2"]
    NET <-->|"u_i up, d_i down"| PI["peer i"]
    NET <-->|"u_N up, d_N down"| PN["peer N"]
```

*The server-plus-$N$-peers model, redrawn after L02 p.75. Every rate is an access-link capacity in bits/s; nothing inside the cloud is a bottleneck.*

Each bound below is a **lower bound**: some resource must move a certain number of bits at a certain rate, and the distribution cannot finish faster than (bits)/(rate). The minimum distribution time is the **largest** of these bounds; the bound that is largest is the one that **binds**. Write $d_{\min} = \min_i d_i$, the slowest peer's download rate.

### Client-server

Only the server uploads (L02 p.76):

- **Server upload.** The server must send $N$ copies of the file one after another. One copy takes $F/u_s$, so $N$ copies take $NF/u_s$.
- **Client download.** Every client must download a full copy, and the slowest takes at least $F/d_{\min}$.

$$
D_{\text{c-s}} \ge \max\left\{ \frac{NF}{u_s},\ \frac{F}{d_{\min}} \right\}
$$

The first term **increases linearly in $N$**, so for large $N$ the server's upload capacity always binds. (The slide prints the bound with a stray comma; the inequality is $\ge$.)

### P2P

Now peers upload to each other the parts they have received (L02 p.77):

- **Server upload.** The server must still upload **at least one** copy: $F/u_s$.
- **Client download.** Each client still downloads a full copy: $F/d_{\min}$.
- **Aggregate upload.** Together the clients must receive $NF$ bits. The most that can be uploaded per second is everything the server and all peers can upload, $u_s + \sum_i u_i$, which limits the total download rate.

$$
D_{\text{P2P}} \ge \max\left\{ \frac{F}{u_s},\ \frac{F}{d_{\min}},\ \frac{NF}{u_s + \sum_{i=1}^{N} u_i} \right\}
$$

The numerator of the third term increases linearly in $N$, **but so does the denominator**, because each peer adds its upload capacity: this is self-scalability in a formula. (The slide again prints stray commas.)

**Identical peers** (derived). If every peer has the same upload rate $u$, then $\sum u_i = Nu$ and the third term is $NF/(u_s + Nu)$. As $N \to \infty$ this approaches $F/u$, the time for **one peer** to upload one copy: the P2P bound levels off, while the client-server bound keeps growing linearly. And if the aggregate term binds at both $N$ and $2N$, doubling the number of peers multiplies the bound by

$$
\frac{2N F / (u_s + 2Nu)}{N F / (u_s + Nu)} = \frac{2\,(u_s + Nu)}{u_s + 2Nu} < 2 ,
$$

because the data doubles but the total upload rate grows too. For client-server, the same doubling exactly doubles $NF/u_s$.

**Which term binds** (derived). For client-server, $NF/u_s \ge F/d_{\min}$ exactly when $N \ge u_s/d_{\min}$: few clients means the download rate binds, and many clients means the server binds. For P2P with identical peers, the aggregate term exceeds $F/d_{\min}$ when $N(d_{\min} - u) \ge u_s$. The server term $F/u_s$ binds only for a slow server: it needs $u_s \le d_{\min}$ and $u_s \le Nu/(N-1)$, so the server uploads no faster than about one peer.

L02 p.78 plots both bounds against $N$ for one set of rates: the client-server bound is a straight line, and the P2P curve bends over and flattens. The plot below shows the same shapes for the rates of Example 1.

![Minimum distribution time against N: the client-server bound stays at 75 s for N up to 2 and then rises linearly to 900 s at N = 30, while the P2P bound rises slowly and flattens below the dashed line F/u = 360 s](img/n05-distribution-time.svg)
*Minimum distribution time against $N$ for $F = 900$ Mbit, $u_s = 30$ Mb/s, $d_{\min} = 12$ Mb/s, $u = 2.5$ Mb/s. For $N \le 2$ both bounds equal $F/d_{\min} = 75$ s. From $N = 3$ the client-server bound grows by $F/u_s = 30$ s per peer; the P2P bound stays at 75 s up to $N = 3$ and then levels off toward $F/u = 360$ s.*

!!! exam "On the exam"
    Midterm 1, Question 3, gave a file size, a server upload rate and one download rate and one upload rate shared by all peers. It asked for the two client-server bounds and the minimum time they imply, then for the three P2P bounds, the largest one and the resource it comes from. A last part doubled the peer count, asked for the new P2P bound and its ratio to the old one, and asked why that ratio stays under 2, by comparing the total upload rate before and after. Write each bound as (bits to move)/(rate) before you evaluate it.

**Example 1.** A server holds a 900 Mbit file to be distributed to $N$ peers. The server uploads at 30 Mb/s. Every peer downloads at 12 Mb/s and uploads at 2.5 Mb/s (1 Mb/s $= 10^6$ b/s). The network core has no bottleneck, peers stay connected and can upload while they download, and protocol overhead and propagation delay are ignored. Give times in seconds.

(a) Let $N = 6$. With client-server distribution, find the bound set by the server's upload rate and the bound set by a peer's download rate. State the minimum distribution time and which constraint sets it.

(b) Still with $N = 6$, peers now also upload what they have received. Find the three P2P bounds, the minimum distribution time, and which constraint sets it.

(c) Six more identical peers join, so $N = 12$. Recompute both minimum times. By what factor did the P2P bound grow compared with (b), and by what factor did the client-server bound grow, and explain the difference.

(d) For which $N$ does the server's upload set the client-server bound? For which $N$ does the aggregate upload term set the P2P bound? What sets the P2P bound when $N = 3$?

(e) What does the P2P bound approach as $N$ grows without limit? What happens to the client-server bound?

??? success "Solution"
    (a) Server: $NF/u_s = 6 \times 900 / 30 = 180$ s. Download: $F/d_{\min} = 900/12 = 75$ s. So $D_{\text{c-s}} = 180$ s, set by the **server's upload rate** (L02 p.76).

    (b) The three bounds (L02 p.77):

    $$
    \frac{F}{u_s} = \frac{900}{30} = 30 \text{ s}, \qquad
    \frac{F}{d_{\min}} = \frac{900}{12} = 75 \text{ s}, \qquad
    \frac{NF}{u_s + Nu} = \frac{6 \times 900}{30 + 6 \times 2.5} = \frac{5400}{45} = 120 \text{ s}.
    $$

    $D_{\text{P2P}} \ge 120$ s, set by the **aggregate upload rate** of the server and the peers.

    (c) Client-server: $12 \times 900/30 = 360$ s, still the server's upload (the download bound is still 75 s). P2P:

    $$
    \frac{12 \times 900}{30 + 12 \times 2.5} = \frac{10800}{60} = 180 \text{ s},
    $$

    with the other two bounds unchanged at 30 s and 75 s, so the aggregate term still binds. The ratios are $360/180 = 2$ for client-server and $180/120 = 1.5$ for P2P. The data to deliver doubles in both cases, from 5400 to 10800 Mbit. Client-server still has only the server's 30 Mb/s to deliver it, so the time doubles. In P2P, the total upload rate rises from 45 to 60 Mb/s, a factor of $4/3$, so the time grows by only $2/(4/3) = 1.5$.

    (d) Client-server: $NF/u_s \ge F/d_{\min}$ when $N \ge u_s/d_{\min} = 30/12 = 2.5$, so for $N \ge 3$. P2P: the aggregate term is at least 75 s when $N(d_{\min} - u) \ge u_s$, i.e. $N \ge 30/9.5 \approx 3.16$, so for $N \ge 4$. At $N = 3$ the P2P bounds are 30 s, 75 s and $2700/37.5 = 72$ s, so the **download rate** sets the minimum, 75 s.

    (e) $NF/(u_s + Nu) \to F/u = 900/2.5 = 360$ s. The P2P bound never exceeds 360 s, however many peers join. The client-server bound $NF/u_s$ grows without limit, by 30 s per extra peer (the plot above).

    Check: at $N = 4$, the aggregate term is $3600/40 = 90$ s $> 75$ s, and at $N = 3$ it is $72$ s $< 75$ s, which agrees with the switch-over at $N \approx 3.16$ in (d). ✓

## Video: encoding and streaming

Streaming video is the largest consumer of Internet bandwidth: the slide puts Netflix, YouTube and Amazon Prime at 80% of residential ISP traffic in 2020. The two challenges are **scale** (reaching about a billion users) and **heterogeneity** (wired against mobile, bandwidth-rich against bandwidth-poor). The solution is a distributed, application-level infrastructure (L02 p.80).

**Encoding** (L02 pp.81–82). A video is a sequence of images displayed at a constant rate, e.g. 24 images/s. Each image is an array of pixels, and each pixel is represented by bits. Coding uses redundancy to cut the number of bits:

- **spatial** coding, within one image: instead of $N$ identical purple pixels, send the colour once and the count $N$;
- **temporal** coding, between images: instead of all of frame $i+1$, send only its differences from frame $i$.

| | Encoding rate | Examples (L02 p.82) |
|---|---|---|
| **CBR** (constant bit rate) | fixed | MPEG-1 (CD-ROM) 1.5 Mb/s |
| **VBR** (variable bit rate) | changes as the amount of spatial and temporal coding changes | MPEG-2 (DVD) 3–6 Mb/s; MPEG-4 (common on the Internet) 64 kb/s–12 Mb/s |

**Streaming stored video** (L02 pp.83–84). The video is recorded (e.g. at 30 frames/s), sent by the server, and received and played out at the client at the same 30 frames/s. **Streaming** means the client is already playing the early part while the server is still sending the later part. The main challenges are that the server-to-client bandwidth varies as congestion changes (in the house, the access network, the core or the server), and that loss and delay from congestion delay the playout or lower the quality.

**The continuous playout constraint** (L02 p.85). Once playout starts, its timing must match the original timing. But network delays vary (**jitter**), so the client needs a **buffer**. Other challenges are interactivity (pause, fast-forward, rewind) and lost or retransmitted packets.

## Playout buffering

L02 p.86 draws three cumulative-data staircases against time:

1. **CBR transmission** at the server: one chunk per chunk period.
2. **Client reception**: the same chunks, each shifted by a **variable** network delay.
3. **CBR playout** at the client: one chunk per period again, but starting only after a **client playout delay**.

At any time, the **buffered video** is the vertical gap between the reception and playout curves: chunks received minus chunks played out. (The slide's example: at $t_0$, 6 chunks have arrived and 2 have been played, so 4 are in the buffer.) The playout delay and the buffer compensate for the network-added delay and its jitter.

![Three cumulative staircases against time: chunks sent at 0 to 5 s, received with variable delay between 1.2 and 6.4 s, and played from 2 s at one per second; at 4.5 s the gap between received (5) and played (3) is 2 chunks](img/n05-playout-buffer.svg)
*Playout buffering with new numbers, redrawn after L02 p.86. Six one-second chunks are sent at $t = 0, 1, \dots, 5$ s and arrive at 1.2, 1.9, 3.6, 4.0, 4.3 and 6.4 s. Playout starts at 2.0 s. At $t = 4.5$ s, 5 chunks have arrived and 3 have started playing, so 2 are buffered.*

**When does playout stall?** (derived). Number the chunks $k = 0, 1, 2, \dots$, let chunk $k$ arrive at $a_k$, and let the client play one chunk every $\Delta$ seconds, starting at $t_p$. Chunk $k$ is due at $t_p + k\Delta$. It is on time if $a_k \le t_p + k\Delta$, so playout never stalls exactly when

$$
t_p \ge \max_k \left( a_k - k\Delta \right) .
$$

The chunk with the largest lateness relative to the schedule sets the start time. A longer playout delay tolerates more jitter, but the user waits longer before the video starts.

**Example 2.** A server sends eight chunks, each holding 1 s of video, at $t = 0, 1, 2, \dots, 7$ s. They arrive at the client at 0.8, 1.6, 3.5, 4.1, 4.4, 6.9, 7.2 and 7.6 s. The client plays one chunk per second, without gaps, once it starts. A chunk counts as played out from the moment its playout begins.

(a) Find each chunk's network delay. What is the spread (jitter) between the smallest and the largest?

(b) What is the earliest playout start time with no stall? What playout delay is that, measured from the first chunk's arrival?

(c) With that start time, how many chunks are in the buffer at $t = 4.5$ s?

(d) A more impatient client starts playout 1.0 s after the first chunk arrives. Which chunk is late, and by how much?

??? success "Solution"
    (a) Delay $= a_k - k$: 0.8, 0.6, 1.5, 1.1, 0.4, 1.9, 1.2, 0.6 s. The smallest is 0.4 s (chunk 4) and the largest 1.9 s (chunk 5), so the spread is $1.5$ s.

    (b) With $\Delta = 1$ s, $t_p \ge \max_k (a_k - k) = 1.9$ s, set by chunk 5. The first chunk arrived at 0.8 s, so the playout delay is $1.9 - 0.8 = 1.1$ s.

    (c) By 4.5 s, the chunks that arrived at 0.8, 1.6, 3.5, 4.1 and 4.4 s are in: 5 received. Playout started at 1.9, 2.9 and 3.9 s: 3 played. The buffer holds $5 - 3 = 2$ chunks (the counting of L02 p.86).

    (d) The start time is $0.8 + 1.0 = 1.8$ s, so chunk $k$ is due at $1.8 + k$. Chunk 5 is due at 6.8 s but arrives at 6.9 s: it is **0.1 s late**, so playout freezes ("buffering") for 0.1 s. Every other chunk is on time, since all the others have $a_k - k \le 1.5$ s $\le 1.8$ s.

    Check: in (b), chunk 5 arrives at 6.9 s and is due at $1.9 + 5 = 6.9$ s, just in time, as the one chunk that sets the bound should be. ✓

## DASH

**DASH** is Dynamic, Adaptive Streaming over HTTP (L02 pp.87–88).

**Server:**

- divides the video file into **chunks**;
- encodes each chunk at several different rates, storing each rate's encoding in a different file;
- replicates the files on various CDN nodes;
- publishes a **manifest file** that gives the URLs of the different chunks.

**Client:**

- periodically **estimates** the server-to-client bandwidth;
- consults the manifest and requests **one chunk at a time**, choosing the **highest coding rate sustainable** at the current bandwidth;
- can choose different rates at different times, and different servers.

The "intelligence" is at the **client**, which decides:

- **when** to request a chunk, so that the buffer neither starves nor overflows;
- **what encoding rate** to request, with higher quality when more bandwidth is available;
- **where** to request it from: a URL on a server that is close or has high available bandwidth.

The slide sums it up as: streaming video = encoding + DASH + playout buffering.

**Example 3.** A DASH server encodes every 4-second chunk of a video at 0.8, 2, 4 and 7 Mb/s (1 Mb/s $= 10^6$ b/s). Before each request the client estimates the bandwidth, and it picks the highest rate that does not exceed the estimate. Assume each estimate is exact and holds for that chunk's whole download, that the next request goes out as soon as a chunk arrives, and that playout runs throughout without stalling.

(a) For the bandwidth estimates 5.5, 3.1 and 9.0 Mb/s in turn, give the rate chosen, the chunk size in Mbit and the download time.

(b) While a chunk downloads, the player keeps playing from the buffer. When the chunk arrives, 4 s of video is added. By how much does the buffer grow or shrink over each of the three downloads?

(c) Why would requesting the 7 Mb/s encoding at 5.5 Mb/s be a mistake? Quantify it.

??? success "Solution"
    (a) Highest rate at or below the estimate (L02 p.87); size = rate × 4 s; download time = size / bandwidth:

    | Estimate | Rate chosen | Chunk size | Download time |
    |---|---|---|---|
    | 5.5 Mb/s | 4 Mb/s | 16 Mbit | $16/5.5 \approx 2.909$ s |
    | 3.1 Mb/s | 2 Mb/s | 8 Mbit | $8/3.1 \approx 2.581$ s |
    | 9.0 Mb/s | 7 Mb/s | 28 Mbit | $28/9 \approx 3.111$ s |

    (b) The change in buffer is the 4 s added minus the playing time used up during the download (derived): $4 - 2.909 = +1.091$ s, $4 - 2.581 = +1.419$ s, $4 - 3.111 = +0.889$ s. The buffer grows each time, because each chosen rate is below the bandwidth.

    (c) A 7 Mb/s chunk is 28 Mbit, which takes $28/5.5 \approx 5.091$ s to download, longer than the 4 s of video it holds. The buffer shrinks by about $1.091$ s per chunk, so playout eventually stalls. That is why the client picks the highest rate it can **sustain** (L02 p.87).

    Check: a chunk keeps the buffer level exactly when its rate equals the bandwidth: $4r/b = 4$ s when $r = b$. Every rate chosen in (a) is below its estimate, so every change in (b) is positive. ✓

## Content distribution networks

How do you stream content, chosen from millions of videos, to hundreds of thousands of **simultaneous** users (L02 pp.89–90)?

- **Option 1, a single large "mega-server":** a single point of failure, a point of network congestion, and a long, possibly congested path to distant clients. It doesn't scale.
- **Option 2, a CDN:** store and serve multiple copies of the videos at many geographically distributed sites.

| CDN strategy | Where the servers go | Slide's example |
|---|---|---|
| **Enter deep** | many CDN servers pushed deep into many **access networks**, close to users | Akamai: 240,000 servers in more than 120 countries (2015) |
| **Bring home** | a smaller number (tens) of **larger clusters** in POPs near access networks | Limelight |

**Netflix** (L02 p.91) stores copies of its content at its worldwide OpenConnect CDN nodes. When a subscriber asks for a title, the provider returns a **manifest**. Using it, the client retrieves the content at the highest rate it can support, and it may switch to a different rate or a different copy if the network path is congested. This is DASH and CDNs working together.

## Socket programming

A **socket** is the door between an application process and the end-to-end transport protocol. The application developer controls everything above it; the OS controls the transport layer and below (L02 p.93). There are two socket types for the two transport services (L02 p.94):

- **UDP**: unreliable datagrams;
- **TCP**: reliable, byte-stream-oriented.

The slides' running example has four steps: the client reads a line from the keyboard and sends it; the server converts it to upper case; the server sends it back; the client displays it.

### UDP

UDP has **no connection** (L02 p.95):

- there is no handshaking before data is sent;
- the sender **explicitly attaches** the destination IP address and port number to **each** packet;
- the receiver **extracts** the sender's IP address and port number from each received packet;
- data may be lost or arrive out of order. To the application, UDP is unreliable transfer of groups of bytes ("datagrams").

```mermaid
sequenceDiagram
    participant S as UDP server (on serverIP)
    participant C as UDP client
    Note over S: serverSocket = socket(AF_INET, SOCK_DGRAM)
    Note over S: serverSocket.bind(('', 12000))
    Note over C: clientSocket = socket(AF_INET, SOCK_DGRAM)
    C->>S: clientSocket.sendto(message, (serverName, 12000))
    Note over S: message, clientAddress = serverSocket.recvfrom(2048)
    S->>C: serverSocket.sendto(modified, clientAddress)
    Note over C: modified, serverAddress = clientSocket.recvfrom(2048)
    Note over C: clientSocket.close()
```

*UDP socket calls, after L02 pp.96–98. Every send names the destination, and every receive returns the sender's address, which is how the server knows where to reply. The server loops forever on recvfrom.*

### TCP

TCP needs a **connection** first (L02 p.99):

- The server process must already be running, and it must have created a **welcoming socket** for clients to contact.
- The client contacts the server by creating a TCP socket that names the server's IP address and port. When it does, the client's TCP **establishes a connection** to the server's TCP.
- When contacted, the server's TCP **creates a new socket** for this client. This lets the server talk to many clients at once; clients are told apart by their source IP addresses and port numbers (more in the transport lecture, L08).
- To the application, TCP is a reliable, in-order **byte-stream "pipe"** between the two processes.

```mermaid
sequenceDiagram
    participant S as TCP server (on hostid)
    participant C as TCP client
    Note over S: serverSocket = socket(AF_INET, SOCK_STREAM)
    Note over S: bind(('', 12000)), then listen(1)
    Note over C: clientSocket = socket(AF_INET, SOCK_STREAM)
    C->>S: clientSocket.connect((serverName, 12000)) starts TCP connection setup
    Note over S: connectionSocket, addr = serverSocket.accept() returns a NEW socket
    C->>S: clientSocket.send(sentence)
    Note over S: sentence = connectionSocket.recv(1024)
    S->>C: connectionSocket.send(capitalized)
    Note over C: modified = clientSocket.recv(1024)
    Note over S: connectionSocket.close(), the welcoming socket stays open
    Note over C: clientSocket.close()
```

*TCP socket calls, after L02 pp.100–102. After connect and accept, send and recv carry no address: the connection already fixes both ends.*

| | UDP | TCP |
|---|---|---|
| Socket type | `SOCK_DGRAM` | `SOCK_STREAM` |
| Before data | nothing: no handshake | server: `bind`, `listen`, `accept`; client: `connect` (TCP connection setup) |
| Server sockets | one socket for all clients | one welcoming socket plus a **new connection socket per client**, returned by `accept()` |
| Sending | `sendto(data, (host, port))`: the address goes with every datagram | `send(data)`: no address, the connection fixes it |
| Receiving | `recvfrom(n)` returns the data **and** the sender's address | `recv(n)` returns bytes only |
| What the application sees | datagrams, possibly lost or out of order | a reliable, in-order byte stream |

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"num","q":"A server must distribute a 500 Mbit file to 20 clients using client-server distribution. The server uploads at 50 Mb/s and the slowest client downloads at 20 Mb/s. Ignore overhead and propagation, and treat the network core as bottleneck-free. What is the minimum distribution time, in seconds?","answer":200,"unit":"s","rtol":0,"atol":0.5,"why":"\\(D_{\\text{c-s}} \\ge \\max\\{NF/u_s, F/d_{\\min}\\} = \\max\\{20 \\times 500/50, 500/20\\} = \\max\\{200, 25\\} = 200\\) s, set by the server's upload rate (L02 p.76)."},
  {"type":"num","q":"Same file and rates (500 Mbit, 20 peers, server upload 50 Mb/s, slowest download 20 Mb/s), but now with P2P, and every peer uploads at 4 Mb/s. Peers can upload while they download; ignore overhead and propagation. What is the minimum distribution time, in seconds?","answer":76.9,"unit":"s","why":"The bounds are \\(F/u_s = 10\\) s, \\(F/d_{\\min} = 25\\) s and \\(NF/(u_s + Nu) = 10000/(50 + 80) \\approx 76.9\\) s; the aggregate upload term is the largest (L02 p.77)."},
  {"type":"tf","q":"With P2P distribution and identical peers, if the aggregate-upload bound sets the minimum time, doubling the number of peers doubles the minimum distribution time. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"The data to deliver doubles, but each new peer also adds upload rate, so the bound NF/(u_s + Nu) grows by 2(u_s + Nu)/(u_s + 2Nu), which is less than 2 (self-scalability, derived from L02 p.77)."},
  {"type":"mcq","q":"In DASH, who decides which encoding rate is used for the next chunk?","options":["The video server, based on its current load","The CDN node closest to the client","The client, using its bandwidth estimate and the manifest file","The local DNS server, when it resolves the CDN's name"],"answer":2,"why":"The intelligence is at the client: it estimates the bandwidth, consults the manifest and requests each chunk at the highest sustainable rate (L02 pp.87–88)."},
  {"type":"mcq","q":"A CDN deploys a few tens of large server clusters at points of presence near access networks, rather than many small servers inside the access networks. What is this strategy called?","options":["Bring home","Enter deep","A single mega-server","Adaptive streaming"],"answer":0,"why":"Bring home uses a smaller number of larger clusters in POPs near access networks (Limelight); enter deep pushes servers into many access networks close to users (Akamai) (L02 p.90)."},
  {"type":"mcq","q":"In the TCP server program, which call waits for a client and returns a new socket dedicated to that client?","options":["bind()","listen()","recvfrom()","accept()"],"answer":3,"why":"The server waits on accept() for incoming requests, and a new socket is created on its return; the welcoming socket stays open for other clients (L02 p.102)."},
  {"type":"tf","q":"A UDP client must set up a connection with the server before it can send its first datagram. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"UDP has no connection and no handshaking: the sender just attaches the destination IP address and port to each datagram, as with sendto(message, (serverName, serverPort)) (L02 pp.95, 97)."},
  {"type":"num","q":"One-second video chunks arrive at a client at 0.5, 1.7, 2.2 and 3.9 s. Playout starts at 2.0 s and plays one chunk per second without gaps, and a chunk counts as played from the moment its playout begins. How many chunks are in the buffer at t = 3.5 s?","answer":1,"unit":"chunks","rtol":0,"atol":0.5,"why":"By 3.5 s, 3 chunks have arrived (0.5, 1.7, 2.2 s) and 2 have started playing (2.0 and 3.0 s), so 3 − 2 = 1 chunk is buffered: received minus played out, as on L02 p.86."},
  {"type":"open","q":"Explain why the minimum distribution time grows without limit under client-server distribution but levels off under P2P as the number of identical peers N grows. What value does the P2P bound approach?","model":"Under client-server, the server alone must upload N copies, so the bound NF/u_s grows linearly in N (L02 p.76). Under P2P, the clients together must receive NF bits, but the total upload rate is u_s + Nu, which also grows with N because every peer brings upload capacity (L02 p.77). The aggregate term NF/(u_s + Nu) therefore approaches F/u as N grows (derived), the time for one peer to upload one copy, and the P2P curve flattens, as in the plot on L02 p.78."},
  {"type":"open","q":"Why does a video client need a playout buffer, and what does DASH let the client do about changing bandwidth?","model":"Playout must keep the original timing (the continuous playout constraint), but network delay varies (jitter), so the client waits a playout delay and buffers received chunks; the buffer, chunks received minus chunks played, absorbs the variation (L02 pp.85–86). With DASH, the server stores each chunk at several rates and lists them in a manifest. The client estimates its bandwidth and requests one chunk at a time at the highest sustainable rate, deciding when to request so the buffer neither starves nor overflows, and where to fetch from, such as a nearby CDN server (L02 pp.87–88)."}
]
</script>
