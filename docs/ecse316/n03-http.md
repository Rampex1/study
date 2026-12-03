# N3. Applications, the Web and HTTP

*Lecture 2 (L02), Network applications, pp. 1–48*

This page covers how network applications are organised, what TCP and UDP promise them, and HTTP: response times, messages, cookies, web caches, conditional GET and HTTP/2. The calculations reuse the delays of [N2](n02-delay-throughput.md): transmission time $L/R$, propagation, and queueing that grows with utilisation.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/n03-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/n03-concepts.html" title="N3 concept map" loading="lazy"></iframe>

## Application architectures

A network application is a set of programs on **end systems** that talk over the network, such as a browser and a web server. Routers and switches run no user applications, so software is written only for the edge (L02 p.4).

There are two ways to organise one (L02 pp.5–6):

| | Client-server | Peer-to-peer (P2P) |
|---|---|---|
| Who serves | an **always-on server** with a permanent IP address, often in a data centre | no always-on server; arbitrary end systems talk directly |
| Who asks | **clients**, which may be connected only intermittently and have dynamic IP addresses, and never talk to each other directly | peers request service from other peers and serve others in return |
| Scaling | add servers (data centres) | **self-scalability**: new peers bring new demand and new capacity |
| Drawbacks | the server is a bottleneck (derived) | peers come and go and change addresses, so management is complex |
| Examples | HTTP, SSH, FTP | P2P file sharing (BitTorrent) |

**Processes and sockets.** Processes on different hosts exchange **messages**; the **client process** starts the communication and the **server process** waits to be contacted (a P2P peer runs both) (L02 p.7). A process sends and receives through its **socket**, a door between the application, which the developer controls, and the transport layer, which the OS controls (L02 p.8). A process is addressed by the host's **IP address plus a port number**, since one host runs many processes: HTTP servers use port 80, mail servers port 25 (L02 p.9).

## What an application needs from transport

Applications differ in four needs: **data integrity** (100% reliable delivery or some loss tolerated), **throughput** (a minimum rate, or **elastic**: whatever it gets), **timing** (low delay) and **security** (L02 pp.10–11).

| Application | Data loss | Throughput | Time-sensitive? |
|---|---|---|---|
| File transfer, e-mail, Web documents | no loss | elastic | no |
| Real-time audio/video | loss-tolerant | audio 5 kb/s–1 Mb/s, video 10 kb/s–5 Mb/s | yes, tens of ms |
| Streaming stored audio/video | loss-tolerant | as above | yes, a few seconds |
| Interactive games | loss-tolerant | kb/s and up | yes, tens of ms |
| Text messaging | no loss | elastic | yes and no |

## TCP and UDP services

The Internet offers two transport protocols. Midterm 1 tested the difference between what they **provide** and what they **do not provide** (L02 p.12):

| Service | TCP | UDP |
|---|---|---|
| Reliable delivery between the two processes | yes | no ("unreliable data transfer") |
| Flow control (the sender won't overwhelm the receiver) | yes | no |
| Congestion control (the sender is throttled when the network is overloaded) | yes | no |
| Connection setup between client and server first | yes (connection-oriented) | no |
| **Timing guarantee** (a delay bound) | **no** | **no** |
| **Minimum throughput guarantee** | **no** | **no** |
| Security | no | no |

**Neither protocol promises anything about delay or rate.** Packets can sit in congested router queues (queueing delay, [N2](n02-delay-throughput.md)), a lost TCP segment must be retransmitted while the application waits, and congestion control can slow a TCP sender below what the application wants.

TCP also delivers a **reliable, in-order byte stream with no message boundaries** (L08 p.62). If the sender writes 4 bytes and then 6, the receiver may read all 10 at once, or 3 then 7; an application that needs records must mark the boundaries itself.

The Web, e-mail and file transfer run over TCP; Internet telephony and games use TCP or UDP (L02 p.13).

!!! exam "On the exam"
    Midterm 1's short answers included two 2-mark yes/no questions about the TCP service (Q1(b) and (c)). One asked whether two separate application writes are sure to come out as two separate reads at the receiver, with a statement about write boundaries. The other asked whether TCP ensures that a record reaches the receiving application within a fixed number of milliseconds, and to name a source of network delay that could make it late. Both answers are "no"; the reasons are the byte-stream property and the missing timing guarantee above.

**Example 1.** Answer each with yes or no and a one-sentence reason, as in a 2-mark short answer.

(a) A video call sends each audio frame in a UDP segment and needs it delivered within 40 ms. Does UDP guarantee this?

(b) A data logger needs a sustained 2 Mb/s to its server and uses TCP. Does TCP guarantee 2 Mb/s, given that the logger's own access link runs at 100 Mb/s?

(c) A chat client writes `HI` and then `THERE` to one TCP connection. Can the receiver's first read return `HITH`?

(d) A banking application must get every byte of a transaction intact and in order. Which of TCP and UDP provides this as a transport-layer service?

??? success "Solution"
    (a) No. UDP provides no timing guarantee (L02 p.12); a frame can wait in a congested router queue past 40 ms, or be lost.

    (b) No. TCP gives no minimum-throughput guarantee (L02 p.12); another link on the path can be the bottleneck, and congestion control slows the sender when the network is overloaded.

    (c) Yes. TCP is a byte stream without message boundaries (L08 p.62): only the order of the bytes `HITHERE` is guaranteed, not how they are grouped into reads.

    (d) TCP: it provides reliable, in-order delivery between the two processes, and UDP provides unreliable data transfer (L02 p.12).

    Check: each answer traces to a row of the L02 p.12 table or to the byte-stream property. ✓

## The Web and HTTP

A **web page** is a **base HTML file** that references other **objects** (images, scripts, audio), each with its own URL, made of a **host name** and a **path name**: in `www.example.edu/ece/fig1.png` the host is `www.example.edu` and the path `/ece/fig1.png` (L02 p.15).

**HTTP** is the Web's client-server protocol (L02 pp.16–17). The browser requests objects and the server sends them. HTTP runs over **TCP**: the client opens a connection to port 80, the two exchange HTTP messages, and the connection is closed. HTTP is **stateless**: the server keeps no information about past requests, because keeping state is complex (history must be stored, and views must be reconciled after a crash). Cookies add state on top.

## Non-persistent and persistent HTTP

There are two ways to use TCP connections for a page (L02 p.18):

- **Non-persistent HTTP**: open a TCP connection, send **at most one object**, close it. A page with $N$ referenced objects needs $N + 1$ connections.
- **Persistent HTTP** (HTTP/1.1): open one TCP connection to a server and send **many objects** over it, then close it.

L02 pp.19–20 traces a non-persistent fetch: connect, request, receive the HTML, close, parse it, and repeat for each of the 10 images it references.

The **RTT** is the time for a small packet to go from client to server and back (L02 p.21), including every delay of [N2](n02-delay-throughput.md) both ways.

**Response time for one object, non-persistent** (L02 p.21):

1. one RTT to set up the TCP connection;
2. one RTT for the HTTP request to reach the server and the first bits of the response to come back;
3. the object's transmission time, $L/R$ for an object of $L$ bits sent at $R$ bits/s.

$$
T_{\text{object}} = 2\,\text{RTT} + \frac{L}{R} .
$$

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    Note over C,S: connection 1, base HTML file
    C->>S: TCP connection request
    S-->>C: connection accepted (1 RTT so far)
    C->>S: GET /index.html
    S-->>C: index.html, takes L/R to transmit
    Note over C,S: 2 RTT + L/R, then close
    Note over C,S: connection 2, first image
    C->>S: TCP connection request
    S-->>C: connection accepted
    C->>S: GET /img1.png
    S-->>C: img1.png, takes L/R to transmit
    Note over C,S: 2 RTT + L/R per image
```

*Non-persistent HTTP: each object pays connection setup, request-response and transmission (L02 p.21).*

**Persistent HTTP** (L02 p.22) avoids non-persistent HTTP's 2 RTTs per object and per-connection OS overhead: the server leaves the connection open, and later messages travel over it. The client sends a request **as soon as it finds a referenced object**, so the referenced objects can cost as little as **one RTT in total**: one RTT for all of them instead of two RTTs per object (the slide calls this cutting the response time in half).

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: TCP connection request
    S-->>C: connection accepted (1 RTT)
    C->>S: GET /index.html
    S-->>C: index.html, takes L/R
    Note over C,S: base file 2 RTT + L/R, stays open
    C->>S: GET /img1.png
    C->>S: GET /img2.png (sent right away, no waiting)
    S-->>C: img1.png, takes L/R
    S-->>C: img2.png, takes L/R
    Note over C,S: 1 RTT + 2 L/R for both images
```

*Persistent HTTP, requests back to back: one setup per page, one RTT for all referenced objects (L02 p.22).*

**Page response times.** Take a base file and $N$ referenced objects, all of $L$ bits, sent at $R$ bits/s, with request messages so short that their transmission time is negligible. Generalising L02 pp.21–22:

| Scheme | Page response time |
|---|---|
| Non-persistent, one connection at a time | $(N + 1)\left(2\,\text{RTT} + \dfrac{L}{R}\right)$ |
| Persistent, referenced objects requested at once | $\left(2\,\text{RTT} + \dfrac{L}{R}\right) + \text{RTT} + N\dfrac{L}{R}$ |

The base file always costs $2\,\text{RTT} + L/R$, since the client can't ask for the images before parsing the HTML. Persistence saves round trips, not transmission time.

**Example 2.** A web page is a base HTML file that references 6 images. Every object (the base file and each image) is 250,000 bits. The server sends at 10 Mb/s (1 Mb/s $= 10^6$ b/s) and the RTT between client and server is 60 ms. Request messages are small enough that their transmission time can be ignored; ignore the DNS lookup; there is no other traffic. Give times in ms from the moment the user enters the URL.

(a) Find one object's transmission time and its response time with non-persistent HTTP.

(b) Find the page response time with non-persistent HTTP, one connection at a time.

(c) Find the page response time with persistent HTTP, the client requesting all 6 images as soon as it has parsed the base file.

(d) Compare (b) and (c). What does persistence save?

??? success "Solution"
    (a) $L/R = 250000 / (10 \times 10^6) = 25$ ms. Response time $2(60) + 25 = 145$ ms.

    (b) Seven objects, each with its own connection:

    $$
    7\,(2 \times 60 + 25) = 7 \times 145 = 1015 \text{ ms}.
    $$

    (c) Base file $145$ ms, then one RTT for all 6 requests and their responses, plus 6 transmission times:

    $$
    145 + 60 + 6 \times 25 = 145 + 60 + 150 = 355 \text{ ms}.
    $$

    (d) Persistent HTTP is faster, 355 against 1015 ms. Both spend the same $7 \times 25 = 175$ ms transmitting; the difference is round trips. (b) pays $14$ RTTs ($840$ ms), (c) only $3$ ($180$ ms).

    Check: $840 + 175 = 1015$ and $180 + 175 = 355$. ✓

## HTTP messages

HTTP has two kinds of message, **request** and **response**, both readable ASCII. A **request** (L02 pp.23–24) is a **request line** (method, URL, version), then **header lines** (`name: value`), then a blank line, then an optional **body**. Every line ends with a carriage return and line feed, `\r\n`; a line containing only `\r\n` marks the end of the headers.

```text
GET /ece/notes/index.html HTTP/1.1
Host: www.example.edu
User-Agent: Firefox/120.0
Accept: text/html
Accept-Language: en-ca,fr
Connection: keep-alive

```

**Methods** (L02 pp.23, 25):

| Method | What it does |
|---|---|
| **GET** | asks for the object at the URL; can carry user input in the URL after a `?`, e.g. `/search?router&buffer` |
| **POST** | sends user input (a web form) in the request **body** |
| **HEAD** | asks for **only the headers** a GET for that URL would return |
| **PUT** | uploads an object, **completely replacing** whatever is at that URL |

**Response message** (L02 p.26): a **status line** (version, status code, status phrase), header lines, a blank line, then the data (the requested object).

```text
HTTP/1.1 200 OK
Date: Mon, 02 Nov 2026 14:05:11 GMT
Server: Apache/2.4
Last-Modified: Fri, 30 Oct 2026 09:12:40 GMT
Content-Length: 5120
Content-Type: text/html; charset=UTF-8

(5,120 bytes of HTML)
```

**Status codes** appear in the first line of every response (L02 p.27, plus 304 from p.42):

| Code | Phrase | Meaning |
|---|---|---|
| 200 | OK | request succeeded; the object follows in this message |
| 301 | Moved Permanently | the object has moved; the new location is in the `Location:` header |
| 304 | Not Modified | the cached copy is still current; no object is sent (conditional GET, below) |
| 400 | Bad Request | the server did not understand the request |
| 404 | Not Found | the requested document is not on this server |
| 505 | HTTP Version Not Supported | the server does not support the request's HTTP version |

## Cookies: state on top of a stateless protocol

Sites want to remember a user between requests (a cart, a login). **Cookies** add this state with four components (L02 p.28):

1. a **cookie header line in the HTTP response** (`Set-cookie:`);
2. a **cookie header line in later HTTP requests** (`Cookie:`);
3. a **cookie file** on the user's host, managed by the browser;
4. a **back-end database** at the web site.

On the first visit the site creates a unique ID and a database entry for it, and returns the ID with `Set-cookie`. The browser stores it in the cookie file and puts it in every later request to that site, so the site can identify the user and take a cookie-specific action (L02 pp.28–29).

```mermaid
sequenceDiagram
    participant B as Browser and cookie file
    participant S as shop.example server
    participant D as Back-end database
    Note over B: cookie file has only other sites
    B->>S: usual HTTP request (no cookie for this site)
    S->>D: create entry for new ID 5521
    S-->>B: usual HTTP response + Set-cookie: 5521
    Note over B: cookie file: shop 5521
    B->>S: usual HTTP request + Cookie: 5521
    S->>D: look up 5521
    S-->>B: response tailored to user 5521
    Note over B,S: three days later
    B->>S: usual HTTP request + Cookie: 5521
    S->>D: look up 5521
    S-->>B: response tailored to user 5521
```

*Cookie exchange, redrawn after L02 p.29: the ID is created once and then carried in every request.*

**Tracking** (L02 pp.30–35). A **first-party cookie** comes from the site you chose to visit and tracks you on that site. A **third-party cookie** comes from a site you did not choose, typically an ad network embedded in the page: each ad request carries a referrer naming your page plus the network's cookie, so the network follows you **across every site that carries its ads**. Firefox and Safari block third-party cookies by default. Under the EU **GDPR**, identifying cookies are **personal data**, and the user must explicitly control them.

## Web caches

A **web cache** (**proxy server**) answers requests without involving the origin server (L02 pp.36–37). Browsers send all HTTP requests to it; on a hit it returns the object, on a miss it fetches the object from the origin, keeps a copy and returns it. It is a **server** to the client and a **client** to the origin server. Caching cuts response time (the cache is closer) and traffic on an institution's access link (L02 p.37).

```mermaid
flowchart TB
    O["origin servers"] --- P(("public Internet"))
    P --- RO["router on the ISP side"]
    RO ---|"access link, rate Ra"| RI["institutional router"]
    RI ---|"LAN, e.g. 1 Gb/s"| H["clients (browsers)"]
    RI ---|"LAN"| WC["local web cache (optional)"]
```

*The institutional network of L02 pp.38–41, redrawn. Requests are small, so only the objects returning over the access link count toward its load.*

**The calculation** (L02 pp.38–41). Let objects be $L$ bits, the browsers' average request rate be $a$ requests/s, and the access link rate be $R_a$.

1. Average data rate to the browsers: $aL$ bits/s.
2. **Access-link utilisation** without a cache: $\rho = aL / R_a$, the traffic intensity of [N2](n02-delay-throughput.md). Near 1, the access link's queueing delay is huge (the slide's 0.97 gives "minutes"). LAN utilisation is $aL$ over the LAN rate, tiny.
3. End-to-end delay = Internet delay (router to origin and back) + access-link delay + LAN delay.
4. **Option 1, a faster access link** (L02 p.39): $\rho$ drops and the access-link delay falls to milliseconds, but **every** request still pays the Internet delay, and it is expensive.
5. **Option 2, a cache with hit rate $h$** (generalising L02 pp.40–41): only the misses, a fraction $1 - h$, cross the access link:

    $$
    \rho_{\text{cache}} = \frac{(1 - h)\,aL}{R_a} ,
    $$

    and the average delay is a weighted average of the two kinds of request:

    $$
    \bar{d} = (1 - h)\,d_{\text{origin}} + h\,d_{\text{cache}} ,
    $$

    where $d_{\text{origin}}$ is the Internet delay plus a now-small access-link delay and $d_{\text{cache}}$ is a few ms. On L02 p.41 the cheap cache beats the expensive faster link, because hits skip the Internet delay.

**Example 3.** An institution's LAN runs at 1 Gb/s and connects to its ISP through a 20 Mb/s access link (1 Mb/s $= 10^6$ b/s). Browsers request, on average, 36 objects per second from origin servers, each object 500,000 bits. The Internet delay (from the institutional router to an origin server and back) is 1.5 s. Ignore request-message traffic.

(a) Find the average data rate to the browsers, the access-link utilisation and the LAN utilisation. What can you say about the average delay?

(b) The access link is upgraded to 200 Mb/s. Find the new utilisation and roughly the average delay.

(c) Instead, keep the 20 Mb/s link and install a cache with hit rate 0.35. Find the data rate on the access link and its utilisation. Assume that at this utilisation a request served by an origin server takes 1.52 s in total, and a cache hit takes 10 ms. Find the average delay.

(d) What is the smallest hit rate that keeps the 20 Mb/s access link at or below 70% utilisation?

(e) Which is better for average delay, (b) or (c), and why?

??? success "Solution"
    (a) $aL = 36 \times 500000 = 18$ Mb/s. Access link $\rho = 18/20 = 0.9$; LAN $18 / 1000 = 0.018$. At 0.9 the access-link queueing delay is large, so the average delay is 1.5 s **plus** a large access-link delay.

    (b) $\rho = 18 / 200 = 0.09$: access-link delay of milliseconds, so the average delay is about $1.5$ s, almost all Internet delay.

    (c) Misses: $(1 - 0.35) \times 18 = 0.65 \times 18 = 11.7$ Mb/s on the access link, so

    $$
    \rho_{\text{cache}} = \frac{11.7}{20} = 0.585 .
    $$

    $$
    \bar{d} = 0.65 \times 1.52 + 0.35 \times 0.01 = 0.988 + 0.0035 = 0.9915 \approx 0.99 \text{ s}.
    $$

    (d) Need $(1 - h) \times 0.9 \le 0.7$, so $1 - h \le 7/9$ and $h \ge 2/9 \approx 0.222$.

    (e) The cache: about 0.99 s against 1.5 s. With the faster link every request still crosses the Internet; with the cache 35% never leave the LAN.

    Check: in (d), $h = 2/9$ gives $(7/9)(18) = 14$ Mb/s, and $14/20 = 0.7$. ✓

## Conditional GET

**Conditional GET** stops the server resending an object the browser already has an up-to-date copy of, saving transmission delay and network capacity (L02 p.42):

- **client**: puts the date of its cached copy in the request, `If-modified-since: <date>`;
- **server**: if the object has not changed since that date, it replies `304 Not Modified` with **no object**; if it has, it replies `200 OK` with the new object.

```mermaid
sequenceDiagram
    participant B as Browser, copy cached on date D
    participant S as Server
    B->>S: GET /logo.png + If-modified-since: D
    alt object not modified since D
        S-->>B: 304 Not Modified (no object in the body)
    else object modified after D
        S-->>B: 200 OK + the new logo.png
    end
```

*Conditional GET, after L02 p.42 (the slide's responses say HTTP/1.0).*

**Example 4.** A browser has a cached copy of a 2,000,000-bit image and reopens the page over an open persistent connection. The server sends at 10 Mb/s (1 Mb/s $= 10^6$ b/s), the RTT is 50 ms, and request and 304 messages take negligible time to transmit. How long does the browser wait if the image has not changed, and if it has?

??? success "Solution"
    Unchanged: the browser's `If-modified-since:` request gets `304 Not Modified` with no object (L02 p.42), so it waits one RTT, $50$ ms. Changed: `200 OK` with the image, $\text{RTT} + L/R = 50 + 2000000 / (10 \times 10^6) \text{ s} = 50 + 200 = 250$ ms.

    Check: the 304 saves $250 - 50 = 200$ ms $= L/R$ and 2,000,000 bits on the server's link. ✓

## HTTP/2, HTTP/3 and QUIC

HTTP/1.1 lets the client **pipeline** several GETs over one TCP connection, but the server answers **in order** (FCFS), so a small object requested after a large one waits for all of it: **head-of-line (HOL) blocking**. A lost TCP segment also stalls every object behind it (L02 p.43).

**HTTP/2** (RFC 7540, 2015) keeps HTTP/1.1's methods, status codes and most headers, but the server may send objects in **client-priority** order, **push** unrequested objects, and **divide objects into frames** whose transmission is interleaved, which mitigates HOL blocking (L02 p.44). On L02 pp.45–46 a large $O_1$ is requested before three small objects: under HTTP/1.1 they wait behind $O_1$; under HTTP/2 they arrive quickly and $O_1$ is only slightly delayed. Example 5 traces this with numbers.

| | HTTP/1.1 | HTTP/2 |
|---|---|---|
| Unit the server schedules | whole objects | frames of objects |
| Order | the order of the requests (FCFS) | client priorities; frames interleaved |
| Small object behind a large one | waits for all of the large one | finishes early |
| Lost TCP segment | stalls all objects | **still** stalls all objects (one TCP connection) |

**What HTTP/2 does not fix** (L02 p.47): over a single TCP connection, loss recovery still stalls all objects (so browsers still open parallel connections), and plain TCP has no security. **HTTP/3** adds security and per-object error and congestion control over **UDP**, using **QUIC** (Quick UDP Internet Connections), an application-layer protocol on UDP deployed on many Google servers. The stack becomes HTTP/3 over QUIC over UDP over IP, instead of HTTP/2 over TLS over TCP over IP (L02 p.48); QUIC takes TLS's place in the stack, which is where HTTP/3's security comes from (derived).

**Example 5.** Over one connection, a client requests a 9 Mbit video clip $O_1$ and then three 0.5 Mbit images $O_2$, $O_3$, $O_4$. The server's link runs at 10 Mb/s (1 Mb/s $= 10^6$ b/s). Measure times from when the server starts sending, and ignore propagation and headers.

(a) HTTP/1.1, objects sent whole in request order: when does each object finish? What is the average completion time?

(b) HTTP/2: the server cuts every object into 0.1 Mbit frames and sends one frame of each unfinished object in turn ($O_1, O_2, O_3, O_4, O_1, \dots$). When does each object finish? Average completion time?

(c) Compare. When does the last bit leave the server in each case, and why?

??? success "Solution"
    Transmission times: $O_1$ takes $9/10 = 0.9$ s $= 900$ ms, each image $0.5/10 = 50$ ms, and an HTTP/2 frame $0.1/10 = 10$ ms (images are 5 frames, $O_1$ is 90). One HTTP/2 round of four frames takes 40 ms, so after 4 rounds each image has one frame left; $O_1$'s remaining 85 frames go alone from 200 ms, ending at $200 + 85 \times 10 = 1050$ ms.

    | Interval (ms) | HTTP/1.1 sending | HTTP/2 sending |
    |---|---|---|
    | 0–160 | $O_1$ | frames of $O_1, O_2, O_3, O_4$ in turn (4 rounds) |
    | 160–200 | $O_1$ | one $O_1$ frame, then the last frames of $O_2, O_3, O_4$ |
    | 200–900 | $O_1$ | $O_1$ alone |
    | 900–1050 | $O_2, O_3, O_4$, 50 ms each | $O_1$ alone |
    | **Finish times** | $O_1$ 900, $O_2$ 950, $O_3$ 1000, $O_4$ 1050 | $O_2$ 180, $O_3$ 190, $O_4$ 200, $O_1$ 1050 |

    (a) Average $(900 + 950 + 1000 + 1050)/4 = 975$ ms.

    (b) Average $(180 + 190 + 200 + 1050)/4 = 405$ ms.

    (c) The last bit leaves at 1050 ms in both: the link sends the same $10.5$ Mbit at the same rate, and HTTP/2 changes only the **order**. The small objects finish about 5 times sooner, while $O_1$ is delayed by 150 ms, their total transmission time: the trade of L02 p.46.

    Check: total $9 + 3 \times 0.5 = 10.5$ Mbit at 10 Mb/s $= 1.05$ s in both schemes. ✓

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"An online game sends each player update over TCP. Because TCP retransmits lost segments and controls congestion, every update is guaranteed to reach the other player within 50 ms. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"TCP provides reliability but no timing guarantee (L02 p.12): an update can wait in a congested router queue, or wait for a retransmission, well past 50 ms."},
  {"type":"mcq","q":"Which of these services does TCP provide and UDP does not?","options":["A guaranteed minimum throughput","Flow control, so the sender won't overwhelm the receiver","A bound on end-to-end delay","Encryption of the application's data"],"answer":1,"why":"TCP offers reliable transport, flow control, congestion control and connection setup; neither TCP nor UDP offers timing, minimum-throughput or security guarantees (L02 p.12)."},
  {"type":"mcq","q":"A client wants to see the headers a server would return for a URL, without downloading the object itself. Which HTTP method should it use?","options":["GET","POST","PUT","HEAD"],"answer":3,"why":"HEAD requests only the header lines that a GET for the same URL would return (L02 p.25); PUT would replace the object at that URL."},
  {"type":"num","q":"A page is a base HTML file plus 4 referenced images. Each object takes 5 ms to transmit, the RTT is 30 ms, and request messages take negligible time to transmit; there is no other traffic. With non-persistent HTTP and one TCP connection at a time, what is the page response time, in ms?","answer":325,"unit":"ms","rtol":0,"atol":0.5,"why":"Each of the 5 objects costs \\(2\\,\\text{RTT} + L/R = 60 + 5 = 65\\) ms, so \\(5 \\times 65 = 325\\) ms (generalising L02 p.21)."},
  {"type":"num","q":"Same page as before (base file plus 4 images, 5 ms to transmit each object, RTT 30 ms, negligible request transmission, no other traffic), now with persistent HTTP: the client requests all 4 images back to back as soon as it has parsed the base file. What is the page response time, in ms?","answer":115,"unit":"ms","rtol":0,"atol":0.5,"why":"Base file \\(2(30) + 5 = 65\\) ms, then one RTT for all four requests plus four transmission times: \\(65 + 30 + 4 \\times 5 = 115\\) ms (generalising L02 p.22)."},
  {"type":"num","q":"Browsers on a campus request 1-Mbit objects at an average of 40 per second (1 Mb/s = \\(10^6\\) b/s) over a 50 Mb/s access link. A web cache with hit rate 0.3 is installed; ignore request-message traffic. What is the access-link utilisation?","answer":0.56,"why":"Only misses cross the access link: \\(0.7 \\times 40 = 28\\) Mb/s, and \\(28/50 = 0.56\\) (the method of L02 p.41)."},
  {"type":"num","q":"With a cache of hit rate 0.3, a request served by an origin server takes 1.2 s and a cache hit takes 10 ms. What is the average delay per request, in seconds?","answer":0.843,"unit":"s","rtol":0,"atol":0.001,"why":"\\(\\bar{d} = 0.7 \\times 1.2 + 0.3 \\times 0.01 = 0.84 + 0.003 = 0.843\\) s, a weighted average over misses and hits (L02 p.41)."},
  {"type":"mcq","q":"A browser sends a GET with an If-modified-since line, and the object has not changed since that date. What is the server's status line?","options":["200 OK, with the object","301 Moved Permanently","304 Not Modified, with no object","404 Not Found"],"answer":2,"why":"If the browser's cached copy is up to date, the server replies 304 Not Modified and sends no object, saving the transmission delay (L02 p.42)."},
  {"type":"open","q":"HTTP is stateless, yet a shopping site recognises you when you come back a week later. Explain how, naming the four components of the cookie mechanism, and say what a third-party cookie adds.","model":"On the first visit the site creates an ID and a back-end database entry, and returns the ID in a Set-cookie response header. The browser stores it in its cookie file and sends it in a Cookie header of every later request, so the site looks up the ID (L02 pp.28–29). The four components: those two header lines, the cookie file and the database. A third-party cookie comes from a site the user did not choose, such as an ad network embedded in many pages, and lets it follow the user across all of them (L02 pp.31–34)."},
  {"type":"open","q":"Explain head-of-line blocking in HTTP/1.1, how HTTP/2 reduces it, and what HTTP/3 fixes that HTTP/2 cannot.","model":"HTTP/1.1 answers pipelined requests in order, so a small object requested after a large one waits for all of it (L02 p.43). HTTP/2 interleaves frames of objects by client priority, so small objects finish early and the large one is slightly delayed (L02 pp.44–46). HTTP/2 still uses one TCP connection, so a lost segment stalls every object; HTTP/3 runs over QUIC on UDP with per-object error and congestion control and security (L02 pp.47–48)."},
  {"type":"open","q":"An institution's access link runs at 95% utilisation. Explain why installing a web cache can give a lower average delay than buying an access link 100 times faster.","model":"At 95% utilisation the access link's queueing delay is huge (L02 p.38). A 100-times-faster link removes the queueing, but every request still pays the full Internet delay (L02 p.39). A cache with hit rate h serves a fraction h over the LAN in milliseconds and leaves only (1 − h) of the traffic on the access link, so its queueing becomes small. The average delay (1 − h) d_origin + h d_cache then falls below the Internet delay itself, at lower cost (L02 p.41)."}
]
</script>
