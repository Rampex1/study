# N4. Email and DNS

*Lecture 2 (L02), Network applications, pp. 49–72*

Two more application-layer protocols, both client-server like HTTP in [N3](n03-http.md) and both running on the transport services described there. Email moves a message through a chain of servers, and the interesting question is which protocol carries it on each hop and who starts each transfer. DNS turns names into IP addresses; it is a distributed database whose lookup time and message count depend on how the query travels through the hierarchy and on what is already cached.

## Email: the three components

Email has three major components (L02 pp.50–51):

- **User agents** ("mail readers"): the programs people use to compose, edit and read messages, such as Outlook or a phone's mail app.
- **Mail servers**: each holds a **mailbox** of incoming messages for each of its users and a **message queue** of outgoing messages waiting to be sent.
- **SMTP**, the simple mail transfer protocol, which moves messages **between mail servers**. On each transfer the sending server acts as the SMTP **client** and the receiving server as the SMTP **server**, so a mail server plays both roles.

```mermaid
flowchart LR
    UA1["sender's user agent"] -->|"SMTP"| MS1["sender's mail server<br/>(outgoing message queue)"]
    MS1 -->|"SMTP over TCP, port 25"| MS2["receiver's mail server<br/>(user mailboxes)"]
    MS2 -->|"IMAP or HTTP"| UA2["receiver's user agent"]
```

*The mail system, redrawn after L02 pp.50 and 56. SMTP pushes the message as far as the receiver's mail server; the receiver's user agent then pulls it with a mail access protocol.*

## SMTP

SMTP (RFC 5321) has these properties (L02 p.52):

- It runs over **TCP**, for reliable transfer, and the receiving mail server listens on **port 25**.
- Transfer is **direct**: the sending server, acting as the client, connects straight to the receiving server, with no intermediate mail servers.
- A transfer has **three phases**: handshaking (the greeting), transfer of the messages, and closure.
- Like HTTP, it is a **command/response** protocol. Commands are ASCII text; each response is a status code and a phrase.

The timeline on L02 p.52 shows the order. The client opens a TCP connection, which takes one RTT. The server then sends its `220` greeting. The client says `HELO` and gets `250 Hello` back, and only then do the message transfers begin.

**A sample dialogue** (the pattern of L02 p.54, with new names). `C:` lines are sent by the client (the sending mail server, `maple.ca`); `S:` lines by the server (`birch.org`).

```text
S: 220 birch.org
C: HELO maple.ca
S: 250 Hello maple.ca, pleased to meet you
C: MAIL FROM: <priya@maple.ca>
S: 250 priya@maple.ca... Sender ok
C: RCPT TO: <tom@birch.org>
S: 250 tom@birch.org ... Recipient ok
C: DATA
S: 354 Enter mail, end with "." on a line by itself
C: Lab meeting moved to 3 pm.
C: Bring the scope traces.
C: .
S: 250 Message accepted for delivery
C: QUIT
S: 221 birch.org closing connection
```

| Command (client) | What it does | Server's reply in the dialogue |
|---|---|---|
| (none: the connection opens) | | `220` service ready, with the server's name |
| `HELO <client domain>` | greeting: introduces the sending server | `250` Hello |
| `MAIL FROM: <address>` | names the sender | `250` Sender ok |
| `RCPT TO: <address>` | names the recipient | `250` Recipient ok |
| `DATA` | announces the message | `354`: send the message, end it with a line holding only `.` |
| message lines, then `.` | the message itself; the lone `.` ends it | `250` Message accepted |
| `QUIT` | closure | `221` closing connection |

**SMTP compared with HTTP** (L02 p.55):

| | HTTP | SMTP |
|---|---|---|
| Direction | **client pull**: the client asks for an object | **client push**: the client sends a message to the server |
| Interaction | ASCII command/response, status codes | the same |
| Several objects | each object in its own response message | several objects in one **multipart** message |

Two more SMTP rules from the same slide: SMTP uses **persistent** connections, so one TCP connection can carry several messages to the same server, and the message (header and body) must be **7-bit ASCII**. The server finds the end of a message by looking for `CRLF.CRLF`, a line holding only a period.

## Alice sends a message to Bob

L02 p.53 traces one message in six steps. Alice writes to `bob@someschool.edu`:

```mermaid
sequenceDiagram
    participant A as Alice's user agent
    participant AS as Alice's mail server
    participant BS as Bob's mail server
    participant B as Bob's user agent
    Note over A: 1. Alice composes the message to bob@someschool.edu
    A->>AS: 2. SMTP, message goes into Alice's server's message queue
    AS->>BS: 3. the SMTP client side opens a TCP connection to Bob's server
    AS->>BS: 4. SMTP, Alice's message is sent over that connection
    Note over BS: 5. Bob's server puts the message in Bob's mailbox
    B->>BS: 6. Bob's user agent asks for his mail (IMAP or HTTP)
    BS-->>B: the message is delivered from the mailbox
```

*Alice to Bob, redrawn after L02 p.53. The only arrow Bob's side starts is step 6; everything before it is pushed by Alice's side.*

**Retrieving mail.** SMTP only delivers and stores the message on the **receiver's server**. Bob's user agent gets it from there with a **mail access protocol** (L02 p.56):

- **IMAP** (Internet Mail Access Protocol, RFC 3501). Messages stay stored on the server, and IMAP provides retrieval, deletion and folders of the stored messages.
- **HTTP** (webmail such as Gmail). The user talks HTTP to a web interface. Behind it the provider uses SMTP to send and IMAP (or POP) to retrieve.

So the protocols along the path are SMTP, then SMTP, then IMAP or HTTP. The first two hops are **pushes**: the sender's side opens the connection and sends. The last hop is a **pull**: the receiver's user agent opens the connection and asks.

**Example 1.** Priya (`priya@maple.ca`) uses a desktop mail client to send a message to Tom (`tom@birch.org`), who reads his mail in a web browser through his provider's webmail. Assume the RTT between the two mail servers is 30 ms, that each SMTP command waits for the server's reply before the next one is sent, that the server sends its `220` greeting as soon as the TCP connection is set up, and that every message is small enough that its transmission time can be ignored.

(a) List each hop the message takes from Priya's screen to Tom's screen. For each, give the protocol, the side that opens the connection, and whether it is a push or a pull.

(b) Which hop uses TCP port 25 on the receiving machine, and why does Priya's client not send straight to Tom's computer?

(c) Write the commands Maple's server sends on the server-to-server hop, in order. How many replies does Birch's server send?

(d) Using the timeline of L02 p.52, how long after Maple's server starts the TCP connection does it receive `250 Message accepted`? How long until it receives `221`?

??? success "Solution"
    (a) Three hops (L02 pp.53, 56):

    | Hop | Protocol | Opened by | Push or pull |
    |---|---|---|---|
    | Priya's user agent → Maple's mail server | SMTP | Priya's user agent | push |
    | Maple's mail server → Birch's mail server | SMTP over TCP | Maple's server (the SMTP client) | push |
    | Birch's mail server → Tom's browser | HTTP (webmail) | Tom's browser | pull |

    (b) The server-to-server hop. Birch's mail server listens on port 25 (L02 p.52). Tom's computer is not the destination: SMTP stores the message in Tom's mailbox on his mail server, which is always on, and Tom pulls it later (L02 p.56). Until the transfer succeeds, the message waits in Maple's outgoing queue (L02 p.51).

    (c) `HELO maple.ca`, `MAIL FROM: <priya@maple.ca>`, `RCPT TO: <tom@birch.org>`, `DATA`, the message lines ending with a line holding only `.`, and `QUIT`. Birch's server sends 7 replies: `220`, `250`, `250`, `250`, `354`, `250`, `221` (the pattern of L02 p.54).

    (d) Derived from the timeline of L02 p.52. The TCP setup takes 1 RTT. The client's last setup segment then takes half an RTT to arrive, and the `220` greeting takes half an RTT to return, so `220` arrives at 2 RTT. After that, every exchange costs one RTT: `HELO`, `MAIL FROM`, `RCPT TO`, `DATA`, then the message with its `.`, which is answered by `250 Message accepted`. That is 5 more exchanges:

    $$
    (2 + 5)\,\text{RTT} = 7 \times 30 = 210 \text{ ms}.
    $$

    `QUIT` and `221` add one more RTT: $8 \times 30 = 240$ ms.

    Check: the client sends 6 things after the greeting (5 commands and the message), and each costs one RTT: $2 + 6 = 8$ RTT, the same as the count above. ✓

## DNS: what it does and why it is distributed

Hosts and routers are addressed by 32-bit **IP addresses**, but people use **names** such as `cs.umass.edu`. The **Domain Name System** maps between the two (L02 p.58). It is:

- a **distributed database**, implemented in a hierarchy of many **name servers**;
- an **application-layer protocol** that hosts and name servers use to resolve names. A core Internet function is implemented at the application layer, at the network's edge.

**Services** (L02 p.59):

- hostname-to-IP-address translation;
- **host aliasing**: a host with a complicated **canonical** name can have simpler **alias** names;
- **mail server aliasing**;
- **load distribution**: a replicated web server has many IP addresses for one name.

**Why not one central DNS server?** (L02 p.59). It would be a single point of failure. It would have to carry an enormous traffic volume: the slide quotes 600 billion queries per day for Comcast's DNS servers alone. It would be far from most clients, and maintaining it would be hard. In short, **it doesn't scale**. DNS handles many trillions of queries a day, with far more reads than writes, and almost every Internet transaction uses it, so milliseconds count. It is run by millions of organisations, each responsible for its own records, and it must be "bulletproof" (L02 p.60).

## The DNS hierarchy

```mermaid
flowchart TB
    R["Root DNS servers"] --> COM[".com TLD servers"]
    R --> ORG[".org TLD servers"]
    R --> CA[".ca TLD servers"]
    COM --> A1["shopco.com<br/>authoritative servers"]
    COM --> A2["videoco.com<br/>authoritative servers"]
    ORG --> A3["birch.org<br/>authoritative servers"]
    CA --> A4["maple.ca<br/>authoritative servers"]
```

*Root, top-level domain (TLD) and authoritative levels, redrawn after L02 p.61 with new names. As a first approximation, a client looking up `www.shopco.com` asks a root server for a .com server, asks that .com server for a shopco.com server, and asks that server for the address.*

| Level | What it holds | Notes (L02 pp.62–64) |
|---|---|---|
| **Root** | where to find each TLD's servers | the contact of last resort for name servers that cannot resolve a name. There are 13 logical root "servers", each replicated many times. ICANN manages the root domain; DNSSEC adds authentication and message integrity |
| **Top-level domain (TLD)** | where to find each organisation's authoritative servers | .com, .org, .net, .edu, .aero, .jobs, .museums and the country domains (.ca, .uk, .fr, .cn, .jp). Network Solutions runs .com and .net; Educause runs .edu |
| **Authoritative** | the organisation's own name-to-address mappings | run by the organisation or a service provider |

**The local DNS server** (L02 p.65). A host sends every DNS query to its **local** DNS server, which each ISP provides. The local server answers from its **cache** of recent translations (possibly out of date), or it forwards the request into the hierarchy. It does **not strictly belong** to the hierarchy.

## Iterated and recursive queries

In both examples on the slides, a host at `engineering.nyu.edu` wants the address of `gaia.cs.umass.edu`. Below, the same patterns use new names: host `pc7.eng.maple.ca`, local server `dns.maple.ca`, and the name to look up `files.cs.birch.org`, whose authoritative server is `dns.birch.org`.

**Iterated query** (L02 p.66). Each server contacted replies with the **name of the next server to contact**: "I don't know this name, but ask this server". The local server does all the asking.

```mermaid
sequenceDiagram
    participant H as host pc7.eng.maple.ca
    participant L as local DNS dns.maple.ca
    participant R as root server
    participant T as .org TLD server
    participant A as authoritative dns.birch.org
    H->>L: 1. query files.cs.birch.org
    L->>R: 2. query
    R-->>L: 3. referral, ask the .org TLD server
    L->>T: 4. query
    T-->>L: 5. referral, ask dns.birch.org
    L->>A: 6. query
    A-->>L: 7. answer, the IP address
    L-->>H: 8. answer, the IP address
```

*Iterated resolution, numbered as on L02 p.66: 8 messages. The root, TLD and authoritative servers each answer once and keep no state about the request.*

**Recursive query** (L02 p.67). Each server contacted takes on the **burden** of resolving the name and returns the final answer. The request travels down the hierarchy and the answer comes back up the same chain.

```mermaid
sequenceDiagram
    participant H as host pc7.eng.maple.ca
    participant L as local DNS dns.maple.ca
    participant R as root server
    participant T as .org TLD server
    participant A as authoritative dns.birch.org
    H->>L: 1. query files.cs.birch.org
    L->>R: 2. query
    R->>T: 3. query
    T->>A: 4. query
    A-->>T: 5. answer
    T-->>R: 6. answer
    R-->>L: 7. answer
    L-->>H: 8. answer
```

*Recursive resolution, numbered as on L02 p.67: also 8 messages, but the root and TLD servers must each hold the request until the answer returns. Hence the slide's question about heavy load at the upper levels of the hierarchy.*

In the iterated figure, message 1 still asks the local server for a **final** answer, and the local server then iterates on the host's behalf.

| | Iterated | Recursive |
|---|---|---|
| A contacted server replies with | the name of the next server to ask | the final answer |
| Who does the work | the local DNS server | every server along the chain |
| Messages, nothing cached | 8 | 8 |
| Load on root and TLD | one short reply each | each holds the request until the answer returns |

**Lookup time** (derived). Ignore processing and transmission times, so each request–reply pair costs the RTT between the two servers involved. Let $\text{RTT}_{XY}$ be the RTT between X and Y, with H the host, L the local server, R the root, T the TLD server and A the authoritative server. Then:

$$
T_{\text{iter}} = \text{RTT}_{HL} + \text{RTT}_{LR} + \text{RTT}_{LT} + \text{RTT}_{LA},
\qquad
T_{\text{rec}} = \text{RTT}_{HL} + \text{RTT}_{LR} + \text{RTT}_{RT} + \text{RTT}_{TA}.
$$

In the iterated case every pair includes the local server. In the recursive case, each link of the chain H–L–R–T–A is crossed once down and once back up.

## Caching and TTL

Once **any** name server learns a mapping, it **caches** it and returns it immediately to later queries (L02 p.68):

- Caching improves response time.
- Each cache entry **times out** after its **TTL** (time to live).
- **TLD servers are typically cached** in local name servers, so the root is rarely contacted.
- Cached entries can be **out of date**. If a host changes its IP address, the change may not be known Internet-wide until every TTL has expired. DNS is **best-effort** name-to-address translation.

What caching saves, in the iterated pattern (derived from L02 pp.66–68):

| What the local server has cached | Messages | Lookup time |
|---|---|---|
| nothing | 8 | $\text{RTT}_{HL} + \text{RTT}_{LR} + \text{RTT}_{LT} + \text{RTT}_{LA}$ |
| the TLD server's address | 6 (the root is skipped) | $\text{RTT}_{HL} + \text{RTT}_{LT} + \text{RTT}_{LA}$ |
| the TLD server and the authoritative server's address | 4 | $\text{RTT}_{HL} + \text{RTT}_{LA}$ |
| the answer itself | 2 | $\text{RTT}_{HL}$ |

**Example 2.** A host on a campus network looks up `files.cs.birch.org` through its local DNS server. Ignore processing and transmission times. The RTTs are:

| Pair | RTT |
|---|---|
| host ↔ local DNS server | 4 ms |
| local DNS server ↔ root server | 50 ms |
| local DNS server ↔ .org TLD server | 40 ms |
| local DNS server ↔ authoritative server | 70 ms |
| root server ↔ .org TLD server | 30 ms |
| .org TLD server ↔ authoritative server | 60 ms |

Nothing is cached at first.

(a) With iterated resolution (the pattern of L02 p.66), how many DNS messages are sent, and how long does the lookup take?

(b) Repeat (a) with recursive resolution (the pattern of L02 p.67).

(c) The local server now has the .org TLD server's address cached, but not the answer. Repeat (a) and (b).

(d) After the iterated, uncached lookup of (a), the browser fetches one small object from `files.cs.birch.org` over non-persistent HTTP ([N3](n03-http.md)). The RTT to that web server is 80 ms, and the object's transmission time is negligible. When does the object arrive, counted from the start of the DNS lookup?

(e) A minute later, another host on the campus looks up the same name. The answer is still cached at the local server. How many messages are sent, and how long does the lookup take?

??? success "Solution"
    (a) 8 messages (L02 p.66). Every request–reply pair involves the local server:

    $$
    T = 4 + 50 + 40 + 70 = 164 \text{ ms}.
    $$

    (b) Also 8 messages (L02 p.67), but the chain runs host → local → root → TLD → authoritative and back:

    $$
    T = 4 + 50 + 30 + 60 = 144 \text{ ms}.
    $$

    Recursive is faster here only because the root–TLD and TLD–authoritative RTTs happen to be shorter than the local server's RTTs to those servers.

    (c) The root is skipped, so 6 messages in each case. Iterated: $4 + 40 + 70 = 114$ ms. Recursive, with the local server sending straight to the TLD server: $4 + 40 + 60 = 104$ ms.

    (d) DNS takes $164$ ms. Then non-persistent HTTP takes $2\,\text{RTT}$ for the TCP setup and the request–response (L02 p.21):

    $$
    164 + 2 \times 80 = 324 \text{ ms}.
    $$

    (e) Only messages 1 and 8: 2 messages and $4$ ms. The local server answers from its cache (L02 p.65).

    Check: caching the TLD server saved exactly the root RTT in the iterated case, $164 - 114 = 50$ ms, and 2 messages (2 and 3). ✓

## DNS records

DNS stores **resource records** (RRs) of the form `(name, value, type, ttl)` (L02 p.69):

| Type | `name` is | `value` is | Example |
|---|---|---|---|
| **A** | a hostname | its IP address | `(www.birch.org, 203.0.113.7, A)` |
| **NS** | a domain, e.g. `birch.org` | the hostname of an authoritative name server for that domain | `(birch.org, dns.birch.org, NS)` |
| **CNAME** | an alias | the **canonical** (real) name. On the slide, `www.ibm.com` is really `servereast.backup2.ibm.com` | `(shop.birch.org, web2.east.birch.org, CNAME)` |
| **MX** | a domain | the name of the domain's **SMTP mail server** | `(birch.org, mail.birch.org, MX)` |

The `ttl` field says how long a cache may keep the record.

**Getting a new domain into DNS** (L02 p.72). A new company registers its name with a **registrar**, giving the names and IP addresses of its primary and secondary authoritative name servers. The registrar inserts **two records into the TLD server**: an NS record (domain → the name server's hostname) and an A record (that name server's hostname → its IP address). The company then runs its authoritative server at that address, holding an A record for its web server and an MX record for its domain.

**Example 3.** A start-up registers `lumenlabs.com`. Its authoritative name server is `ns1.lumenlabs.com` at 198.51.100.2. Its web server `web1.lumenlabs.com` is at 198.51.100.20, and it wants `www.lumenlabs.com` to be another name for that server. Its mail server is `mx.lumenlabs.com` at 198.51.100.25.

(a) Which records does the registrar put into the .com TLD servers? Write them as (name, value, type).

(b) Which records does the company's own authoritative server hold for the web and mail services?

(c) Someone at `birch.org` mails `ana@lumenlabs.com`. Which record types does Birch's mail server need, and in what order, before it can open its SMTP connection?

(d) The A record for `web1.lumenlabs.com` has a TTL of 3600 s. A local DNS server caches it at 09:20. The company moves the web server to a new IP address at 10:00. Until what time can that local server's clients still be handed the old address?

??? success "Solution"
    (a) An NS record and the matching A record (the pattern of L02 p.72):

    `(lumenlabs.com, ns1.lumenlabs.com, NS)` and `(ns1.lumenlabs.com, 198.51.100.2, A)`.

    Without the A record, a resolver that learned the name `ns1.lumenlabs.com` would have no address to send its query to.

    (b) `(web1.lumenlabs.com, 198.51.100.20, A)`, `(www.lumenlabs.com, web1.lumenlabs.com, CNAME)`, `(lumenlabs.com, mx.lumenlabs.com, MX)` and `(mx.lumenlabs.com, 198.51.100.25, A)` (L02 p.69).

    (c) First the **MX** record for `lumenlabs.com`, which gives `mx.lumenlabs.com`. Then the **A** record for `mx.lumenlabs.com`, which gives 198.51.100.25. Birch's server then opens a TCP connection to port 25 at that address (L02 pp.52, 69).

    (d) The entry stays in the cache for 3600 s = 60 min after 09:20, so until **10:20**. Between 10:00 and 10:20 its clients get the old, out-of-date address. This is the "best-effort" warning of L02 p.68.

    Check: the change happened 40 min into the 60-min TTL, so the stale window is $60 - 40 = 20$ min. ✓

## DNS messages

Queries and replies have the **same format** (L02 pp.70–71). Each header field is 2 bytes:

| Field | Size | Contents |
|---|---|---|
| identification | 2 bytes | a 16-bit number for the query; the reply carries the **same** number, so the asker can match them |
| flags | 2 bytes | query or reply; recursion desired; recursion available; reply is authoritative |
| # questions | 2 bytes | number of entries in the questions section |
| # answer RRs | 2 bytes | number of RRs in the answers section |
| # authority RRs | 2 bytes | number of RRs in the authority section |
| # additional RRs | 2 bytes | number of RRs in the additional section |
| questions | variable | the name and type fields being asked about |
| answers | variable | RRs that answer the query |
| authority | variable | records for authoritative servers |
| additional info | variable | extra "helpful" records the asker may use, e.g. the A record of a server named in an answer |

The fixed header is therefore $6 \times 2 = 12$ bytes (derived). The "recursion desired" flag is how a query asks for the recursive pattern.

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"In iterated DNS resolution, the root server forwards the query to the TLD server on the local server's behalf. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"In iterated resolution the root server only replies with the name of a TLD server to contact, and the local server sends the next query itself; forwarding down the chain is the recursive pattern (L02 pp.66–67)."},
  {"type":"tf","q":"Bob's user agent receives his mail from his own mail server by SMTP. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"SMTP pushes the message only as far as the receiver's mail server; Bob's user agent pulls it from there with a mail access protocol such as IMAP or HTTP (L02 p.56)."},
  {"type":"mcq","q":"A company wants the name shop.example.com to be an alias for its real server name web3.east.example.com. Which record type maps the alias to the real name?","options":["A","NS","CNAME","MX"],"answer":2,"why":"A CNAME record's name is an alias and its value is the canonical name (L02 p.69); an A record would map a hostname to an IP address."},
  {"type":"mcq","q":"A sending mail server needs to find which host accepts mail for the domain example.org. Which record type does it look up first?","options":["NS","MX","A","CNAME"],"answer":1,"why":"An MX record's value is the name of the SMTP mail server for the domain (L02 p.69); an A lookup on that name then gives its address. NS gives the domain's name server, not its mail server."},
  {"type":"mcq","q":"In an SMTP session, the server has just replied 354 to the client's DATA command. What does the client send next?","options":["RCPT TO with the recipient's address","QUIT","HELO with its own domain","The message lines, ending with a line that holds only a period"],"answer":3,"why":"354 tells the client to send the message and end it with \".\" on a line by itself; the server then replies 250 (L02 pp.54–55)."},
  {"type":"num","q":"A local DNS server already has the TLD server's address cached but not the answer. A host asks it for a name, and the local server resolves it iteratively. How many DNS messages are sent in total, counting the host's query and the final reply?","answer":6,"rtol":0,"atol":0.5,"why":"The uncached iterated lookup uses 8 messages (L02 p.66); the cached TLD server (L02 p.68) removes the query to the root and its reply, leaving 8 − 2 = 6 (derived)."},
  {"type":"num","q":"A host resolves a name recursively (the pattern of L02 p.67), with nothing cached. The RTTs are 2 ms host to local server, 40 ms local server to root, 25 ms root to TLD server and 35 ms TLD server to authoritative server. Ignore processing and transmission times. How long does the lookup take, in ms?","answer":102,"unit":"ms","rtol":0,"atol":0.5,"why":"Each link of the chain host–local–root–TLD–authoritative is crossed once down and once up: 2 + 40 + 25 + 35 = 102 ms (derived from L02 p.67)."},
  {"type":"num","q":"A local DNS server caches an A record whose TTL is 1800 s. Ten minutes later the host named in the record moves to a new IP address. For at most how many more minutes can the local server hand out the old address?","answer":20,"unit":"min","why":"The cached entry lasts its TTL, 1800 s = 30 min, from when it was cached, so it stays for 30 − 10 = 20 more minutes; cached entries may be out of date until their TTL expires (L02 p.68)."},
  {"type":"open","q":"Compare iterated and recursive DNS resolution: who does the work, how many messages are sent when nothing is cached, and why the slides question recursive resolution for the upper levels of the hierarchy.","model":"In iterated resolution, each server contacted replies with the name of the next server to ask, and the local DNS server sends every query itself: host to local, local to root and back, to the TLD server and back, to the authoritative server and back, then local to host, 8 messages (L02 p.66). In recursive resolution, each server contacted takes on the job of resolving the name: the query goes down the chain host, local, root, TLD, authoritative and the answer comes back up, also 8 messages (L02 p.67). The difference is load: with recursion, the root and TLD servers must hold every request until its answer returns, which puts heavy load on the top of the hierarchy, while with iteration they only send a short referral (L02 p.67)."},
  {"type":"open","q":"Why is DNS distributed rather than run on one central server, and what is the price of the caching that makes it fast?","model":"A central DNS would be a single point of failure, would carry an enormous query volume, would be far away from most clients, and would be hard to maintain, so it would not scale (L02 p.59). Instead, DNS is a hierarchy of root, TLD and authoritative servers run by many organisations, with local servers that cache answers (L02 pp.61–65). Caching makes most lookups fast and keeps load off the root, since TLD servers are usually cached (L02 p.68). The price is that a cached entry can be out of date: if a host changes its address, some clients may get the old one until the record's TTL expires, so DNS is best-effort translation (L02 p.68)."}
]
</script>
