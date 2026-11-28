# ECSE 316 Study Guide

ECSE 316 Signals and Networks (Fall 2026), for someone who missed the lectures. Each section gives you what matters for the final, works problems in the style of the midterms, and ends with a short quiz. Numeric quiz answers are checked for you: type a number or an expression such as `pi/3` or `2^10`.

## The exams

- **Final:** three hours, cumulative, 35% of the grade.
- **Midterms:** five questions for 60 marks in 80 minutes. Question 1 is six 2-mark short answers: true/false with a one-sentence justification, or a small calculation. The other four are multi-part problems where each part builds on the last. About 55% of the marks were signals and 45% networks.
- **Show your work:** write the expression you evaluate, then its value, with units. Exact answers like \(\pi/3\) are fine unless a number is asked for.

!!! warning "What this guide does not cover"
    This guide covers lectures 1 to 10. The syllabus also lists routing (OSPF, BGP), the link layer, Ethernet and 802.11 for the last weeks of term; there are no slides for them, so they are not here.

!!! note "Formula sheet"
    The midterm formula sheets had signals formulas only: no networking formulas and no Laplace table. Memorise those.

## Notation

The course uses these conventions throughout:

| Symbol | Meaning |
|---|---|
| \(\omega\) | continuous-time angular frequency, rad/s |
| \(\Omega\) | discrete-time frequency, rad/sample |
| \(X(\omega)\) | Fourier transform of \(x(t)\) (written \(X(\omega)\), not \(X(j\omega)\)) |
| \(X_d(\Omega)\) | DTFT of \(x[n]\) |
| \(u(t)\), \(u[n]\) | unit step, with \(u(0) = 1\) and \(u[0] = 1\) |
| \(\delta(t)\) | unit impulse, drawn as an arrow labelled with its weight (area), not its height |
| \(\operatorname{sinc}(v)\) | \(\dfrac{\sin v}{v}\), with \(\operatorname{sinc}(0) = 1\) (not the normalised \(\sin(\pi v)/(\pi v)\)) |
| \(j\) | \(j^2 = -1\) |

## Sections

### Signals

- [S1. Signals, energy and power](s01-signals.md): tested on midterm 1
- [S2. Operations, steps and the impulse](s02-operations-impulse.md): tested on midterm 1
- [S3. Convolution](s03-convolution.md): tested on midterm 1
- [S4. Fourier series](s04-fourier-series.md): tested on midterm 1
- [S5. Fourier transform](s05-fourier-transform.md): tested on midterm 1
- [S6. Discrete-time signals and the DTFT](s06-dt-dtft.md): tested on midterm 2
- [S7. Sampling, aliasing and reconstruction](s07-sampling.md): tested on midterm 2
- [S8. Systems: properties, LTI, filters and interconnection](s08-systems.md): tested on midterm 2
- [S9. The Laplace transform](s09-laplace.md): not yet tested

### Networks

- [N1. Internet overview, edge, core and switching](n01-internet-overview.md): tested on midterm 1
- [N2. Delay, loss, throughput and layering](n02-delay-throughput.md): tested on midterm 1
- [N3. Applications, the Web and HTTP](n03-http.md): tested on midterm 1
- [N4. Email and DNS](n04-email-dns.md): not yet tested
- [N5. P2P distribution, video streaming and sockets](n05-p2p-video-sockets.md): tested on midterm 1
- [N6. Transport services, multiplexing and UDP](n06-transport-udp.md): tested on midterm 2
- [N7. Reliable data transfer: rdt, Go-Back-N and Selective Repeat](n07-rdt-gbn-sr.md): tested on midterm 2
- [N8. TCP: segments, sequence numbers, timeouts and connections](n08-tcp.md): tested on midterm 2
- [N9. Congestion control](n09-congestion.md): tested on midterm 2
- [N10. The network layer: data plane and router architecture](n10-router.md): not yet tested
- [N11. IP: datagrams, addressing, DHCP and NAT](n11-ip.md): not yet tested

### Practice final

[Practice final exam](final-exam.md): eight questions, 120 marks, 3 hours, covering every section above.
