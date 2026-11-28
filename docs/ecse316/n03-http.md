# N3. Applications, the Web and HTTP

*Lecture 2 (L02), Network applications, pp. 1–48*

This page climbs to the top of the protocol stack. It covers how network applications are organised, what they need from the transport layer, and what TCP and UDP actually promise, which Midterm 1 tested as short answers. Then it works through HTTP, the Web's protocol: response times with non-persistent and persistent connections, the message format, cookies, web caches, conditional GET, and HTTP/2. The calculations reuse the delay ideas of [N2](n02-delay-throughput.md): transmission time $L/R$, propagation, and queueing that grows with utilisation.

## Application architectures

A network application is a set of programs running on **end systems** that talk over the network, such as a browser and a web server. The network-core devices (routers, switches) do not run user applications, so you write software only for the edge, which is why new applications spread quickly (L02 p.4).

There are two ways to organise one (L02 pp.5–6):

| | Client-server | Peer-to-peer (P2P) |
|---|---|---|
| Who serves | an **always-on server** with a permanent IP address, often in a data centre | no always-on server; arbitrary end systems talk directly |
| Who asks | **clients**, which may be connected only intermittently and have dynamic IP addresses, and never talk to each other directly | peers request service from other peers and serve others in return |
| Scaling | add servers (data centres) | **self-scalability**: new peers bring new demand and new capacity |
| Drawbacks | the server is a bottleneck | peers come and go and change addresses, so management is complex |
| Examples | HTTP, SSH, FTP | P2P file sharing (BitTorrent) |

**Processes.** What communicates is a **process**, a program running on a host. Two processes on the same host use inter-process communication from the OS; processes on different hosts exchange **messages**. The **client process** starts the communication and the **server process** waits to be contacted. A P2P application has both kinds of process on every peer (L02 p.7).

**Sockets.** A process sends and receives messages through its **socket**, like a door: the sender pushes the message out and relies on the transport layer on the other side of the door to deliver it to the receiver's socket. The application developer controls everything above the socket; the OS controls the transport layer and everything below (L02 p.8).

**Addressing a process.** The host's 32-bit IP address is not enough, because many processes run on one host. A process is identified by the **IP address and a port number**. Well-known ports: an HTTP server listens on port 80 and a mail server on port 25 (L02 p.9).

## What an application needs from transport

Four needs, which differ by application (L02 pp.10–11):

- **Data integrity.** File transfer and web transactions need 100% reliable delivery; some audio can tolerate a little loss.
- **Throughput.** Multimedia needs a minimum rate to be useful; **elastic** applications use whatever throughput they get.
- **Timing.** Internet telephony and interactive games need low delay.
- **Security.** Encryption, data integrity.

| Application | Data loss | Throughput | Time-sensitive? |
|---|---|---|---|
| File transfer, e-mail, Web documents | no loss | elastic | no |
| Real-time audio/video | loss-tolerant | audio 5 kb/s–1 Mb/s, video 10 kb/s–5 Mb/s | yes, tens of ms |
| Streaming stored audio/video | loss-tolerant | as above | yes, a few seconds |
| Interactive games | loss-tolerant | kb/s and up | yes, tens of ms |
| Text messaging | no loss | elastic | yes and no |

## TCP and UDP services

The Internet offers applications two transport protocols, and the difference between what they **provide** and what they **do not provide** is the most examinable part of this lecture (L02 p.12):

| Service | TCP | UDP |
|---|---|---|
| Reliable delivery between the two processes | yes | no ("unreliable data transfer") |
| Flow control (the sender won't overwhelm the receiver) | yes | no |
| Congestion control (the sender is throttled when the network is overloaded) | yes | no |
| Connection setup between client and server first | yes (connection-oriented) | no |
| **Timing guarantee** (a delay bound) | **no** | **no** |
| **Minimum throughput guarantee** | **no** | **no** |
| Security | no | no |

Read the last three rows carefully: **neither protocol promises anything about delay or rate.** TCP's reliability makes things worse for a deadline, not better: a lost segment is retransmitted, and the application waits for it. Packets on any path can also sit in router queues for as long as congestion keeps them there (queueing delay, [N2](n02-delay-throughput.md)), and congestion control can slow a TCP sender below what the application wants.

One more property of TCP, from the transport lecture: TCP delivers a **reliable, in-order byte stream with no message boundaries** (L08 p.62). If the sender writes 4 bytes and then 6 bytes, the receiver may read all 10 at once, or 3 then 7; TCP only promises the bytes and their order. An application that needs records must mark the boundaries itself (a length field or a delimiter).

Which applications use which (L02 p.13): file transfer (FTP), e-mail (SMTP) and the Web (HTTP) run over TCP; streaming audio/video uses HTTP/DASH over TCP; Internet telephony (SIP, RTP) and interactive games use TCP or UDP. The slide asks why UDP exists at all and leaves the answer to the transport lecture.

!!! exam "On the exam"
    Midterm 1 opened with two 2-mark yes/no questions about the TCP service. One asked whether two separate application writes are sure to come out as two separate reads at the receiver, with a statement about write boundaries. The other asked whether TCP ensures that a record reaches the receiving application within a fixed number of milliseconds, and to name a source of network delay that could make it late. Both answers are "no"; the reasons are the byte-stream property and the missing timing guarantee above.

**Example 1.** Answer each with yes or no and a one-sentence reason, as in a 2-mark short answer.

(a) A video-call application sends each audio frame in its own UDP segment and needs every frame within 40 ms of sending. Does UDP guarantee this?

(b) A data logger needs a sustained 2 Mb/s to its server and uses TCP. Does TCP guarantee 2 Mb/s, given that the logger's own access link runs at 100 Mb/s?

(c) A chat client writes `HI` and then `THERE` to one TCP connection. Can the receiver's first read return `HITH`?

(d) A banking application must get every byte of a transaction intact and in order. Does it need TCP rather than UDP for this?

??? success "Solution"
    (a) No. UDP provides no timing guarantee (L02 p.12); a frame can wait in a congested router's queue long enough to miss 40 ms, or be lost outright.

    (b) No. TCP gives no minimum-throughput guarantee (L02 p.12); a fast access link does not help when another link on the path is the bottleneck or is shared, and TCP's congestion control will slow the sender when the network is overloaded.

    (c) Yes. TCP is a byte stream without message boundaries (L08 p.62): it guarantees only that the bytes `HITHERE` arrive in order, not how they are grouped into reads.

    (d) Yes, if it relies on the transport layer for this: TCP provides reliable, in-order delivery and UDP does not (L02 p.12). (An application could rebuild reliability on top of UDP itself, but UDP alone gives none.)

    Check: every "no" above traces to a "does not provide" item on L02 p.12, and the "yes" in (c) to the missing boundaries. ✓

## The Web and HTTP

A **web page** is made of **objects**: an HTML file, JPEG images, scripts, audio files. Most pages are a **base HTML file** that references other objects, each with its own URL (L02 p.15). A URL has a **host name** and a **path name**: in `www.example.edu/ece/notes/fig1.png` the host is `www.example.edu` and the path is `/ece/notes/fig1.png`. Each object can live on a different server.

**HTTP** (hypertext transfer protocol) is the Web's application-layer protocol, client-server (L02 pp.16–17):

- the **client** is the browser: it requests objects, receives them and displays them;
- the **server** is the web server: it sends objects in response to requests;
- HTTP runs over **TCP**: the client opens a TCP connection to port 80 on the server, the server accepts, the two exchange HTTP messages, and the connection is closed;
- HTTP is **stateless**: the server keeps no information about past requests from a client. Protocols that keep state are complex: the history must be stored, and if one side crashes, the two views of the state must be reconciled. Cookies (below) add state on top of HTTP.

## Non-persistent and persistent HTTP

There are two ways to use TCP connections for a page (L02 p.18):

- **Non-persistent HTTP**: open a TCP connection, send **at most one object**, close it. A page with $N$ referenced objects needs $N + 1$ connections.
- **Persistent HTTP** (HTTP/1.1): open one TCP connection to a server and send **many objects** over it, then close it.

L02 pp.19–20 traces a non-persistent fetch of a page that references 10 images: the client opens a TCP connection to port 80, sends a request with the URL, the server sends back the HTML file and closes the connection, the client parses the HTML and finds the 10 images, and then steps 1–5 repeat for each image.

**Round-trip time.** The **RTT** is the time for a small packet to travel from the client to the server and back (L02 p.21). It includes every delay of [N2](n02-delay-throughput.md) in both directions (propagation, queueing, processing, and the tiny transmission time of a small packet).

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
    Note over C,S: 2 RTT + L/R, then the server closes connection 1
    Note over C,S: connection 2, first image
    C->>S: TCP connection request
    S-->>C: connection accepted
    C->>S: GET /img1.png
    S-->>C: img1.png, takes L/R to transmit
    Note over C,S: another 2 RTT + L/R, and so on for each image
```

*Non-persistent HTTP: every object pays a fresh connection setup (one RTT) plus a request-response (one RTT) plus its transmission time (L02 p.21).*

**Problems with non-persistent HTTP** (L02 p.22): 2 RTTs per object, and OS overhead to set up and tear down each TCP connection.

**Persistent HTTP** (L02 p.22): the server leaves the connection open after responding, and later requests and responses between the same client and server travel over it. The client sends a request **as soon as it finds a referenced object**, so the referenced objects can cost as little as **one RTT in total**, about half the non-persistent time.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: TCP connection request
    S-->>C: connection accepted (1 RTT)
    C->>S: GET /index.html
    S-->>C: index.html, takes L/R
    Note over C,S: 2 RTT + L/R for the base file, connection stays open
    C->>S: GET /img1.png
    C->>S: GET /img2.png (sent right away, no waiting)
    S-->>C: img1.png, takes L/R
    S-->>C: img2.png, takes L/R
    Note over C,S: 1 RTT + 2 L/R for both images
```

*Persistent HTTP with requests sent back to back: one connection setup for the whole page, and one RTT for all the referenced objects (L02 p.22).*

**Page response times.** Take a base file and $N$ referenced objects, all of $L$ bits, sent at $R$ bits/s, with request messages so short that their transmission time is negligible. Generalising L02 pp.21–22:

| Scheme | Page response time |
|---|---|
| Non-persistent, one connection at a time | $(N + 1)\left(2\,\text{RTT} + \dfrac{L}{R}\right)$ |
| Persistent, referenced objects requested at once | $\left(2\,\text{RTT} + \dfrac{L}{R}\right) + \text{RTT} + N\dfrac{L}{R}$ |

The base file always costs $2\,\text{RTT} + L/R$: the client can't ask for the images until it has parsed the HTML. Transmission time is the same in both schemes; persistence saves round trips.

!!! offslides "Not on the slides"
    Two in-between cases appear in the textbook (KR 7e §2.2.2), not in the lecture, which mentions only that browsers have an incentive to open several parallel TCP connections (L02 p.47). Both formulas are derived here with the same assumptions as the table.

    - **Persistent, one request at a time** (the client waits for each object before requesting the next): each referenced object costs one RTT plus its transmission time,

        $$
        \left(2\,\text{RTT} + \frac{L}{R}\right) + N\left(\text{RTT} + \frac{L}{R}\right) .
        $$

    - **Non-persistent with $N$ parallel connections**: after the base file, the client opens $N$ connections at once. All of them pay the same 2 RTTs together, and the objects share the server's link of rate $R$, so their transmission still takes $N L/R$ in total:

        $$
        \left(2\,\text{RTT} + \frac{L}{R}\right) + 2\,\text{RTT} + N\frac{L}{R} .
        $$

**Example 2.** A web page is a base HTML file that references 6 images. Every object (the base file and each image) is 250,000 bits. The server sends at 10 Mb/s (1 Mb/s $= 10^6$ b/s) and the RTT between client and server is 60 ms. Request messages are small enough that their transmission time can be ignored; there is no other traffic. Give times in ms from the moment the user enters the URL.

(a) Find one object's transmission time and its response time with non-persistent HTTP.

(b) Find the page response time with non-persistent HTTP, one connection at a time.

(c) Find the page response time with persistent HTTP, the client requesting all 6 images as soon as it has parsed the base file.

(d) Using the formulas in the box above, find the page response time with persistent HTTP but one request at a time, and with non-persistent HTTP and 6 parallel connections.

(e) Rank the four schemes. What does persistence save in (c) compared with (b)?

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

    (d) One request at a time: $145 + 6\,(60 + 25) = 145 + 510 = 655$ ms. Six parallel connections: $145 + 2 \times 60 + 6 \times 25 = 145 + 120 + 150 = 415$ ms.

    (e) Persistent with requests at once (355) < parallel non-persistent (415) < persistent one at a time (655) < non-persistent serial (1015). All four spend the same $7 \times 25 = 175$ ms transmitting; the difference is round trips. Serial non-persistent pays $7 \times 2 = 14$ RTTs ($840$ ms); (c) pays only $3$ RTTs ($180$ ms).

    Check: (b) and (c) both include $175$ ms of transmission, and $840 + 175 = 1015$, $180 + 175 = 355$. ✓

## HTTP messages

HTTP has two kinds of message, **request** and **response**, both in readable ASCII (L02 p.23).

**Request message** (L02 pp.23–24): a **request line** (method, URL, version), then **header lines** (`name: value`), then a blank line, then an optional **body**. Every line ends with a carriage return and line feed, `\r\n`; a line containing only `\r\n` marks the end of the headers.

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
| **GET** | asks for the object at the URL. It can also carry user input in the URL after a `?`, e.g. `www.example.com/search?router&buffer` |
| **POST** | sends user input (e.g. a web form) to the server in the **body** of the request |
| **HEAD** | asks for **only the headers** that a GET for the same URL would return, without the object |
| **PUT** | uploads a new object to the server, **completely replacing** whatever is at that URL with the body of the request |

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

HTTP is stateless, but sites want to remember a user between requests (a shopping cart, a login). **Cookies** do this with four components (L02 p.28):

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
    Note over B: cookie file now holds shop.example 5521
    B->>S: usual HTTP request + Cookie: 5521
    S->>D: look up 5521
    S-->>B: response tailored to user 5521
    Note over B,S: three days later
    B->>S: usual HTTP request + Cookie: 5521
    S->>D: look up 5521
    S-->>B: response tailored to user 5521
```

*Cookie exchange, redrawn after L02 p.29: the ID is created once and then carried in every request.*

**Tracking** (L02 pp.30–34):

- A **first-party cookie** comes from the site you chose to visit. It tracks your behaviour on that site.
- A **third-party cookie** comes from a site you did not choose to visit, typically an ad network whose ad is embedded in the page. The ad request carries a referrer header naming the page you are on, plus the ad network's own cookie, so the network can follow you **across every site that carries its ads** and return targeted ads. The tracking can be invisible (an invisible link instead of a visible ad).
- Firefox and Safari block third-party cookies by default.

Under the EU **GDPR**, cookies that can identify a person are **personal data**, and the user must have explicit control over whether they are allowed (L02 p.35).

## Web caches

A **web cache** (or **proxy server**) satisfies client requests without involving the origin server (L02 pp.36–37). The browser is configured to send all its HTTP requests to the cache:

- if the object is in the cache, the cache returns it;
- otherwise the cache requests it from the origin server, stores a copy, and returns it to the client.

The cache is a **server** to the requesting client and a **client** to the origin server. The origin server says in its response headers how long an object may be cached.

**Why cache** (L02 p.37): the cache is closer to the client, so response time drops; it cuts traffic on an institution's access link; and because the Internet is full of caches, content providers with little capacity can still deliver content well.

```mermaid
flowchart TB
    O["origin servers"] --- P(("public Internet"))
    P --- RO["router on the ISP side"]
    RO ---|"access link, rate R_a: the bottleneck"| RI["institutional router"]
    RI ---|"LAN, e.g. 1 Gb/s"| H["clients (browsers)"]
    RI ---|"LAN"| WC["local web cache (optional)"]
```

*The institutional network of L02 pp.38–41, redrawn. A request that misses the cache goes out over the access link and its object comes back over it; the requests are small, so only the returning objects count toward the access link's load.*

**The calculation** (L02 pp.38–41). Let objects be $L$ bits, the browsers' average request rate be $a$ requests/s, and the access link rate be $R_a$.

1. Average data rate to the browsers: $aL$ bits/s.
2. **Access-link utilisation** without a cache: $\rho = aL / R_a$. This is the traffic intensity $La/R$ of [N2](n02-delay-throughput.md). Near 1, queueing delay on the access link becomes huge (the slide's 0.97 gives delays of "minutes"). LAN utilisation is $aL$ divided by the LAN rate, tiny for a fast LAN.
3. End-to-end delay = Internet delay (router to origin and back) + access-link delay + LAN delay.
4. **Option 1, a faster access link** (L02 p.39): $\rho$ drops in proportion to the rate and the access-link delay falls to milliseconds, but **every** request still pays the full Internet delay. It is expensive.
5. **Option 2, a cache with hit rate $h$** (L02 pp.40–41): only the misses, a fraction $1 - h$, cross the access link:

    $$
    \rho_{\text{cache}} = \frac{(1 - h)\,aL}{R_a} ,
    $$

    and the average delay is a weighted average of the two kinds of request:

    $$
    \bar{d} = (1 - h)\,d_{\text{origin}} + h\,d_{\text{cache}} ,
    $$

    where $d_{\text{origin}}$ is the Internet delay plus a now-small access-link delay and $d_{\text{cache}}$ is a few ms over the LAN.

The surprise on L02 p.41: a cheap cache gives a **lower** average delay than the expensive faster link, because hits skip the Internet delay entirely.

**Example 3.** An institution's LAN runs at 1 Gb/s and connects to its ISP through a 20 Mb/s access link (1 Mb/s $= 10^6$ b/s). Browsers request, on average, 36 objects per second from origin servers, each object 500,000 bits. The Internet delay (from the institutional router to an origin server and back) is 1.5 s. Ignore request-message traffic.

(a) Find the average data rate to the browsers, the access-link utilisation and the LAN utilisation. What can you say about the average delay?

(b) The access link is upgraded to 200 Mb/s. Find the new utilisation and roughly the average delay.

(c) Instead, keep the 20 Mb/s link and install a cache with hit rate 0.35. Find the data rate on the access link and its utilisation. Assume that at this utilisation a request served by an origin server takes 1.52 s in total, and a cache hit takes 10 ms. Find the average delay.

(d) What is the smallest hit rate that keeps the 20 Mb/s access link at or below 70% utilisation?

(e) Which is better for average delay, (b) or (c), and why?

??? success "Solution"
    (a) $aL = 36 \times 500000 = 18 \times 10^6$ b/s $= 18$ Mb/s. Access link: $\rho = 18/20 = 0.9$. LAN: $18 / 1000 = 0.018$. At $\rho = 0.9$ the access link's queueing delay is large and growing steeply ([N2](n02-delay-throughput.md)), so the average delay is 1.5 s **plus** a large access-link delay.

    (b) $\rho = 18 / 200 = 0.09$. The access-link delay drops to milliseconds, so the average delay is about $1.5$ s: almost all Internet delay.

    (c) Misses: $(1 - 0.35) \times 18 = 0.65 \times 18 = 11.7$ Mb/s on the access link, so

    $$
    \rho_{\text{cache}} = \frac{11.7}{20} = 0.585 .
    $$

    $$
    \bar{d} = 0.65 \times 1.52 + 0.35 \times 0.01 = 0.988 + 0.0035 = 0.9915 \approx 0.99 \text{ s}.
    $$

    (d) Need $(1 - h) \times 0.9 \le 0.7$, so $1 - h \le 7/9$ and $h \ge 2/9 \approx 0.222$.

    (e) The cache, (c): about 0.99 s against about 1.5 s. The faster link removes the access-link queueing but every request still crosses the Internet; with the cache, 35% of requests never leave the LAN, and the remaining load is low enough that the access link queues only briefly.

    Check: in (d), $h = 2/9$ gives $(7/9)(18) = 14$ Mb/s, and $14/20 = 0.7$. ✓

## Conditional GET

A browser keeps its own cache too. **Conditional GET** stops the server from resending an object the browser already has in an up-to-date copy, saving the transmission delay and the network capacity (L02 p.42):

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

*Conditional GET, after L02 p.42 (the slide's responses say HTTP/1.0; the mechanism is the same in HTTP/1.1).*

**Example 4.** A browser has a cached copy of a 2,000,000-bit image, fetched on 1 November. It reopens the page over an already-open persistent connection. The server sends at 10 Mb/s (1 Mb/s $= 10^6$ b/s), the RTT is 50 ms, and request and 304 messages are small enough that their transmission time can be ignored.

(a) What header line does the browser add, and what does the server send if the image has not changed since 1 November?

(b) How long does the browser wait for an answer in that case?

(c) How long would it wait if the image had changed?

(d) How much time and how many bits on the server's link did the 304 save?

??? success "Solution"
    (a) `If-modified-since:` followed by the 1 November date of its copy. The server answers `304 Not Modified` and sends no object (L02 p.42).

    (b) One request and one short response: one RTT, $50$ ms. The browser then shows its cached copy.

    (c) `200 OK` with the image: $\text{RTT} + L/R = 50 + 2000000 / (10 \times 10^6) \text{ s} = 50 + 200 = 250$ ms.

    (d) The whole transmission time, $200$ ms, and $2,000,000$ bits that never crossed the link.

    Check: $250 - 50 = 200$ ms $= L/R$, exactly what not sending the object saves. ✓

## HTTP/2, HTTP/3 and QUIC

HTTP/1.1 lets the client send several GETs **pipelined** over one TCP connection, but the server answers them **in order** (first-come first-served). A small object requested after a large one must wait for the whole large object: **head-of-line (HOL) blocking**. And when a TCP segment is lost, its retransmission stalls every object behind it (L02 p.43).

**HTTP/2** (RFC 7540, 2015) keeps HTTP/1.1's methods, status codes and most header fields, but gives the server more freedom (L02 p.44):

- it sends objects in an order set by **client-specified priorities**, not necessarily FCFS;
- it can **push** objects the client has not yet requested;
- it **divides objects into frames** and interleaves the frames of different objects, which mitigates HOL blocking.

L02 pp.45–46 shows a large object $O_1$ requested before three small ones. Under HTTP/1.1, $O_2$, $O_3$ and $O_4$ all wait behind $O_1$. Under HTTP/2 the small objects arrive quickly and $O_1$ is only slightly delayed.

| | HTTP/1.1 | HTTP/2 |
|---|---|---|
| Unit the server schedules | whole objects | frames of objects |
| Order | the order of the requests (FCFS) | client priorities; frames interleaved |
| Small object behind a large one | waits for all of the large one | finishes early |
| Lost TCP segment | stalls all objects | **still** stalls all objects (one TCP connection) |

**What HTTP/2 does not fix** (L02 p.47): it still runs over a single TCP connection, so loss recovery still stalls all object transmissions, and browsers still have an incentive to open several parallel TCP connections. Plain TCP also has no security. **HTTP/3** adds security and per-object error and congestion control over **UDP**, using **QUIC** (Quick UDP Internet Connections): an application-layer protocol on top of UDP, deployed on many Google servers and apps. The stack becomes HTTP/3 over QUIC (which includes the TLS security) over UDP over IP, instead of HTTP/2 over TLS over TCP over IP (L02 p.48).

**Example 5.** Over one connection, a client requests a 9 Mbit video clip $O_1$ and then three 0.5 Mbit images $O_2$, $O_3$, $O_4$. The server's link runs at 10 Mb/s (1 Mb/s $= 10^6$ b/s). Measure times from when the server starts sending, and ignore propagation and headers.

(a) HTTP/1.1, objects sent whole in request order: when does each object finish? What is the average completion time?

(b) HTTP/2: the server cuts every object into 0.1 Mbit frames and sends one frame of each unfinished object in turn ($O_1, O_2, O_3, O_4, O_1, \dots$). When does each object finish? Average completion time?

(c) Compare. When does the last bit leave the server in each case, and why?

??? success "Solution"
    (a) Transmission times: $O_1$ $9/10 = 0.9$ s $= 900$ ms; each image $0.5/10 = 50$ ms. Finishing times: $O_1$ at $900$, $O_2$ at $950$, $O_3$ at $1000$, $O_4$ at $1050$ ms. Average $(900 + 950 + 1000 + 1050)/4 = 975$ ms.

    (b) A frame takes $0.1/10 = 10$ ms. Each image is 5 frames; $O_1$ is 90. While all four are active, one round of four frames takes 40 ms, so after 4 rounds ($160$ ms) each image has one frame left. In round 5, $O_1$ goes at 160–170, then the images' last frames end at $O_2$: 180, $O_3$: 190, $O_4$: 200 ms. $O_1$ has $90 - 5 = 85$ frames left, sent alone: $200 + 85 \times 10 = 1050$ ms. Average $(1050 + 180 + 190 + 200)/4 = 405$ ms.

    (c) The last bit leaves at 1050 ms in both: the link sends the same $10.5$ Mbit at the same rate. HTTP/2 only changes the **order**. The three small objects finish about 5 times sooner, while the large one is delayed by 150 ms, the small objects' total transmission time: the trade shown on L02 p.46. The average completion time drops from 975 to 405 ms.

    Check: total $9 + 3 \times 0.5 = 10.5$ Mbit at 10 Mb/s $= 1.05$ s in both schemes. ✓

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"An online game sends each player update over TCP. Because TCP retransmits lost segments and controls congestion, every update is guaranteed to reach the other player within 50 ms. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"TCP provides reliability but no timing guarantee (L02 p.12): an update can wait in a congested router queue, or wait for a retransmission, well past 50 ms."},
  {"type":"mcq","q":"Which of these services does TCP provide and UDP does not?","options":["A guaranteed minimum throughput","Flow control, so the sender won't overwhelm the receiver","A bound on end-to-end delay","Encryption of the application's data"],"answer":1,"why":"TCP offers reliable transport, flow control, congestion control and connection setup; neither TCP nor UDP offers timing, minimum-throughput or security guarantees (L02 p.12)."},
  {"type":"mcq","q":"A client wants to see the headers a server would return for a URL, without downloading the object itself. Which HTTP method should it use?","options":["GET","POST","PUT","HEAD"],"answer":3,"why":"HEAD requests only the header lines that a GET for the same URL would return (L02 p.25); PUT would replace the object at that URL."},
  {"type":"num","q":"A page is a base HTML file plus 4 referenced images. Each object takes 5 ms to transmit, the RTT is 30 ms, and request messages take negligible time to transmit. With non-persistent HTTP and one TCP connection at a time, what is the page response time, in ms?","answer":325,"unit":"ms","rtol":0,"atol":0.5,"why":"Each of the 5 objects costs \\(2\\,\\text{RTT} + L/R = 60 + 5 = 65\\) ms, so \\(5 \\times 65 = 325\\) ms (generalising L02 p.21)."},
  {"type":"num","q":"Same page as before (base file plus 4 images, 5 ms to transmit each object, RTT 30 ms), now with persistent HTTP: the client requests all 4 images back to back as soon as it has parsed the base file. What is the page response time, in ms?","answer":115,"unit":"ms","rtol":0,"atol":0.5,"why":"Base file \\(2(30) + 5 = 65\\) ms, then one RTT for all four requests plus four transmission times: \\(65 + 30 + 4 \\times 5 = 115\\) ms (generalising L02 p.22)."},
  {"type":"num","q":"Browsers on a campus request 1-Mbit objects at an average of 40 per second (1 Mb/s = \\(10^6\\) b/s) over a 50 Mb/s access link. A web cache with hit rate 0.3 is installed. What is the access-link utilisation?","answer":0.56,"why":"Only misses cross the access link: \\(0.7 \\times 40 = 28\\) Mb/s, and \\(28/50 = 0.56\\) (the method of L02 p.41)."},
  {"type":"num","q":"With a cache of hit rate 0.3, a request served by an origin server takes 1.2 s and a cache hit takes 10 ms. What is the average delay per request, in seconds?","answer":0.843,"unit":"s","why":"\\(\\bar{d} = 0.7 \\times 1.2 + 0.3 \\times 0.01 = 0.84 + 0.003 = 0.843\\) s, a weighted average over misses and hits (L02 p.41)."},
  {"type":"mcq","q":"A browser sends a GET with an If-modified-since line, and the object has not changed since that date. What is the server's status line?","options":["200 OK, with the object","301 Moved Permanently","304 Not Modified, with no object","404 Not Found"],"answer":2,"why":"If the browser's cached copy is up to date, the server replies 304 Not Modified and sends no object, saving the transmission delay (L02 p.42)."},
  {"type":"open","q":"HTTP is stateless, yet a shopping site recognises you when you come back a week later. Explain how, naming the four components of the cookie mechanism, and say what a third-party cookie adds.","model":"On the first visit the site creates a unique ID and an entry for it in its back-end database, and returns the ID in a Set-cookie header line of the HTTP response. The browser stores it in its cookie file and includes it in a Cookie header line of every later request to that site, so the site looks up the ID and takes a cookie-specific action (L02 pp.28–29). The four components are those two header lines, the cookie file on the user's host and the back-end database. A third-party cookie is set by a site the user did not choose to visit, such as an ad network whose content is embedded in many pages; it lets that network follow the user across all those sites (L02 pp.31–34)."},
  {"type":"open","q":"Explain head-of-line blocking in HTTP/1.1, how HTTP/2 reduces it, and what HTTP/3 fixes that HTTP/2 cannot.","model":"HTTP/1.1 answers pipelined requests on one TCP connection in request order, so a small object requested after a large one waits for the whole large object (L02 p.43). HTTP/2 cuts objects into frames and interleaves the frames according to client priorities, so small objects finish early and the large one is only slightly delayed (L02 pp.44–46). But HTTP/2 still uses one TCP connection, so a lost segment stalls every object until it is retransmitted; HTTP/3 runs over QUIC on UDP, with per-object error and congestion control and built-in security, so a loss need not stall the other objects (L02 pp.47–48)."},
  {"type":"open","q":"An institution's access link runs at 95% utilisation. Explain why installing a web cache can give a lower average delay than buying an access link 100 times faster.","model":"At 95% utilisation the access link's queueing delay is huge, since delay grows steeply as utilisation approaches 1 (L02 p.38). A 100-times-faster link makes the utilisation tiny and removes the queueing, but every request still pays the full Internet delay to the origin server (L02 p.39). A cache with hit rate h serves a fraction h of requests over the LAN in milliseconds and leaves only (1 − h) of the traffic on the access link, which lowers its utilisation enough that its queueing becomes small. The average delay (1 − h) d_origin + h d_cache is then below the Internet delay itself, and the cache is cheaper (L02 p.41)."}
]
</script>
