# S4. Fourier series

*Lecture 5, Fourier series, pp. 1–9*

A periodic signal can be written as a sum of complex exponentials at multiples of one fundamental frequency. The weights of that sum, the Fourier-series coefficients $D_n$, describe the signal in frequency. This page shows how to read them off a sum of sinusoids, compute them from the analysis integral, and reuse known coefficients through properties so that no new integral is needed. The Fourier transform in [S5](s05-fourier-transform.md) grows directly out of this.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/s04-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s04-concepts.html" title="S4 concept map" loading="lazy"></iframe>

## Periodic signals and harmonics

A signal is **periodic** if some shift $T > 0$ leaves it unchanged: $x(t + T) = x(t)$ for every $t$. The smallest such shift is the **fundamental period** $T_0$ (L5 p.1). From it:

$$
F_0 = \frac{1}{T_0}\ \text{Hz}, \qquad \omega_0 = 2\pi F_0 = \frac{2\pi}{T_0}\ \text{rad/s} .
$$

The frequencies $n\omega_0$, for integer $n$, are the **harmonics**: $n = 1$ is the fundamental, $n = 2$ the second harmonic, and so on.

**Is a sum of sinusoids periodic?** A sum of sinusoids at $\omega_1, \omega_2, \dots$ is periodic only if every frequency is an integer multiple of one $\omega_0$. Then $\omega_0$ is the **largest** such value, and $T_0 = 2\pi/\omega_0$ (L5 p.8 example; p.9 practice 4).

- $\cos 6t + \sin 15t$: $6 = 2 \cdot 3$ and $15 = 5 \cdot 3$, so $\omega_0 = 3$ rad/s, $T_0 = 2\pi/3$ s. The fundamental itself (3 rad/s) need not appear in the signal.
- $\cos 2t + \cos \sqrt{3}\,t$: the ratio $2/\sqrt3$ is irrational, so no $\omega_0$ divides both. The sum is **not periodic** and has no Fourier series.

The quick test: the ratio of every pair of frequencies must be a ratio of integers.

## The exponential Fourier series

**Synthesis** (L5 p.1): a periodic signal is a weighted sum of harmonics,

$$
x(t) = \sum_{n=-\infty}^{\infty} D_n e^{jn\omega_0 t} .
$$

$D_n$ is the coefficient at frequency $n\omega_0$. $D_0$ is a constant: the **average value** of $x$ over a period.

**Analysis** (L5 p.3): integrate over any interval of length $T_0$,

$$
D_n = \frac{1}{T_0} \int_{t_0}^{t_0 + T_0} x(t)\,e^{-jn\omega_0 t}\,dt .
$$

**Why it works.** Multiply the synthesis sum by $e^{-jm\omega_0 t}$ and integrate over one period. Harmonics are **orthogonal**:

$$
\int_{t_0}^{t_0 + T_0} e^{jn\omega_0 t} e^{-jm\omega_0 t}\,dt = \begin{cases} T_0, & n = m, \\ 0, & n \ne m, \end{cases}
$$

because for $n \ne m$ the exponential completes $n - m$ whole turns in one period. Only the $n = m$ term survives, leaving $T_0 D_m$.

**Value at a jump.** For the piecewise smooth signals in this course, the series equals $x(t)$ wherever $x$ is continuous. At a jump it converges to the **midpoint** (L5 p.1):

$$
\frac{x(t^-) + x(t^+)}{2} .
$$

So a pulse train that jumps from 0 to 3 has series value 1.5 at the edge, whatever value the definition assigns there. Endpoint values never change the coefficient integrals.

## Coefficients by inspection

If the signal is already a sum of sinusoids, skip the integral. Euler's identity turns each real cosine into two exponentials (L5 pp.1–2):

$$
\cos\theta = \frac{e^{j\theta} + e^{-j\theta}}{2}, \qquad \sin\theta = \frac{e^{j\theta} - e^{-j\theta}}{2j} .
$$

**Cosine pair rule.** For a positive integer $k$ and real $A$:

$$
A\cos(k\omega_0 t + \phi) = \frac{A}{2}e^{j\phi}\,e^{jk\omega_0 t} + \frac{A}{2}e^{-j\phi}\,e^{-jk\omega_0 t} .
$$

So the cosine puts $\frac{A}{2}e^{j\phi}$ in $D_k$ and $\frac{A}{2}e^{-j\phi}$ in $D_{-k}$. Each coefficient has **half** the cosine's amplitude. For a sine, first rewrite it as a cosine: $B\sin\theta = B\cos(\theta - \pi/2)$, and $-B\sin\theta = B\cos(\theta + \pi/2)$.

**Reconstruction (real form).** Run the rule backwards. For a real signal, pair $D_n$ with $D_{-n} = D_n^*$ and write $D_n = |D_n|e^{j\phi_n}$ (L5 p.6):

$$
x(t) = D_0 + \sum_{n=1}^{\infty} 2|D_n|\cos(n\omega_0 t + \phi_n) .
$$

**Spectra.** A **magnitude spectrum** draws a line of height $|D_n|$ at each $n\omega_0$; a **phase spectrum** draws $\angle D_n$ (L5 p.8). Give phases in the principal range $(-\pi, \pi]$. A zero coefficient has no phase.

**Example 1.** Let $x(t) = 2 + 10\cos(6t + \pi/6) - 4\sin(15t)$, with $t$ in seconds.

(a) Find $\omega_0$ and $T_0$, and the harmonic index of each sinusoid.

(b) Read off every nonzero $D_n$ by inspection.

(c) Tabulate $|D_n|$ and $\angle D_n$ in $(-\pi, \pi]$.

(d) Check conjugate symmetry, and check the series at $t = 0$ against $x(0)$.

??? success "Solution"
    (a) The largest $\omega_0$ dividing both 6 and 15 is $\omega_0 = 3$ rad/s, so $T_0 = 2\pi/3 \approx 2.094$ s. The cosine is harmonic $6/3 = 2$ and the sine is harmonic $15/3 = 5$. There is no first harmonic.

    (b) The constant gives $D_0 = 2$. The cosine has $A = 10$, $\phi = \pi/6$, $k = 2$:

    $$
    D_2 = 5e^{j\pi/6}, \qquad D_{-2} = 5e^{-j\pi/6} .
    $$

    For the sine, $-4\sin(15t) = 4\cos(15t + \pi/2)$, so $A = 4$, $\phi = \pi/2$, $k = 5$:

    $$
    D_5 = 2e^{j\pi/2} = 2j, \qquad D_{-5} = 2e^{-j\pi/2} = -2j .
    $$

    Every other $D_n$ is zero, including $D_{\pm1}$.

    (c)

    | $n$ | $n\omega_0$ (rad/s) | $D_n$ | $\lvert D_n \rvert$ | $\angle D_n$ |
    |---|---|---|---|---|
    | $-5$ | $-15$ | $-2j$ | 2 | $-\pi/2$ |
    | $-2$ | $-6$ | $5e^{-j\pi/6}$ | 5 | $-\pi/6$ |
    | $0$ | $0$ | $2$ | 2 | 0 |
    | $2$ | $6$ | $5e^{j\pi/6}$ | 5 | $\pi/6$ |
    | $5$ | $15$ | $2j$ | 2 | $\pi/2$ |

    (d) Each pair has equal magnitudes and opposite phases, so $D_{-n} = D_n^*$, as a real signal needs. At $t = 0$ the series gives $2 + 5e^{j\pi/6} + 5e^{-j\pi/6} + 2j - 2j = 2 + 10\cos(\pi/6) \approx 10.660$, and $x(0) = 2 + 10\cos(\pi/6) - 0 \approx 10.660$. ✓

**Example 2.** A real periodic signal has $\omega_0 = 5$ rad/s and only these nonzero coefficients:

$$
D_0 = -1, \quad D_1 = 2 - 2j, \quad D_{-1} = 2 + 2j, \quad D_3 = 3j, \quad D_{-3} = -3j .
$$

(a) Confirm that these coefficients can belong to a real signal.

(b) Write $x(t)$ as a constant plus real cosines, giving each amplitude, frequency and phase.

(c) State the fundamental period.

(d) Check $x(0)$ two ways.

??? success "Solution"
    (a) $D_{-1} = (2 - 2j)^* = 2 + 2j$ and $D_{-3} = (3j)^* = -3j$, and $D_0$ is real. Conjugate symmetry holds. ✓

    (b) Polar form: $D_1 = 2\sqrt2\,e^{-j\pi/4}$ and $D_3 = 3e^{j\pi/2}$. Each pair becomes $2|D_n|\cos(n\omega_0 t + \phi_n)$:

    $$
    x(t) = -1 + 4\sqrt2\cos\!\left(5t - \tfrac{\pi}{4}\right) + 6\cos\!\left(15t + \tfrac{\pi}{2}\right) = -1 + 4\sqrt2\cos\!\left(5t - \tfrac{\pi}{4}\right) - 6\sin(15t) .
    $$

    Amplitudes $4\sqrt2 \approx 5.657$ at 5 rad/s (phase $-\pi/4$) and 6 at 15 rad/s (phase $\pi/2$), plus the constant $-1$.

    (c) $T_0 = 2\pi/5 \approx 1.257$ s. The 15 rad/s term repeats three times in that interval, so it does not shorten the period.

    (d) Real form: $-1 + 4\sqrt2\cos(-\pi/4) + 6\cos(\pi/2) = -1 + 4 + 0 = 3$. Exponential form: $\sum_n D_n = -1 + (2 - 2j) + (2 + 2j) + 3j - 3j = 3$. ✓

!!! tip "Practice"
    The lecture ends with practice on both skills (L5 pp.8–9): finding coefficients by inspection from a sum of sinusoids, and reconstructing a real signal from a list of coefficients.

## The periodic rectangular pulse

When no sinusoids are visible, use the analysis integral. Take a pulse of height 1 and width $P$, centred at 0 and repeated every $T_0$ ($0 < P < T_0$). Integrate over the centred period, where the signal is 1 only on $|t| < P/2$ (L5 p.4):

$$
D_n = \frac{1}{T_0}\int_{-P/2}^{P/2} e^{-jn\omega_0 t}\,dt = \frac{1}{T_0}\cdot\frac{e^{-jn\omega_0 P/2} - e^{jn\omega_0 P/2}}{-jn\omega_0} = \frac{2\sin(n\omega_0 P/2)}{n\omega_0 T_0} = \frac{\sin(n\pi P/T_0)}{n\pi} .
$$

With the course's **unnormalised sinc**, $\operatorname{sinc}(v) = \sin v / v$ and $\operatorname{sinc}(0) = 1$:

$$
D_n = \frac{P}{T_0}\operatorname{sinc}\!\left(\frac{n\pi P}{T_0}\right), \qquad n \in \mathbb{Z} .
$$

A pulse of height $A$ multiplies every coefficient by $A$. Three checks before using it (L5 p.4):

- **$D_0 = P/T_0$**, the **duty ratio**: the area of one pulse divided by the period.
- **$D_n$ is real and $D_{-n} = D_n$**, because the pulse train is real and even.
- **Missing harmonics.** $D_n = 0$ when $nP/T_0$ is a nonzero integer, since then $\sin(n\pi P/T_0) = 0$. A duty ratio of $1/4$ removes harmonics 4, 8, 12, …; a duty ratio of $1/2$ removes every even harmonic.

A negative real coefficient is fine: it has magnitude $|D_n|$ and phase $\pi$.

**Example 3.** A pulse train has height 3 on $|t| < 0.5$ and is zero for $0.5 < |t| < 2$, repeating with period $T_0 = 4$ s.

(a) Give $\omega_0$ and the duty ratio.

(b) Find $D_n$ from the analysis integral and express it with sinc.

(c) Evaluate $D_0$ to $D_5$.

(d) Which harmonics vanish?

(e) Write the real cosine series up to the third harmonic.

(f) What does the full series give at $t = 0$, $t = 0.5$ and $t = 2$?

??? success "Solution"
    (a) $\omega_0 = 2\pi/4 = \pi/2$ rad/s. Duty ratio $P/T_0 = 1/4$.

    (b) On the centred period the signal is 3 on $|t| < 0.5$:

    $$
    D_n = \frac14 \int_{-1/2}^{1/2} 3e^{-jn\pi t/2}\,dt = \frac34\cdot\frac{2\sin(n\pi/4)}{n\pi/2} = \frac34\operatorname{sinc}\!\left(\frac{n\pi}{4}\right) .
    $$

    (c)

    | $n$ | 0 | 1 | 2 | 3 | 4 | 5 |
    |---|---|---|---|---|---|---|
    | $D_n$ | $\tfrac34$ | $\tfrac{3\sqrt2}{2\pi} \approx 0.675$ | $\tfrac{3}{2\pi} \approx 0.477$ | $\tfrac{\sqrt2}{2\pi} \approx 0.225$ | 0 | $-\tfrac{3\sqrt2}{10\pi} \approx -0.135$ |

    $D_{-n} = D_n$. $D_5$ is negative, so its phase is $\pi$.

    (d) $D_n = 0$ when $n/4$ is a nonzero integer: $n = \pm4, \pm8, \pm12, \dots$

    (e) Using $2D_n\cos(n\omega_0 t)$ for each pair:

    $$
    x(t) \approx 0.75 + 1.350\cos\!\left(\tfrac{\pi t}{2}\right) + 0.955\cos(\pi t) + 0.450\cos\!\left(\tfrac{3\pi t}{2}\right) .
    $$

    (f) At $t = 0$ the signal is continuous, so the series gives 3. At $t = 0.5$ it jumps from 3 to 0, so the series gives the midpoint $1.5$. At $t = 2$ it is continuous at 0, so the series gives 0. Check on $D_0$: the area of one pulse is $3 \times 1 = 3$, divided by the period 4 gives $0.75$. ✓

![Partial sums of the pulse train for N = 1, 3 and 25 against the target pulse of height 3 on -0.5 to 0.5, with dots marking the midpoint 1.5 at the pulse edges](img/s04-partial-sums.svg)
*Partial sums $D_0 + \sum_{n=1}^{N} 2D_n\cos(n\omega_0 t)$ for Example 3. More harmonics sharpen the edges, and the value at the jump approaches the midpoint 1.5 (1.70, 1.39, 1.52 for $N = 1, 3, 25$). The ripple near each edge is the Gibbs overshoot (L5 p.5).*

![Line spectrum: blue lines of height |D_n| every pi/2 rad/s, under a dashed envelope (3/4)|sinc(omega/2)| that touches zero at multiples of 2 pi](img/s04-line-spectrum.svg)
*Magnitude spectrum of Example 3. The lines are samples of the envelope $\tfrac34\lvert\operatorname{sinc}(\omega/2)\rvert$ at $\omega = n\pi/2$; they vanish where the envelope hits zero, at $\omega = 2\pi k$, which is every fourth line. The envelope is the transform of one pulse, divided by $T_0$ ([S5](s05-fourier-transform.md)).*

## Properties: reuse known coefficients

Write $x(t) \overset{\text{FS}}{\longleftrightarrow} D_n$ and $y(t) \overset{\text{FS}}{\longleftrightarrow} E_n$, with the same $T_0$ (L5 pp.5–6).

| Property | Signal | Coefficients | Note |
|---|---|---|---|
| Linearity | $ax(t) + by(t)$ | $aD_n + bE_n$ | needs a common harmonic grid |
| Time shift | $x(t - t_s)$ | $D_n e^{-jn\omega_0 t_s}$ | magnitudes unchanged, phases change |
| Time reversal | $x(-t)$ | $D_{-n}$ | |
| Time scaling, $a > 0$ | $x(at)$ | $D_n$ | new fundamental $a\omega_0$, period $T_0/a$ |
| Conjugation | $x^*(t)$ | $D_{-n}^*$ | |
| Real signal | | $D_{-n} = D_n^*$ | conjugate symmetry |
| Real and even | | $D_n$ real, $D_{-n} = D_n$ | e.g. the centred pulse |

Notes:

- **Shift.** Substitute $t - t_s$ in the synthesis sum; each term picks up $e^{-jn\omega_0 t_s}$. A shift by half a period gives $e^{-jn\pi} = (-1)^n$; a shift by a quarter period gives $e^{-jn\pi/2}$.
- **Scaling** does not change the coefficients, only the frequencies they sit at. For $x(at - c)$, write $a(t - c/a)$ first, then apply the shift with the **new** fundamental $a\omega_0$ (L5 p.7 practice hint).
- **Conjugate symmetry.** A real signal has $|D_{-n}| = |D_n|$ and opposite phases. Its coefficients can still be complex, for example when the signal is not even.
- **Adding a constant** changes only $D_0$.

**Derived coefficients.** Let $p(t) \overset{\text{FS}}{\longleftrightarrow} C_n$ be a known pulse train. Subtracting a copy shifted by half a period (generalising L5 p.7, which takes $P/T_0 = 1/2$):

$$
x(t) = p(t) - p(t - T_0/2) \overset{\text{FS}}{\longleftrightarrow} D_n = C_n\left(1 - e^{-jn\omega_0 T_0/2}\right) = C_n\left[1 - (-1)^n\right] .
$$

The factor $1 - (-1)^n$ is 0 for every even $n$, including $n = 0$, and 2 for odd $n$. So **all even harmonics vanish**, whatever $p$ is (generalising L5 p.7), and the odd ones double. Any zeros of $C_n$ itself vanish as well.

!!! exam "On the exam"
    Midterm 1 ended with a periodic waveform built from a pulse and a shifted, negated copy. After finding its coefficients, you had to list every nonzero index $n$ with $D_n = 0$ and name the factor in the formula responsible. To find such indices, look for the zeros of each factor separately: one from the shift (like $1 - (-1)^n$) and one from the sinc.

**Example 4.** Let $p(t)$ be the centred unit-height pulse train with $P = 2$ s and $T_0 = 5$ s, with coefficients $C_n$. Define $x(t) = 2p(t) - 2p(t - 2.5)$.

(a) Give $C_n$.

(b) Without a new integral, find $D_n$ for $x(t)$ in terms of $C_n$.

(c) Find $D_0$ and check it against the waveform.

(d) List the indices $n \ne 0$ for which $D_n = 0$, and name the factor that causes each group.

(e) Evaluate $D_1$ and $D_3$, with magnitude and phase in $(-\pi, \pi]$.

(f) Let $y(t) = x(t - 1.25)$. Give the magnitude and phase of its coefficients at $n = 1$ and $n = 3$.

(g) Check (b) against a symmetry of $x(t)$.

??? success "Solution"
    (a) $\omega_0 = 2\pi/5$ rad/s and $P/T_0 = 2/5$, so $C_n = \frac25\operatorname{sinc}\!\left(\frac{2\pi n}{5}\right)$.

    (b) Linearity and the shift rule with $t_s = 2.5 = T_0/2$, where $n\omega_0 t_s = n\pi$:

    $$
    D_n = 2C_n - 2C_n e^{-jn\pi} = 2C_n\left[1 - (-1)^n\right] .
    $$

    (c) $D_0 = 2C_0(1 - 1) = 0$. The waveform is $+2$ for 2 s and $-2$ for 2 s in each period, so its average is 0. ✓

    (d) Two groups:

    - **every even $n$**: the factor $1 - (-1)^n$ is 0;
    - **odd multiples of 5** ($\pm5, \pm15, \dots$): $C_n = 0$ because $\sin(2\pi n/5) = 0$ when $n/5$ is an integer.

    The surviving harmonics are odd and not divisible by 5: $\pm1, \pm3, \pm7, \pm9, \pm11, \dots$

    (e) For odd $n$, $D_n = 4C_n = \frac{8}{5}\operatorname{sinc}\!\left(\frac{2\pi n}{5}\right) = \frac{4\sin(2\pi n/5)}{\pi n}$.

    $$
    D_1 = \frac{4\sin(2\pi/5)}{\pi} \approx 1.211, \qquad D_3 = \frac{4\sin(6\pi/5)}{3\pi} \approx -0.249 .
    $$

    $D_1$ has magnitude 1.211 and phase 0. $D_3$ has magnitude 0.249 and phase $\pi$.

    (f) $t_s = 1.25 = T_0/4$, so each coefficient is multiplied by $e^{-jn\pi/2}$; magnitudes stay 1.211 and 0.249.

    - $n = 1$: $1.211e^{-j\pi/2}$, phase $-\pi/2$.
    - $n = 3$: $-0.249e^{-j3\pi/2} = -0.249j$, which is $0.249e^{-j\pi/2}$, phase $-\pi/2$.

    (g) $x$ is real and even: $x(-t) = 2p(t) - 2p(t + 2.5)$, and $p(t + 2.5) = p(t - 2.5)$ since $p$ has period 5. Real and even means real, even coefficients, and $2C_n[1 - (-1)^n]$ is real and unchanged by $n \to -n$. ✓

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"\\(x(t) = \\cos(4t) + \\sin(2\\pi t)\\) is periodic. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"The frequency ratio \\(4/(2\\pi) = 2/\\pi\\) is irrational, so no \\(\\omega_0\\) has both 4 and \\(2\\pi\\) as integer multiples, and the sum never repeats (L5 p.9 practice 4)."},
  {"type":"num","q":"A signal with period 3 s equals 4 for \\(0 \\lt t \\lt 1\\) and \\(-2\\) for \\(1 \\lt t \\lt 3\\). What value does its Fourier series converge to at \\(t = 1\\)?","answer":1,"why":"At a jump the series converges to the midpoint of the two one-sided values: \\((4 + (-2))/2 = 1\\) (L5 p.1)."},
  {"type":"num","q":"A real periodic signal has \\(D_3 = 2e^{-j2\\pi/5}\\). Give the phase of \\(D_{-3}\\) in \\((-\\pi, \\pi]\\).","answer":1.2566370614359172,"unit":"rad","why":"A real signal has \\(D_{-n} = D_n^*\\), so \\(D_{-3} = 2e^{j2\\pi/5}\\), with phase \\(2\\pi/5 \\approx 1.257\\) rad (L5 p.6)."},
  {"type":"num","q":"A unit-height pulse train has pulse width 0.3 ms and period 1.2 ms. What is the smallest positive \\(n\\) with \\(D_n = 0\\)?","answer":4,"why":"\\(D_n = (P/T_0)\\,\\mathrm{sinc}(n\\pi P/T_0)\\) with \\(P/T_0 = 1/4\\); it vanishes when \\(n/4\\) is a nonzero integer, first at \\(n = 4\\) (L5 p.4)."},
  {"type":"num","q":"A real periodic signal has \\(\\omega_0 = 2\\) rad/s and \\(D_2 = 1.5 - 2j\\). In its real cosine form, what is the amplitude of the term at 4 rad/s?","answer":5,"why":"\\(D_2e^{j4t} + D_2^*e^{-j4t} = 2|D_2|\\cos(4t + \\angle D_2)\\), and \\(2|D_2| = 2\\sqrt{1.5^2 + 2^2} = 5\\) (L5 p.6)."},
  {"type":"mcq","q":"If \\(x(t)\\) has coefficients \\(D_n\\) with fundamental \\(\\omega_0\\), what are the coefficients of \\(x(t - t_s)\\)?","options":["\\(D_n e^{jn\\omega_0 t_s}\\)","\\(D_n e^{-jn\\omega_0 t_s}\\)","\\(D_n e^{-j\\omega_0 t_s}\\)","\\(D_n\\), unchanged"],"answer":1,"why":"Substituting \\(t - t_s\\) in the synthesis sum multiplies each term by \\(e^{-jn\\omega_0 t_s}\\): magnitudes stay, phases change; the shift of harmonic \\(n\\) is \\(n\\) times that of the fundamental, so the \\(n\\) cannot be dropped (L5 p.6)."},
  {"type":"tf","q":"A real periodic signal always has real Fourier-series coefficients. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"\\(\\sin(\\omega_0 t)\\) is real but has \\(D_1 = 1/(2j) = -j/2\\); a real signal only needs \\(D_{-n} = D_n^*\\), and real coefficients need the signal to be even as well (L5 p.6)."},
  {"type":"mcq","q":"\\(x(t)\\) has period \\(T_0\\) and coefficients \\(D_n\\). Which describes the series of \\(x(3t)\\)?","options":["Coefficients \\(D_n/3\\), fundamental \\(\\omega_0\\)","Coefficients \\(D_{3n}\\), fundamental \\(\\omega_0\\)","Coefficients \\(D_n\\), fundamental \\(3\\omega_0\\)","Coefficients \\(3D_n\\), fundamental \\(\\omega_0/3\\)"],"answer":2,"why":"\\(x(3t) = \\sum_n D_n e^{jn(3\\omega_0)t}\\): the same coefficients on a harmonic grid three times wider, with period \\(T_0/3\\) (L5 p.6)."},
  {"type":"open","q":"Let \\(p(t)\\) be a periodic pulse train with coefficients \\(C_n\\). Show that \\(x(t) = p(t) - p(t - T_0/2)\\) has \\(D_n = C_n[1 - (-1)^n]\\), and say which harmonics of \\(x\\) vanish whatever the duty ratio.","model":"By linearity and the shift rule, \\(D_n = C_n - C_n e^{-jn\\omega_0 T_0/2}\\). Since \\(\\omega_0 T_0 = 2\\pi\\), the exponent is \\(-jn\\pi\\) and \\(e^{-jn\\pi} = (-1)^n\\), so \\(D_n = C_n[1 - (-1)^n]\\). The bracket is 0 for every even \\(n\\), including \\(n = 0\\), so all even harmonics and the average vanish; odd ones are \\(2C_n\\), which are zero only where \\(C_n\\) itself is (generalising L5 p.7)."},
  {"type":"open","q":"Explain why a real periodic signal has \\(D_{-n} = D_n^*\\), and how each pair \\(D_n, D_{-n}\\) turns into one real sinusoid.","model":"Conjugating the synthesis sum gives \\(x^*(t) = \\sum_n D_{-n}^* e^{jn\\omega_0 t}\\). If \\(x\\) is real, \\(x^* = x\\), and coefficients are unique, so \\(D_n = D_{-n}^*\\). Writing \\(D_n = |D_n|e^{j\\phi_n}\\), the pair sums to \\(|D_n|(e^{j(n\\omega_0 t + \\phi_n)} + e^{-j(n\\omega_0 t + \\phi_n)}) = 2|D_n|\\cos(n\\omega_0 t + \\phi_n)\\): amplitude twice the coefficient magnitude, phase equal to the angle of \\(D_n\\) (L5 p.6)."}
]
</script>
