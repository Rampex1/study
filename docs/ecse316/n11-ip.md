# N11. IP: datagrams, addressing, DHCP and NAT

*Lecture 10 (L10), Network layer: data plane, pp. 30–55*

IP is the Internet's network-layer protocol: it fixes the datagram format, the addresses and the rules for handling packets. This page covers the IPv4 header and its overhead, how addresses are tied to interfaces and grouped into subnets, CIDR blocks and how to count and split them, how a host gets an address with DHCP, how an ISP's addresses are aggregated (and why longest prefix match makes that work), and NAT. The router that forwards these datagrams is [N10](n10-router.md).

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/n11-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/n11-concepts.html" title="N11 concept map" loading="lazy"></iframe>

## The Internet network layer

In hosts and routers, the network layer sits between the transport layer (TCP, UDP) and the link layer, and has three parts (L10 p.30):

- **path-selection algorithms**, run by routing protocols (OSPF, BGP) or an SDN controller, which fill the **forwarding table**;
- the **IP protocol:** datagram format, addressing and packet-handling conventions;
- the **ICMP protocol:** error reporting and router "signalling".

## The IPv4 datagram

![IPv4 datagram format: 32-bit rows holding version, header length, type of service and total length; identifier, flags and fragment offset; time to live, upper-layer protocol and header checksum; source IP address; destination IP address; options; then the payload](img/n11-ipv4-header.svg)
*IPv4 datagram format, redrawn after L10 p.31. Field widths in bits are in brackets. The slide labels the 32-bit row width, the 16-bit identifier and the 32-bit addresses; the other widths are the standard IPv4 layout its drawing shows.*

| Field | Meaning (L10 p.31) |
|---|---|
| ver | IP protocol version number |
| head len | header length (it varies with the options). The slide labels it in bytes, but a 4-bit field counts only to 15, so the field counts 32-bit words: 5 means 20 bytes (derived from the field width) |
| type of service | the "type" of data: **diffserv** in bits 0–5, **ECN** in bits 6–7 |
| length | **total datagram length in bytes**, header included. Maximum 64K bytes; typically 1500 bytes or less |
| identifier, flags, fragment offset | used for fragmentation and reassembly |
| **time to live (TTL)** | the **remaining maximum number of hops**, **decremented at each router** |
| **upper layer** | the upper-layer protocol to deliver the payload to, e.g. TCP or UDP |
| header checksum | error detection over the header |
| source, destination IP address | 32 bits each |
| options | if any, e.g. a timestamp or the route taken |
| payload data | variable length, typically a TCP or UDP segment |

The **upper layer** field is how the receiving host knows whether to hand the payload to TCP or UDP: the network-layer version of the port numbers that [N6](n06-transport-udp.md#multiplexing-and-demultiplexing) uses one layer up. Because each router lowers the **TTL** by one, a datagram can cross only a limited number of routers before it is discarded (derived).

### Header overhead

With no options, the IP header is five 32-bit rows, 20 bytes, the same as the TCP header without options ([N8](n08-tcp.md#the-tcp-segment)). The slide's overhead box (L10 p.31): **20 bytes of TCP + 20 bytes of IP = 40 bytes**, plus any application-layer overhead. This is encapsulation from [N2](n02-delay-throughput.md#encapsulation): the TCP segment, header and all, is the IP datagram's payload. For $D$ bytes of application data in one TCP segment, the fraction of the datagram that is header is (derived)

$$
\frac{40}{D + 40}.
$$

**Example 1.** An application sends data over TCP and IPv4, with no options on either header. Ignore application-layer and link-layer headers.

(a) Each segment carries 536 bytes of application data. What is the total datagram length, and what percentage of it is header?

(b) The same for 1460 bytes of data per segment.

(c) A voice application sends 160 bytes of data per packet over UDP instead (UDP header 8 bytes). What percentage of each datagram is header?

??? success "Solution"
    (a) Datagram $= 536 + 20 + 20 = $ **576 bytes**. Header fraction $40/576 = $ **6.9 %**.

    (b) Datagram $= 1460 + 40 = $ **1500 bytes**, the typical maximum on L10 p.31. Header fraction $40/1500 = $ **2.7 %**.

    (c) Headers $= 8 + 20 = 28$ bytes ([N6](n06-transport-udp.md#the-udp-header)), datagram $= 188$ bytes, fraction $28/188 = $ **14.9 %**.

    Check: the overhead per datagram is fixed, so the fraction falls as the payload grows: 14.9 % at 160 bytes, 6.9 % at 536, 2.7 % at 1460. ✓

## IP addresses and interfaces

An **IP address** is a **32-bit identifier** associated with each host or router **interface** (L10 p.32). An interface is the connection between a host or router and a physical link:

- a router typically has **several** interfaces, one per link it is attached to, and so several IP addresses;
- a host typically has one or two (e.g. wired Ethernet and wireless 802.11).

Addresses are written in **dotted-decimal** notation, each byte in decimal: 223.1.1.1 = `11011111 00000001 00000001 00000001` (L10 p.32). How interfaces are physically joined, by Ethernet switches or a WiFi base station, is a link-layer question; for now, interfaces with no router between them can reach each other directly (L10 p.34).

## Subnets

A **subnet** is a set of device interfaces that can physically reach each other **without passing through an intervening router** (L10 p.35). IP addresses have structure:

- **subnet part:** devices in the same subnet share the same **high-order bits**;
- **host part:** the remaining **low-order bits**.

**Recipe for finding the subnets** (L10 p.36): detach each interface from its host or router, which leaves "islands" of isolated networks. Each island is a subnet. In the slide's first example, one router joins three LANs, so there are 3 subnets, 223.1.1.0/24, 223.1.2.0/24 and 223.1.3.0/24, where the **subnet mask /24** says the high-order 24 bits are the subnet part. In the second example (L10 p.37), three routers are joined in a triangle and each has a LAN: the **links between routers are subnets too**, so there are 6.

```mermaid
flowchart LR
    LA(["LAN A: 3 hosts"]) --- R1((R1))
    R1 --- LB(["LAN B: 2 hosts"])
    LB --- R2((R2))
    R2 --- LC(["LAN C: 2 hosts"])
    R1 ---|"link 1"| R3((R3))
    R2 ---|"link 2"| R3
    R3 --- LD(["LAN D: 4 hosts"])
```

*The network of Example 2: three routers, four Ethernet LANs (one switch each) and two point-to-point links. LAN B is a single switch with both R1 and R2 attached.*

**Example 2.** In the network above, each LAN is one Ethernet switch, and every host has one interface.

(a) How many subnets are there?

(b) How many interfaces need an IP address?

??? success "Solution"
    (a) Detach every interface from its router or host (L10 p.36). The islands are LANs A, B, C and D, and the two router-to-router links: **6 subnets**. LAN B is **one** subnet even though two routers attach to it: R1 and R2 reach each other through the switch without passing through a router. Note that R1 and R2 are not joined by a separate link; their traffic crosses LAN B.

    (b) Hosts: $3 + 2 + 2 + 4 = 11$. Router interfaces: R1 has 3 (A, B, link 1), R2 has 3 (B, C, link 2) and R3 has 3 (D, link 1, link 2), 9 in all. Total **20 interfaces**, so 20 addresses.

    Check: count per subnet: A has 3 hosts + R1 = 4, B has 2 + R1 + R2 = 4, C has 2 + R2 = 3, D has 4 + R3 = 5, each link 2: $4 + 4 + 3 + 5 + 2 + 2 = 20$. ✓

## CIDR: addresses and blocks

**CIDR**, Classless InterDomain Routing (pronounced "cider"), lets the subnet portion of an address have **arbitrary length** (L10 p.38). The address format is **a.b.c.d/x**, where **x is the number of bits in the subnet portion**. The slide's example is 200.23.16.0/23: the first 23 bits are the subnet part, the last 9 the host part.

!!! offslides "Not on the slides"
    The address count is derived from the CIDR definition on L10 p.38. A /x block fixes x of the 32 bits, so the other $32 - x$ bits are free, and the block holds

    $$
    2^{32-x} \text{ addresses}.
    $$

    A /24 holds $2^8 = 256$, a /23 holds 512, a /20 holds 4096. Splitting a /x block into equal /y blocks ($y > x$) gives $2^{y-x}$ of them, each of $2^{32-y}$ addresses.

So the block's first address has all host bits 0, and its last has all host bits 1 (derived). An ISP gets a block and hands out pieces of it: on L10 p.46, the ISP's 200.23.16.0/20 is split into **8 blocks of /23**, one per organisation. The 3 extra subnet bits (23 − 20) number the 8 organisations.

**Example 3.** An ISP holds the block 157.82.48.0/20.

(a) Write the block in binary, marking the subnet part. How many addresses does it contain, and what are its first and last addresses?

(b) The ISP splits it into 4 equal blocks for four organisations. What prefix length do they have? List each block with its first and last address and its size.

(c) Is 157.82.57.200 inside the ISP's block? Which organisation's block holds it?

(d) Instead, the ISP gives each of the 6 subnets of Example 2 its own /24 out of the same /20. How many /24s are left over?

??? success "Solution"
    (a) 157 = `10011101`, 82 = `01010010`, 48 = `00110000`. With x = 20 the subnet part is the first 20 bits:

    `10011101 01010010 0011` | `0000 00000000`

    It holds $2^{32-20} = $ **4096 addresses**, from **157.82.48.0** (host bits all 0) to **157.82.63.255** (host bits all 1: third byte `00111111` = 63).

    (b) 4 blocks need $\log_2 4 = 2$ more subnet bits, so **/22**, each with $2^{10} = 1024$ addresses. The two new bits are bits 21–22, the 5th and 6th bits of the third byte:

    | Org | Third byte | Block | First address | Last address | Size |
    |---|---|---|---|---|---|
    | 0 | `0011 00`xx | 157.82.48.0/22 | 157.82.48.0 | 157.82.51.255 | 1024 |
    | 1 | `0011 01`xx | 157.82.52.0/22 | 157.82.52.0 | 157.82.55.255 | 1024 |
    | 2 | `0011 10`xx | 157.82.56.0/22 | 157.82.56.0 | 157.82.59.255 | 1024 |
    | 3 | `0011 11`xx | 157.82.60.0/22 | 157.82.60.0 | 157.82.63.255 | 1024 |

    (c) 57 = `00111001`: its first 4 bits, `0011`, match the /20, so **yes**. Its next two bits are `10`, so it is in **Org 2's block** 157.82.56.0/22 (56 ≤ 57 ≤ 59).

    (d) Going from /20 to /24 adds 4 subnet bits, so the /20 holds $2^{24-20} = 16$ blocks of /24, each of $2^{8} = 256$ addresses. 6 are used, so $16 - 6 = $ **10** are left over.

    Check: $4 \times 1024 = 4096$ and $16 \times 256 = 4096$, and each /22 block starts where the previous one ended plus one, from 157.82.48.0 to 157.82.63.255. ✓

## Getting an address: DHCP

How does a host get its address? Either a sysadmin **hard-codes** it in a configuration file, or the host gets it dynamically from a server with **DHCP**, the Dynamic Host Configuration Protocol: "plug-and-play" (L10 p.39). DHCP's goals (L10 p.40):

- a host dynamically obtains its address from a network server when it joins the network;
- it can **renew its lease** on the address in use;
- addresses can be **reused**: a host holds an address only while it is connected or on;
- it supports mobile users who join and leave the network.

The exchange has four messages (L10 p.40): **discover** (host broadcasts: is there a DHCP server out there?), **offer** (server: here's an address you can use), **request** (host: I'd like this address) and **ACK** (server: it's yours). The first two are optional: they can be skipped if a client remembers and wishes to reuse a previously allocated address (L10 p.42, quoting RFC 2131). The DHCP server is typically co-located in the router, serving all the subnets the router attaches to (L10 p.41).

**Addresses and ports** (L10 p.42). DHCP runs over **UDP**: the server listens on **port 67** and the client uses **port 68**. The arriving client has no address yet, so it sends from **0.0.0.0**, and since it does not know the server's address, the client's messages go to the **broadcast address 255.255.255.255**. The server's offer and ACK go to the broadcast address too (L10 p.42).

```mermaid
sequenceDiagram
    participant S as DHCP server 157.82.52.1
    participant C as arriving client
    C->>S: discover: 0.0.0.0:68 to 255.255.255.255:67
    Note right of C: yiaddr 0.0.0.0<br/>ID 3301
    S->>C: offer: 157.82.52.1:67 to 255.255.255.255:68
    Note right of C: yiaddr 157.82.53.40<br/>lifetime 7200 s<br/>ID 3301
    C->>S: request: 0.0.0.0:68 to 255.255.255.255:67
    Note right of C: yiaddr 157.82.53.40<br/>ID 3302
    S->>C: ACK: 157.82.52.1:67 to 255.255.255.255:68
    Note right of C: yiaddr 157.82.53.40<br/>lifetime 7200 s<br/>ID 3302
```

*DHCP discover, offer, request and ACK with source and destination IP:port, after L10 p.42 with new addresses. yiaddr is "your IP address", the address being offered; the lifetime is the lease. As on the slide, the transaction ID of the request and ACK is one more than that of the discover and offer.*

**More than an address** (L10 p.43). DHCP can also return the address of the client's **first-hop router**, the **name and IP address of its DNS server**, and the **network mask** (which bits are the network part and which the host part).

**Encapsulation** (L10 pp.44–45). The DHCP request is encapsulated in UDP, then in IP, then in an Ethernet frame. The frame is **broadcast** on the LAN (Ethernet destination `FFFFFFFFFFFF`) and received by the router running the DHCP server, which demultiplexes it up: Ethernet to IP, IP to UDP, UDP to DHCP. The ACK goes back down the same way, and afterwards the client knows its address, its DNS server and its first-hop router.

**Example 4.** A laptop joins the LAN 157.82.52.0/22 from Example 3. The DHCP server runs in the LAN's router at 157.82.52.1, and the laptop's previous lease has expired, so it does the full exchange.

(a) Give the source and destination IP address and port of each of the four messages.

(b) The server offers 157.82.53.40 with a lifetime of 7200 s. Besides this address, name three things the ACK can tell the laptop, with their values here if the router is also the DNS server.

(c) How long can the laptop keep the address without contacting the server again?

(d) Which transport protocol carries DHCP, and how does the discover reach the server when the laptop knows no addresses at all?

??? success "Solution"
    (a) As in the diagram above (L10 p.42):

    | Message | Source IP:port | Destination IP:port |
    |---|---|---|
    | discover | 0.0.0.0:68 | 255.255.255.255:67 |
    | offer | 157.82.52.1:67 | 255.255.255.255:68 |
    | request | 0.0.0.0:68 | 255.255.255.255:67 |
    | ACK | 157.82.52.1:67 | 255.255.255.255:68 |

    The client uses 0.0.0.0 until the ACK, since it has no address yet.

    (b) The first-hop router, 157.82.52.1; the DNS server's address, 157.82.52.1; and the network mask, /22 (L10 p.43).

    (c) **7200 s = 2 hours**, the lease lifetime. Before then it can renew the lease (L10 p.40).

    (d) **UDP** (L10 p.44). The discover goes to IP 255.255.255.255 inside an Ethernet frame sent to the broadcast address `FFFFFFFFFFFF`, so every interface on the LAN receives it, including the router running the DHCP server, which passes it up to UDP port 67 (L10 p.44).

    Check: 157.82.53.40 is inside 157.82.52.0/22 (third byte 53 lies in 52–55), so the offered address belongs to the client's subnet. ✓

## Getting a block: hierarchical addressing

A network gets the subnet part of its addresses as an **allocated portion of its provider ISP's address space** (L10 p.46), as in Example 3. The ISP, in turn, gets its block through **ICANN**, the Internet Corporation for Assigned Names and Numbers, which allocates addresses through **5 regional registries** (who may pass them on to local registries) and also manages the DNS root zone (L10 p.50). ICANN allocated the last chunk of IPv4 addresses to the regional registries in 2011; NAT (below) helps with the exhaustion of the IPv4 address space, and **IPv6 has 128-bit addresses** (L10 p.50).

### Route aggregation and more-specific routes

**Route aggregation** (L10 p.47). Hierarchical addressing makes routing advertisements efficient. An ISP whose customers all hold pieces of its block advertises **one prefix** to the rest of the Internet: "send me anything with addresses beginning 200.23.16.0/20", instead of one route per organisation.

**More-specific routes** (L10 pp.48–49). Suppose one organisation moves to a different ISP and keeps its addresses. Its new ISP now advertises the organisation's block, a **longer, more specific prefix**, alongside its own. A router elsewhere in the Internet then holds two matching entries for that organisation's addresses: the old ISP's short aggregate and the new ISP's long prefix. **Longest prefix match** picks the more specific one, so the traffic follows the organisation to its new ISP, and the old ISP can keep advertising its aggregate unchanged. This is why routers use longest prefix match ([N10](n10-router.md#destination-based-forwarding-and-longest-prefix-match)).

```mermaid
flowchart LR
    O0["Org 0<br/>157.82.48.0/22"] --> A["ISP Alpha"]
    O1["Org 1<br/>157.82.52.0/22"] --> A
    O3["Org 3<br/>157.82.60.0/22"] --> A
    O2["Org 2, moved<br/>157.82.56.0/22"] --> B["ISP Beta"]
    A -->|"157.82.48.0/20"| I(("Internet"))
    B -->|"61.128.0.0/14<br/>and 157.82.56.0/22"| I
```

*Route aggregation with a more-specific route, in the style of L10 pp.47–49 with new blocks: Org 2 has moved from ISP Alpha to ISP Beta, which now also advertises Org 2's /22.*

**Example 5.** The ISP of Example 3, ISP Alpha, gave its four /22 blocks to Orgs 0–3. ISP Beta holds 61.128.0.0/14. Org 2 (157.82.56.0/22) moves to ISP Beta and keeps its addresses.

(a) Before the move, what does ISP Alpha advertise to the Internet for its four customers?

(b) After the move, a router in the Internet has three entries: 157.82.48.0/20 to Alpha, 61.128.0.0/14 to Beta and 157.82.56.0/22 to Beta. Where does it send datagrams for 157.82.57.200, 157.82.60.9 and 61.130.5.5?

(c) Why can Alpha keep advertising 157.82.48.0/20 even though that range includes Org 2?

??? success "Solution"
    (a) A single aggregate route, **157.82.48.0/20**: "send me anything with addresses beginning 157.82.48.0/20" (L10 p.47).

    (b)

    | Destination | Third (or second) byte | Matching entries | Longest | Goes to |
    |---|---|---|---|---|
    | 157.82.57.200 | 57 = `00111001` | /20 (Alpha), /22 (Beta) | /22 | **Beta**, to Org 2 |
    | 157.82.60.9 | 60 = `00111100` | /20 (Alpha) only | /20 | **Alpha**, to Org 3 |
    | 61.130.5.5 | 130 = `10000010` | /14 (Beta) | /14 | **Beta** |

    For 157.82.60.9, the bits after the first 20 are `11`, not Org 2's `10`, so the /22 does not match. For 61.130.5.5, the /14 fixes the first 6 bits of the second byte, `100000`, and 130 = `100000`10 matches; the block runs to 61.131.255.255.

    (c) Because routers use **longest prefix match**: for Org 2's addresses Beta's /22 beats Alpha's /20, so the aggregate only attracts the traffic of the organisations still with Alpha (L10 pp.48–49).

    Check: 157.82.56.0/22 runs from 157.82.56.0 to 157.82.59.255, so 57.200 is inside it and 60.9 is not. ✓

## NAT: network address translation

With **NAT**, all devices in a local network share **just one IPv4 address** as far as the outside world is concerned (L10 p.51). Inside, the devices use addresses from the local network as usual (on the slide, 10.0.0/24). Every datagram **leaving** the local network has the **same source address**, the NAT router's, but **different source port numbers**.

**Private addresses.** The local devices use addresses from a **"private" IP address space** that can be used only within a local network (L10 p.52):

| Private prefix | Range | Addresses (derived, $2^{32-x}$) |
|---|---|---|
| 10/8 | 10.0.0.0 to 10.255.255.255 | $2^{24}$ = 16,777,216 |
| 172.16/12 | 172.16.0.0 to 172.31.255.255 | $2^{20}$ = 1,048,576 |
| 192.168/16 | 192.168.0.0 to 192.168.255.255 | $2^{16}$ = 65,536 |

Watch the middle one: a /12 covers 172.16 through 172.31, so 172.31.x.x is private but 172.32.x.x is not.

**Advantages** (L10 p.52):

- just **one IP address** is needed from the provider ISP for **all** devices;
- addresses of hosts in the local network can change without notifying the outside world;
- the network can change ISP without changing the addresses of its devices;
- **security:** devices inside are not directly addressable or visible from the outside world.

**Implementation** (L10 p.53). The NAT router must, transparently:

1. **outgoing datagrams:** replace the (source IP address, port) of every outgoing datagram with (NAT IP address, new port). Remote clients and servers reply using (NAT IP address, new port) as the destination;
2. **remember**, in the **NAT translation table**, every (source IP address, port) ↔ (NAT IP address, new port) pair;
3. **incoming datagrams:** replace (NAT IP address, new port) in the destination fields of every incoming datagram with the matching (source IP address, port) from the table.

```mermaid
sequenceDiagram
    participant H as host 192.168.1.20
    participant N as NAT router
    participant S as server 198.51.100.80
    H->>N: src 192.168.1.20:51000<br/>dst 198.51.100.80:443
    Note over N: add 6002 to table
    N->>S: src 203.0.113.45:6002<br/>dst 198.51.100.80:443
    S->>N: src 198.51.100.80:443<br/>dst 203.0.113.45:6002
    Note over N: look up 6002
    N->>H: src 198.51.100.80:443<br/>dst 192.168.1.20:51000
```

*A NAT translation in both directions, following the four steps of L10 p.54 with new addresses. Outgoing, the router rewrites the source; incoming, it rewrites the destination.*

**Example 6.** A home network 192.168.1.0/24 sits behind a NAT router whose WAN address is 203.0.113.45. Host H1 (192.168.1.20) opens a connection from port 51000 to a web server at 198.51.100.80, port 443; the router picks the new port 6002. Then host H2 (192.168.1.21) also opens a connection from port 51000 to the same server and port; the router picks 6003.

(a) Give the source and destination IP:port of H1's first datagram inside the home network and after the NAT router.

(b) Write the NAT translation table after both connections are open.

(c) The server replies to H2. Give the reply's source and destination before and after the NAT router.

(d) Why can't the router keep 51000 as the outside port for both hosts?

(e) An outside host sends a datagram to 203.0.113.45, port 7000, which is not in the table. What happens?

??? success "Solution"
    (a) Inside: **src 192.168.1.20:51000, dst 198.51.100.80:443**. After NAT: **src 203.0.113.45:6002, dst 198.51.100.80:443**. Only the source changes on the way out (L10 p.53).

    (b)

    | WAN side address | LAN side address |
    |---|---|
    | 203.0.113.45, 6002 | 192.168.1.20, 51000 |
    | 203.0.113.45, 6003 | 192.168.1.21, 51000 |

    (c) Arriving from the Internet: **src 198.51.100.80:443, dst 203.0.113.45:6003**. The router looks up 6003 and rewrites the destination: **src 198.51.100.80:443, dst 192.168.1.21:51000** (L10 pp.53–54).

    (d) The router finds the inside host **only** from the destination port of the reply, since the destination IP is always 203.0.113.45. If both connections used 203.0.113.45:51000, a reply to that port would match two table rows and the router could not tell whether it belongs to H1 or H2. So each (inside address, port) pair needs its own outside port.

    (e) There is no table entry, so the router has no inside address to translate it to and cannot deliver it: inside hosts are not directly addressable from outside (L10 p.52). This is the **NAT traversal** problem of a server behind a NAT (L10 p.55).

    Check: applying the incoming rule to the outgoing rewrite of (a) returns the original pair: 6002 maps back to 192.168.1.20:51000. ✓

**NAT is controversial** (L10 p.55): routers "should" only process up to layer 3, yet NAT rewrites port numbers; the address "shortage" should be solved by IPv6; it violates the **end-to-end argument**, since a network-layer device manipulates port numbers; and NAT traversal is needed if a client wants to reach a server behind a NAT. But NAT is here to stay: it is used extensively in home and institutional networks and in 4G/5G cellular networks.

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"num","q":"How many IP addresses does the CIDR block 131.44.152.0/21 contain?","answer":2048,"unit":"addresses","rtol":0,"atol":0.5,"why":"In a.b.c.d/x, x is the number of bits in the subnet portion (L10 p.38), so 32 − 21 = 11 host bits are free and the block holds 2^11 = 2048 addresses (derived from L10 p.38)."},
  {"type":"num","q":"An organisation holds the block 131.44.152.0/22 and splits it into equal /26 subnets. How many /26 subnets does it get?","answer":16,"rtol":0,"atol":0.5,"why":"Going from /22 to /26 adds 4 subnet bits, so 2^4 = 16 subnets of 2^6 = 64 addresses each, 16 × 64 = 1024 = 2^10 (derived from L10 p.38, as in the /20 split into eight /23s on L10 p.46)."},
  {"type":"mcq","q":"Which of these addresses lies in one of the private address ranges that NAT networks use inside?","options":["172.32.8.20","192.169.4.1","172.31.8.20","11.0.0.1"],"answer":2,"why":"The private ranges are 10/8, 172.16/12 and 192.168/16 (L10 p.52). 172.16/12 fixes the first 4 bits of the second byte, 0001, so it covers 172.16 to 172.31: 172.31.8.20 is private, 172.32.8.20 is not. 192.169 is outside 192.168/16 and 11 is outside 10/8."},
  {"type":"mcq","q":"An IPv4 datagram reaches its destination host. Which field of the IP header tells the host's network layer whether to hand the payload to TCP or to UDP?","options":["The upper-layer protocol field","The type of service field","The version field","A destination port field in the IP header"],"answer":0,"why":"The upper-layer field names the protocol to deliver the payload to, e.g. TCP or UDP (L10 p.31). Type of service carries the diffserv and ECN bits, version is the IP version, and port numbers are in the TCP or UDP header, one layer up."},
  {"type":"tf","q":"An arriving DHCP client sends its DHCP discover message from IP address 0.0.0.0, UDP port 68, to IP address 255.255.255.255, UDP port 67. Decide, and write a one-sentence justification or counterexample before checking.","answer":true,"why":"The client has no address yet and does not know the server's, so it sends from 0.0.0.0:68 to the broadcast address 255.255.255.255:67, the port the DHCP server listens on (L10 p.42)."},
  {"type":"mcq","q":"A router's forwarding table has 120.40.0.0/16 to ISP X and 120.40.12.0/22 to ISP Y, after an organisation moved from ISP X to ISP Y. Where does it send a datagram for 120.40.14.9?","options":["ISP X, because its prefix was advertised first","ISP X, because its /16 covers more addresses","Both, because the address matches two entries","ISP Y, because its /22 is the longest matching prefix"],"answer":3,"why":"120.40.12.0/22 covers 120.40.12.0 to 120.40.15.255, so both entries match; longest prefix match picks the more specific /22, which is how the moved organisation keeps receiving its traffic (L10 pp.11, 48–49)."},
  {"type":"tf","q":"Each router increments the TTL field of an IPv4 datagram, so the TTL tells the destination how many hops the datagram took. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"TTL is the remaining maximum number of hops and is decremented at each router (L10 p.31), so it limits how far a datagram can travel."},
  {"type":"num","q":"Four routers R1, R2, R3 and R4 are joined in a chain by point-to-point links (R1–R2, R2–R3, R3–R4). Each router also has one Ethernet LAN of hosts, and no LAN is shared between routers. How many subnets does the network have?","answer":7,"rtol":0,"atol":0.5,"why":"Detaching every interface leaves one island per LAN (4) and one per router-to-router link (3), and each island is a subnet: 4 + 3 = 7 (L10 pp.36–37)."},
  {"type":"open","q":"A host behind a NAT router opens a connection to a remote server. Describe what the NAT router does to the outgoing datagrams and to the server's replies, and give two advantages of NAT.","model":"Outgoing, the router replaces the datagram's (source IP address, port) with (NAT IP address, new port) and records the pair in its NAT translation table; the server replies to (NAT IP address, new port). Incoming, the router looks up that destination pair in the table and replaces it with the host's original (source IP address, port) (L10 pp.53–54). Advantages: one IP address from the ISP serves all devices; local addresses can change without telling the outside world; the network can change ISP without renumbering; and inside devices are not directly addressable from outside (L10 p.52)."},
  {"type":"open","q":"An ISP advertises one aggregate prefix for all its customers. One customer moves to a different ISP and keeps its addresses. Explain how traffic still reaches the customer, and why the old ISP need not change its advertisement.","model":"Hierarchical addressing lets the old ISP advertise a single aggregate route covering all its customers (L10 p.47). The new ISP advertises the moved customer's block, a longer and more specific prefix, in addition to its own (L10 p.48). Routers now hold two matching entries for the customer's addresses and use longest prefix match, so the more specific route to the new ISP wins (L10 pp.11, 49). The old ISP's aggregate still attracts only its remaining customers' traffic, so it can stay unchanged."}
]
</script>
