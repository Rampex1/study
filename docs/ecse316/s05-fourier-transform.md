# S5. Fourier transform

*Lecture 6, Fourier transforms, pp. 1–11*

The Fourier transform extends the Fourier series of [S4](s04-fourier-series.md) to signals that do not repeat: discrete harmonics become a continuous frequency variable $\omega$, and the coefficients $D_n$ become a function $X(\omega)$. With a handful of pairs and properties you can transform most exam signals without a new integral. Midterm 1 spent a 15-mark question on it, and the modulation spectrum appeared in the short answers.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/s05-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s05-concepts.html" title="S5 concept map" loading="lazy"></iframe>

## From Fourier series to the transform

Take an isolated pulse $x(t)$ that is zero outside $[-\tau, \tau]$, and repeat it every $T_0 > 2\tau$ to make the **periodic extension** $x_{T_0}(t) = \sum_k x(t - kT_0)$ (L6 p.1). On the centred period it equals $x$, so its coefficients are

$$
D_n = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(t)\,e^{-jn\omega_0 t}\,dt .
$$

The integral is the same calculation at each frequency $n\omega_0$. Let the frequency vary continuously and name the result (L6 p.2):

$$
X(\omega) = \int_{-\infty}^{\infty} x(t)\,e^{-j\omega t}\,dt , \qquad D_n = \frac{1}{T_0}X(n\omega_0) .
$$

$X(\omega)$ depends only on the isolated pulse, not on $T_0$. **The coefficients of any periodic extension are samples of $X$, spaced $\omega_0$ apart and scaled by $1/T_0$.**

Now let $T_0 \to \infty$. The spacing $\Delta\omega = \omega_0 = 2\pi/T_0$ shrinks, $1/T_0 = \Delta\omega/2\pi$, and the series becomes a Riemann sum (L6 pp.2–3):

$$
x_{T_0}(t) = \frac{1}{2\pi}\sum_{n} X(n\Delta\omega)\,e^{jn\Delta\omega t}\,\Delta\omega \;\longrightarrow\; x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(\omega)\,e^{j\omega t}\,d\omega .
$$

**The transform pair** (L6 p.3), written $x(t) \overset{\text{FT}}{\longleftrightarrow} X(\omega)$, with $\omega$ in rad/s:

$$
X(\omega) = \int_{-\infty}^{\infty} x(t)\,e^{-j\omega t}\,dt \quad \text{(analysis)}, \qquad x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(\omega)\,e^{j\omega t}\,d\omega \quad \text{(synthesis)} .
$$

Analysis has the minus sign; synthesis has the plus sign and the $1/2\pi$. The course writes $X(\omega)$, not $X(j\omega)$.

| | Fourier series | Fourier transform |
|---|---|---|
| Frequencies | harmonics $n\omega_0$ | every real $\omega$ |
| Description | coefficients $D_n$ | function $X(\omega)$, a spectral density |
| Rebuild | sum over $n$ | integral over $\omega$ |

**Existence.** If $\int |x(t)|\,dt < \infty$ the analysis integral exists. At a jump, synthesis gives the midpoint, as for the series. Constants and sinusoids are not absolutely integrable; they get transforms with impulses (below).

## Transforms from the definition

**Causal exponential** (L6 p.4). For $a > 0$:

$$
e^{-at}u(t) \overset{\text{FT}}{\longleftrightarrow} \int_0^\infty e^{-(a + j\omega)t}\,dt = \left[\frac{-e^{-(a + j\omega)t}}{a + j\omega}\right]_0^\infty = \frac{1}{a + j\omega} .
$$

The upper limit vanishes because $|e^{-(a + j\omega)t}| = e^{-at} \to 0$; that is where $a > 0$ is needed.

**Rectangular pulse** (derived here; L6 p.11 practice 2). For $p(t) = 1$ on $|t| < P/2$ and 0 elsewhere:

$$
P(\omega) = \int_{-P/2}^{P/2} e^{-j\omega t}\,dt = \frac{e^{-j\omega P/2} - e^{j\omega P/2}}{-j\omega} = \frac{2\sin(\omega P/2)}{\omega} = P\operatorname{sinc}\!\left(\frac{\omega P}{2}\right) .
$$

- $P(0) = P$, the area of the pulse. Evaluate $\omega = 0$ directly in the integral, or use $\operatorname{sinc}(0) = 1$.
- Zeros where $\omega P/2 = k\pi$: at $\omega = 2\pi k/P$, $k \ne 0$. The first positive zero is $2\pi/P$. A **wider pulse has a narrower spectrum**.
- $P(\omega)$ is real and changes sign; where it is negative, its phase is $\pi$ (phase taken in $(-\pi, \pi]$).

**Two-sided exponential** (derived here; L6 p.11 practice 1). Split the integral at $t = 0$:

$$
e^{-a|t|} \overset{\text{FT}}{\longleftrightarrow} \int_{-\infty}^{0} e^{(a - j\omega)t}\,dt + \int_0^\infty e^{-(a + j\omega)t}\,dt = \frac{1}{a - j\omega} + \frac{1}{a + j\omega} = \frac{2a}{a^2 + \omega^2} .
$$

The signal is real and even, and so is its transform.

!!! exam "On the exam"
    Midterm 1 asked for the transform of a rectangular pulse working only from the defining integral, with the answer written with sinc and its value at $\omega = 0$ stated. Show the integral with its limits, the antiderivative, and the step that turns the difference of exponentials into a sine.

**Example 1.** Let $x(t) = 2$ for $0 < t < 1$ and $x(t) = 0$ otherwise.

(a) Find $X(\omega)$ from the analysis integral, and write it as a sinc times a phase factor.

(b) Give $X(0)$ and check it.

(c) Find the zeros of $|X(\omega)|$.

(d) Evaluate $|X(\pi)|$ and $\angle X(\pi)$ in $(-\pi, \pi]$.

??? success "Solution"
    (a) For $\omega \ne 0$:

    $$
    X(\omega) = \int_0^1 2e^{-j\omega t}\,dt = 2\left[\frac{e^{-j\omega t}}{-j\omega}\right]_0^1 = \frac{2\left(1 - e^{-j\omega}\right)}{j\omega} .
    $$

    Factor out the half-way phase: $1 - e^{-j\omega} = e^{-j\omega/2}\left(e^{j\omega/2} - e^{-j\omega/2}\right) = e^{-j\omega/2}\,2j\sin(\omega/2)$. Then

    $$
    X(\omega) = \frac{2 \cdot 2j\sin(\omega/2)}{j\omega}\,e^{-j\omega/2} = 2\operatorname{sinc}\!\left(\frac{\omega}{2}\right)e^{-j\omega/2} .
    $$

    (b) $X(0) = \int_0^1 2\,dt = 2$, the area, and $2\operatorname{sinc}(0) = 2$. ✓

    (c) $|X(\omega)| = 2|\operatorname{sinc}(\omega/2)|$ is zero where $\sin(\omega/2) = 0$ with $\omega \ne 0$: $\omega = 2\pi k$ rad/s, $k = \pm1, \pm2, \dots$ The first positive zero is $2\pi$ rad/s.

    (d) $X(\pi) = 2\operatorname{sinc}(\pi/2)e^{-j\pi/2} = \frac{4}{\pi}e^{-j\pi/2}$. So $|X(\pi)| = 4/\pi \approx 1.273$ and $\angle X(\pi) = -\pi/2$.

    Check: $x$ is a centred pulse of width 1 and height 2, delayed by $\tfrac12$. The rect pair and the delay rule give $2 \cdot 1 \cdot \operatorname{sinc}(\omega/2)\,e^{-j\omega/2}$, the same. ✓ A numerical integration at $\omega = 1.3$ gives $1.482 - 1.127j$, matching the formula.

**Example 2.** Let $g(t) = e^{-3|t|}$.

(a) Find $G(\omega)$ by splitting the analysis integral at $t = 0$.

(b) Give $G(0)$ and the frequency where $G$ falls to half of $G(0)$.

(c) Without a new integral, find the transform of $g(t - 2)$ and say what happens to its magnitude.

??? success "Solution"
    (a) For $t < 0$, $|t| = -t$:

    $$
    G(\omega) = \int_{-\infty}^{0} e^{(3 - j\omega)t}\,dt + \int_0^\infty e^{-(3 + j\omega)t}\,dt = \frac{1}{3 - j\omega} + \frac{1}{3 + j\omega} = \frac{6}{9 + \omega^2} .
    $$

    Both limits at infinity vanish because the real part of each exponent has the right sign. $G$ is real and even, like $g$.

    (b) $G(0) = 6/9 = 2/3$. Check: the area of $g$ is $2\int_0^\infty e^{-3t}\,dt = 2/3$. ✓ Half of it: $6/(9 + \omega^2) = 1/3$ gives $\omega^2 = 9$, so $\omega = 3$ rad/s.

    (c) Delay by 2: $g(t - 2) \overset{\text{FT}}{\longleftrightarrow} \dfrac{6e^{-j2\omega}}{9 + \omega^2}$. The magnitude is unchanged; only the phase gains $-2\omega$.

## Magnitude, phase and bandwidth

$X(\omega)$ is usually complex, so you plot two things: the **magnitude spectrum** $|X(\omega)|$ and the **phase spectrum** $\angle X(\omega)$ (L6 p.5). The magnitude alone does not fix the waveform; a delay, for instance, changes only the phase.

For $X(\omega) = 1/(a + j\omega)$ (L6 p.4):

$$
|X(\omega)| = \frac{1}{\sqrt{a^2 + \omega^2}}, \qquad \angle X(\omega) = -\tan^{-1}\!\left(\frac{\omega}{a}\right) .
$$

- **Phase rule:** angle of the numerator minus angle of the denominator. Since $a > 0$, $a + j\omega$ is in the right half-plane, so $\tan^{-1}$ gives its angle directly and the phase stays in $(-\pi/2, \pi/2)$.
- **Checks:** $X(0) = 1/a$ is the area of $e^{-at}u(t)$. The magnitude is even and the phase is odd. At $\omega = a$: $|X| = 1/(a\sqrt2)$ and $\angle X = -\pi/4$.

**Where the spectrum sits.** Content at higher $|\omega|$ means faster oscillation in time (L6 p.5).

**Bandwidth** is the extent of significant content at **positive** frequencies (L6 p.5):

- **Baseband** (content from DC up to $\omega_B$): $B = \omega_B$.
- **Bandpass** (content on $[\omega_L, \omega_H]$): $B = \omega_H - \omega_L$. The centre frequency is not the bandwidth.
- These are in rad/s; divide by $2\pi$ for Hz.

The spectrum $1/\sqrt{a^2 + \omega^2}$ never reaches zero, so its strict bandwidth is infinite. An **effective bandwidth** needs a stated threshold. The usual one is the **−3 dB point**, where the magnitude is $1/\sqrt2$ of its DC value: $20\log_{10}(1/\sqrt2) \approx -3.01$ dB. For $1/(a + j\omega)$ that happens exactly at $\omega = a$.

**Example 3.** Let $x(t) = 5e^{-2t}u(t)$, with $t$ in seconds.

(a) Write $X(\omega)$, $|X(\omega)|$ and $\angle X(\omega)$.

(b) Evaluate the magnitude and phase (in $(-\pi, \pi]$) at $\omega = 0$, $2$, $6$ and $-6$ rad/s.

(c) Find the −3 dB bandwidth in rad/s and in Hz.

(d) At what frequency does $|X|$ fall to 10% of its DC value? What does this say about "the" bandwidth?

??? success "Solution"
    (a) By linearity from the causal exponential pair with $a = 2$:

    $$
    X(\omega) = \frac{5}{2 + j\omega}, \qquad |X(\omega)| = \frac{5}{\sqrt{4 + \omega^2}}, \qquad \angle X(\omega) = -\tan^{-1}\!\left(\frac{\omega}{2}\right) .
    $$

    (b)

    | $\omega$ (rad/s) | $\lvert X \rvert$ | $\angle X$ (rad) |
    |---|---|---|
    | 0 | 2.5 | 0 |
    | 2 | $5/(2\sqrt2) \approx 1.768$ | $-\pi/4 \approx -0.785$ |
    | 6 | $5/\sqrt{40} \approx 0.791$ | $-\tan^{-1}3 \approx -1.249$ |
    | $-6$ | $\approx 0.791$ | $+1.249$ |

    The magnitude is even and the phase is odd. ✓ Direct numerical integration of $\int_0^\infty 5e^{-2t}e^{-j\omega t}\,dt$ at $\omega = 6$ gives $0.25 - 0.75j$, which has these values.

    (c) $|X| = 2.5/\sqrt2$ when $4 + \omega^2 = 8$, so $\omega = 2$ rad/s, which is $2/(2\pi) \approx 0.318$ Hz.

    (d) $5/\sqrt{4 + \omega^2} = 0.25$ gives $\sqrt{4 + \omega^2} = 20$, $\omega = \sqrt{396} \approx 19.90$ rad/s. A different threshold gives a bandwidth about ten times larger, so an effective bandwidth means nothing without its threshold. Check: $X(0) = 5/2$ equals the area $\int_0^\infty 5e^{-2t}\,dt = 5/2$. ✓

![Top: magnitude 5 over the square root of 4 plus omega squared, peaking at 2.5 at omega = 0, with the -3 dB level 1.77 marked at omega = plus and minus 2. Bottom: phase falling from near pi/2 to near -pi/2, passing through pi/4 at omega = -2 and -pi/4 at omega = 2](img/s05-mag-phase.svg)
*Magnitude and phase of Example 3. The −3 dB points sit at $\omega = \pm a = \pm2$ rad/s, where the phase is $\mp\pi/4$.*

## Impulses in frequency

Constants and sinusoids have **generalized transforms** containing impulses; read an impulse by its weight (area) and its sifting action (L6 p.6).

- $\delta(t) \overset{\text{FT}}{\longleftrightarrow} 1$: sift the analysis integral at $t = 0$. An impulse contains every frequency equally.
- $1 \overset{\text{FT}}{\longleftrightarrow} 2\pi\delta(\omega)$: synthesis of $\delta(\omega)$ gives $1/2\pi$, so scale by $2\pi$. A constant has only DC.
- $e^{j\omega_0 t} \overset{\text{FT}}{\longleftrightarrow} 2\pi\delta(\omega - \omega_0)$: synthesis sifts at $\omega_0$.
- $\cos(\omega_c t) \overset{\text{FT}}{\longleftrightarrow} \pi\left[\delta(\omega - \omega_c) + \delta(\omega + \omega_c)\right]$: Euler plus linearity.
- By the same route, $\sin(\omega_c t) = \frac{1}{2j}\left(e^{j\omega_c t} - e^{-j\omega_c t}\right) \overset{\text{FT}}{\longleftrightarrow} \frac{\pi}{j}\left[\delta(\omega - \omega_c) - \delta(\omega + \omega_c)\right]$.

The weight of the impulse is $2\pi$ times the coefficient of the exponential. That rule is all you need for periodic signals (below).

## Properties

Assume $x(t) \overset{\text{FT}}{\longleftrightarrow} X(\omega)$ and $h(t) \overset{\text{FT}}{\longleftrightarrow} H(\omega)$ (L6 pp.7–9).

| Property | Time | Frequency |
|---|---|---|
| Linearity | $Ax(t) + Bh(t)$ | $AX(\omega) + BH(\omega)$ |
| Delay | $x(t - t_d)$ | $e^{-j\omega t_d}X(\omega)$ |
| Scaling, $b \ne 0$ | $x(bt)$ | $\dfrac{1}{\lvert b \rvert}X\!\left(\dfrac{\omega}{b}\right)$ |
| Reversal | $x(-t)$ | $X(-\omega)$ |
| Convolution | $(x * h)(t)$ | $X(\omega)H(\omega)$ |
| Multiplication | $x(t)h(t)$ | $\dfrac{1}{2\pi}(X * H)(\omega)$ |
| Modulation | $x(t)\cos(\omega_c t)$ | $\tfrac12\left[X(\omega - \omega_c) + X(\omega + \omega_c)\right]$ |
| Frequency shift | $x(t)e^{j\omega_c t}$ | $X(\omega - \omega_c)$ |

- **Delay** (substitute $v = t - t_d$): the magnitude is unchanged and the phase gains $-\omega t_d$.
- **Scaling** (substitute $v = bt$): compressing in time ($|b| > 1$) stretches the spectrum and lowers it by $1/|b|$. For $b < 0$ the limits flip, hence $|b|$. Reversal is the case $b = -1$.
- **Shift and scale together.** For $x(bt - c)$, write $x\big(b(t - c/b)\big)$: scale first, then delay by $c/b$, not by $c$.
- **Convolution ↔ product.** Substitute the convolution integral of [S3](s03-convolution.md) into the analysis integral and swap the order. For an LTI system, $Y(\omega) = X(\omega)H(\omega)$: a convolution becomes a multiplication.
- **Multiplication ↔ convolution**, with the factor $1/2\pi$ from the synthesis formula. Do not mix the two up: convolution in time is a product in frequency, and a product in time is a convolution in frequency.

!!! offslides "Not on the slides"
    The frequency-shift row $x(t)e^{j\omega_c t} \leftrightarrow X(\omega - \omega_c)$ is from the Midterm 1 formula sheet. Lecture 6 does not state it; its modulation example (L6 p.9) goes through the multiplication property instead. It follows from the definition: $\int x(t)e^{j\omega_c t}e^{-j\omega t}\,dt = X(\omega - \omega_c)$. Modulation is then this rule applied to the two halves of $\cos(\omega_c t)$.

**Standard pairs.** With $a > 0$, $P > 0$, $\tau > 0$:

| $x(t)$ | $X(\omega)$ | Source |
|---|---|---|
| $\delta(t)$ | $1$ | L6 p.6 |
| $1$ | $2\pi\delta(\omega)$ | L6 p.6 |
| $e^{j\omega_0 t}$ | $2\pi\delta(\omega - \omega_0)$ | L6 p.6 |
| $\cos(\omega_c t)$ | $\pi\left[\delta(\omega - \omega_c) + \delta(\omega + \omega_c)\right]$ | L6 p.6 |
| $e^{-at}u(t)$ | $\dfrac{1}{a + j\omega}$ | L6 p.4 |
| $e^{-a\lvert t \rvert}$ | $\dfrac{2a}{a^2 + \omega^2}$ | derived above; L6 p.11 practice 1 |
| $1$ for $\lvert t \rvert < P/2$, else 0 | $P\operatorname{sinc}(\omega P/2)$ | derived above; L6 p.11 practice 2; MT1 formula sheet |
| $1 - \lvert t \rvert/\tau$ for $\lvert t \rvert \le \tau$, else 0 | $\tau\operatorname{sinc}^2(\omega\tau/2)$ | derived below; L6 p.11 practice 4 |

**The triangle as a convolution** (derived here; L6 p.11 practice 4). Let $r(t) = 1$ for $|t| < \tau/2$. Convolving two equal rectangles gives a triangle ([S3](s03-convolution.md)): $(r * r)(t)$ is the overlap length $\tau - |t|$ for $|t| \le \tau$. So the unit-height triangle of half-width $\tau$ is

$$
x(t) = \frac{(r * r)(t)}{\tau} \overset{\text{FT}}{\longleftrightarrow} \frac{R(\omega)^2}{\tau} = \frac{\left[\tau\operatorname{sinc}(\omega\tau/2)\right]^2}{\tau} = \tau\operatorname{sinc}^2\!\left(\frac{\omega\tau}{2}\right) .
$$

Check: $X(0) = \tau$, the area of a triangle with base $2\tau$ and height 1. The transform is never negative and its zeros are at $\omega = 2\pi k/\tau$.

!!! exam "On the exam"
    Midterm 1 followed the from-the-definition part with a signal built from shifted copies of the same pulse, to be transformed with properties only and no fresh integral. Write the new transform in terms of the old one first, then substitute.

**Example 4.** Continue Example 1: $x(t) = 2$ on $0 < t < 1$, with $X(\omega) = 2\operatorname{sinc}(\omega/2)e^{-j\omega/2}$. Use properties only, no new integral.

(a) $w(t) = x(t) + x(-t)$. Find $W(\omega)$ and check it against the rect pair.

(b) $v(t) = x(t) - x(-t)$. Find $V(\omega)$, then $V(0)$ and $|V(\pi)|$.

(c) $z(t) = x(3t - 1)$. Find $Z(\omega)$.

(d) Check (c) by describing $z(t)$ directly.

??? success "Solution"
    (a) Reversal gives $x(-t) \leftrightarrow X(-\omega) = 2\operatorname{sinc}(\omega/2)e^{j\omega/2}$ (sinc is even). Add:

    $$
    W(\omega) = 2\operatorname{sinc}\!\left(\tfrac{\omega}{2}\right)\left(e^{-j\omega/2} + e^{j\omega/2}\right) = 4\operatorname{sinc}\!\left(\tfrac{\omega}{2}\right)\cos\!\left(\tfrac{\omega}{2}\right) = \frac{4\sin(\omega/2)\cos(\omega/2)}{\omega/2} = 4\operatorname{sinc}(\omega) .
    $$

    $w(t) = 2$ on $|t| < 1$ (the single point $t = 0$ does not matter): a pulse of width $P = 2$ and height 2, so the rect pair gives $2 \cdot 2\operatorname{sinc}(\omega) = 4\operatorname{sinc}(\omega)$. ✓ $W(0) = 4$, the area.

    (b) Subtract:

    $$
    V(\omega) = 2\operatorname{sinc}\!\left(\tfrac{\omega}{2}\right)\left(e^{-j\omega/2} - e^{j\omega/2}\right) = -4j\sin\!\left(\tfrac{\omega}{2}\right)\operatorname{sinc}\!\left(\tfrac{\omega}{2}\right) .
    $$

    $V(0) = 0$: $v$ is $+2$ on $(0, 1)$ and $-2$ on $(-1, 0)$, so its area is 0. ✓ $V(\pi) = -4j \cdot 1 \cdot \tfrac{2}{\pi} = -\tfrac{8}{\pi}j$, so $|V(\pi)| = 8/\pi \approx 2.546$. $V$ is purely imaginary because $v$ is real and odd.

    (c) Write $x(3t - 1) = x\big(3(t - \tfrac13)\big)$. Scaling: $x(3t) \leftrightarrow \tfrac13 X(\omega/3) = \tfrac23\operatorname{sinc}(\omega/6)e^{-j\omega/6}$. Then delay by $\tfrac13$, not 1:

    $$
    Z(\omega) = e^{-j\omega/3}\cdot\tfrac23\operatorname{sinc}\!\left(\tfrac{\omega}{6}\right)e^{-j\omega/6} = \tfrac23\operatorname{sinc}\!\left(\tfrac{\omega}{6}\right)e^{-j\omega/2} .
    $$

    (d) $z(t) = 2$ when $0 < 3t - 1 < 1$, that is $\tfrac13 < t < \tfrac23$: height 2, width $\tfrac13$, centred at $\tfrac12$. The rect pair and a delay of $\tfrac12$ give $2 \cdot \tfrac13\operatorname{sinc}(\omega/6)e^{-j\omega/2}$. ✓ Its area $\tfrac23$ equals $Z(0)$. The three results also match numerical integration at $\omega = 0.7, 2, 4.4$.

## Modulation

Multiplying a message $m(t)$ by a carrier $\cos(\omega_c t)$, $\omega_c > 0$, is a product in time, so it is a convolution in frequency with $\pi[\delta(\omega - \omega_c) + \delta(\omega + \omega_c)]$ (L6 p.9). Convolving with a shifted impulse shifts:

$$
y(t) = m(t)\cos(\omega_c t) \overset{\text{FT}}{\longleftrightarrow} Y(\omega) = \frac12 M(\omega - \omega_c) + \frac12 M(\omega + \omega_c) .
$$

Two half-height copies of $M$, centred at $\pm\omega_c$. If $M(\omega)$ is zero for $|\omega| > W$ and $\omega_c > W$:

- the positive-frequency band is $[\omega_c - W,\ \omega_c + W]$;
- the bandwidth is $2W$, twice the message's baseband bandwidth $W$;
- the copies do not overlap. If $\omega_c < W$ they would overlap near $\omega = 0$ and add.

This is **double-sideband suppressed-carrier** (DSB-SC) amplitude modulation: no carrier impulse appears in $Y$, only the shifted message.

!!! exam "On the exam"
    A Midterm 1 short answer gave a band-limited message multiplied by a cosine and asked for the output transform in terms of the message transform, plus where the positive-frequency band starts and ends. Two marks: the formula and the two edges.

**Example 5.** A real message $m(t)$ has $M(\omega) = 1 - |\omega|/2000$ for $|\omega| < 2000$ rad/s and $M(\omega) = 0$ otherwise. Let $y(t) = m(t)\cos(10^4 t)$.

(a) Write $Y(\omega)$ in terms of $M$.

(b) Give the band edges at positive frequency, and the bandwidths of $m$ and $y$ in rad/s and Hz.

(c) Evaluate $Y(10^4)$, $Y(9000)$ and $Y(0)$.

(d) Now let $q(t) = y(t)\cos(10^4 t)$. Find $Q(\omega)$ in terms of $M$, and say which part a low-pass filter would keep.

??? success "Solution"
    (a) $Y(\omega) = \tfrac12 M(\omega - 10^4) + \tfrac12 M(\omega + 10^4)$.

    (b) The copy at $+10^4$ occupies $[10^4 - 2000,\ 10^4 + 2000] = [8000, 12000]$ rad/s. Bandwidths:

    - message (baseband): $B_m = 2000$ rad/s $\approx 318.3$ Hz;
    - modulated (bandpass): $B_y = 12000 - 8000 = 4000$ rad/s $\approx 636.6$ Hz, twice $B_m$.

    $\omega_c = 10^4 > 2000$, so the copies do not overlap.

    (c) $Y(10^4) = \tfrac12 M(0) + \tfrac12 M(2 \times 10^4) = 0.5$. $Y(9000) = \tfrac12 M(-1000) = \tfrac12(0.5) = 0.25$. $Y(0) = \tfrac12 M(-10^4) + \tfrac12 M(10^4) = 0$.

    (d) Apply the same rule to $y$:

    $$
    Q(\omega) = \tfrac12 Y(\omega - 10^4) + \tfrac12 Y(\omega + 10^4) = \tfrac12 M(\omega) + \tfrac14 M(\omega - 2 \times 10^4) + \tfrac14 M(\omega + 2 \times 10^4) .
    $$

    A low-pass filter with cutoff between 2000 and 18000 rad/s keeps $\tfrac12 M(\omega)$, that is $\tfrac12 m(t)$. Check: $\cos^2\theta = \tfrac12 + \tfrac12\cos 2\theta$, so $q = \tfrac12 m + \tfrac12 m\cos(2 \times 10^4 t)$, and modulating at $2 \times 10^4$ gives the two quarter-height copies. ✓

![Top: a triangular message spectrum of height 1 between -2000 and 2000 rad/s. Bottom: two triangles of height 0.5 centred at -10000 and 10000 rad/s, the positive one spanning 8000 to 12000 with the width B = 4000 marked](img/s05-modulation.svg)
*Example 5. Modulation moves half-height copies of $M$ to $\pm\omega_c$. Read the band edges as $\omega_c \pm W$.*

## The transform of a periodic signal

A periodic signal is a sum of exponentials $D_n e^{jn\omega_0 t}$, and each has the transform $2\pi D_n\delta(\omega - n\omega_0)$. By linearity (L6 p.10):

$$
x(t) = \sum_n D_n e^{jn\omega_0 t} \overset{\text{FT}}{\longleftrightarrow} X(\omega) = 2\pi\sum_{n=-\infty}^{\infty} D_n\,\delta(\omega - n\omega_0) .
$$

The spectrum is a row of impulses at the harmonics, with **weights $2\pi D_n$**. For example, $3 + 4\cos(2t)$ has $D_0 = 3$ and $D_{\pm1} = 2$ with $\omega_0 = 2$, so its transform is $6\pi\delta(\omega) + 4\pi\delta(\omega - 2) + 4\pi\delta(\omega + 2)$.

**Periodic extension.** If the signal is a pulse with transform $X_p(\omega)$ repeated every $T_0$, then $D_n = X_p(n\omega_0)/T_0$ (L6 p.2). Keep three objects apart (L6 p.10):

| Object | What it is |
|---|---|
| $X_p(\omega)$ | transform of the isolated pulse, a continuous function |
| $D_n = X_p(n\omega_0)/T_0$ | series coefficients of the periodic extension |
| $2\pi\sum_n D_n\delta(\omega - n\omega_0)$ | transform of the periodic extension: impulses |

The impulse weights are $\omega_0 X_p(n\omega_0)$: samples of the pulse spectrum, scaled by $\omega_0$. Wherever $X_p$ is zero at a harmonic, that harmonic is missing from the periodic signal.

!!! exam "On the exam"
    Midterm 1 repeated its two-pulse waveform with a given period and asked for $\omega_0$, $D_0$, the relation between $D_n$ and the pulse transform, and a closed form for $D_n$ in sinc. A final part asked which harmonics vanish (see [S4](s04-fourier-series.md), Example 4).

**Example 6.** Repeat $w(t)$ from Example 4 (height 2 on $|t| < 1$, $W(\omega) = 4\operatorname{sinc}\omega$) every 3 s: $r(t) = \sum_k w(t - 3k)$.

(a) Give $\omega_0$ and $D_0$.

(b) Use $W$ to find $D_n$, and evaluate $D_1$, $D_2$, $D_3$.

(c) Which harmonics vanish, and why?

(d) Write $R(\omega)$ and give the impulse weights at $\omega = 0$, $\pm 2\pi/3$, $\pm 4\pi/3$ and $\pm 2\pi$.

(e) Check $D_n$ with the pulse-train formula from S4, and check the series at $t = 1$.

??? success "Solution"
    (a) $\omega_0 = 2\pi/3$ rad/s. $D_0 = W(0)/3 = 4/3$: area 4 per 3 s.

    (b)

    $$
    D_n = \frac{W(n\omega_0)}{T_0} = \frac43\operatorname{sinc}\!\left(\frac{2\pi n}{3}\right) .
    $$

    $D_1 = \tfrac43 \cdot \dfrac{\sin(2\pi/3)}{2\pi/3} = \dfrac{\sqrt3}{\pi} \approx 0.551$, $\ D_2 = \tfrac43 \cdot \dfrac{\sin(4\pi/3)}{4\pi/3} = -\dfrac{\sqrt3}{2\pi} \approx -0.276$, $\ D_3 = 0$.

    (c) $D_n = 0$ for $n = \pm3, \pm6, \dots$: the numerator $\sin(2\pi n/3)$ of the sinc is zero when $n$ is a multiple of 3. These harmonics sit exactly on zeros of $W(\omega)$, at $\omega = 2\pi$, $4\pi$, …

    (d) $R(\omega) = 2\pi\sum_n D_n\,\delta(\omega - 2\pi n/3)$, with weights $2\pi D_n$:

    | $\omega$ | 0 | $\pm2\pi/3$ | $\pm4\pi/3$ | $\pm2\pi$ |
    |---|---|---|---|---|
    | weight | $8\pi/3 \approx 8.378$ | $2\sqrt3 \approx 3.464$ | $-\sqrt3 \approx -1.732$ | 0 |

    (e) S4 formula with height 2, $P = 2$, $T_0 = 3$: $D_n = 2 \cdot \tfrac23\operatorname{sinc}(2\pi n/3)$, the same. ✓ The duty ratio $2/3$ makes $nP/T_0$ an integer exactly when $3 \mid n$, matching (c). At $t = 1$, $r$ jumps from 2 to 0, so the series gives 1; summing 20,000 harmonics numerically gives 1.00001. ✓

![Impulse spectrum: arrows every 2 pi/3 rad/s with weights 8 pi/3 at 0, 2 root 3 at plus and minus 2 pi/3, negative arrows at plus and minus 4 pi/3, orange dots marking zero weight at multiples of 2 pi, all under a dashed envelope omega_0 W(omega)](img/s05-periodic-ft.svg)
*Transform of the periodic signal in Example 6. The impulse weights $2\pi D_n$ are samples of $\omega_0 W(\omega)$; the samples at $\omega = 2\pi k$ land on zeros of the envelope.*

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"num","q":"\\(x(t) = 1 - |t|/2\\) for \\(|t| \\le 2\\) and 0 otherwise. Find \\(X(\\pi/2)\\).","answer":0.8105694691387022,"why":"The triangle pair with \\(\\tau = 2\\) gives \\(X(\\omega) = 2\\,\\mathrm{sinc}^2(\\omega)\\), so \\(X(\\pi/2) = 2(2/\\pi)^2 = 8/\\pi^2 \\approx 0.811\\) (L6 p.11 practice 4)."},
  {"type":"tf","q":"Compressing a signal in time, replacing \\(x(t)\\) by \\(x(2t)\\), makes its spectrum narrower. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"\\(x(2t) \\leftrightarrow \\tfrac12 X(\\omega/2)\\): every feature of the spectrum moves to twice the frequency, so it gets wider (and lower) (L6 p.7)."},
  {"type":"num","q":"Find \\(|X(4)|\\) for \\(x(t) = 6e^{-3t}u(t)\\).","answer":1.2,"why":"\\(X(\\omega) = 6/(3 + j\\omega)\\), so \\(|X(4)| = 6/\\sqrt{9 + 16} = 1.2\\) (L6 p.4)."},
  {"type":"num","q":"For \\(X(\\omega) = 1/(2 + j\\omega)\\), give \\(\\angle X(\\omega)\\) at \\(\\omega = -2\\sqrt{3}\\) rad/s, in \\((-\\pi, \\pi]\\).","answer":1.0471975511965976,"unit":"rad","why":"\\(\\angle X = -\\tan^{-1}(\\omega/2) = -\\tan^{-1}(-\\sqrt3) = \\pi/3 \\approx 1.047\\) rad; the phase is odd, so negative frequencies get positive phase (L6 p.4)."},
  {"type":"mcq","q":"If \\(x(t) \\leftrightarrow X(\\omega)\\) and \\(h(t) \\leftrightarrow H(\\omega)\\), what is the transform of the product \\(x(t)h(t)\\)?","options":["\\(X(\\omega)H(\\omega)\\)","\\((X \\ast H)(\\omega)\\)","\\(2\\pi X(\\omega)H(\\omega)\\)","\\(\\frac{1}{2\\pi}(X \\ast H)(\\omega)\\)"],"answer":3,"why":"A product in time is a convolution in frequency, with \\(1/2\\pi\\) from the synthesis formula; \\(X(\\omega)H(\\omega)\\) belongs to a convolution in time (L6 p.8)."},
  {"type":"num","q":"What is the weight of the impulse at \\(\\omega = 5\\) rad/s in the transform of \\(x(t) = 4 + 3\\cos(5t)\\)?","answer":9.42477796076938,"why":"\\(D_1 = 3/2\\), and a periodic signal's transform has weights \\(2\\pi D_n\\), so \\(2\\pi \\cdot 1.5 = 3\\pi \\approx 9.42\\); equivalently \\(3 \\cdot \\pi\\) from the cosine pair (L6 pp.6, 10)."},
  {"type":"num","q":"\\(M(\\omega)\\) is zero for \\(|\\omega| \\gt 300\\) rad/s. What is the upper edge of the positive-frequency band of \\(m(t)\\cos(5000t)\\), with \\(t\\) in seconds?","answer":5300,"rtol":0,"atol":0.5,"unit":"rad/s","why":"\\(Y(\\omega) = \\tfrac12 M(\\omega - 5000) + \\tfrac12 M(\\omega + 5000)\\); the copy at 5000 spans \\([4700, 5300]\\) rad/s, bandwidth 600 rad/s (L6 p.9)."},
  {"type":"tf","q":"The −3 dB point of \\(X(\\omega) = 1/(a + j\\omega)\\), \\(a \\gt 0\\), is at \\(\\omega = a/\\sqrt{2}\\). Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"\\(|X(a)| = 1/\\sqrt{2a^2} = |X(0)|/\\sqrt2\\), so the −3 dB point is at \\(\\omega = a\\) (L6 p.5)."},
  {"type":"open","q":"An isolated pulse \\(x(t)\\) has transform \\(X(\\omega)\\). Explain how the Fourier-series coefficients of its periodic extension with period \\(T_0\\) relate to \\(X\\), and why the transform of that periodic signal has impulses of weight \\(2\\pi D_n\\).","model":"On one centred period the extension equals \\(x\\), so \\(D_n = \\frac{1}{T_0}\\int x(t)e^{-jn\\omega_0 t}dt = X(n\\omega_0)/T_0\\): samples of \\(X\\) every \\(\\omega_0\\), scaled by \\(1/T_0\\). The periodic signal is \\(\\sum_n D_n e^{jn\\omega_0 t}\\), and each exponential transforms to \\(2\\pi\\delta(\\omega - n\\omega_0)\\), so by linearity its transform is \\(2\\pi\\sum_n D_n\\delta(\\omega - n\\omega_0)\\) (L6 pp.2, 10)."},
  {"type":"open","q":"For \\(p(t) = 1\\) on \\(|t| \\lt P/2\\), explain which of \\(p(2t)\\) and \\(p(t - t_d)\\) moves the zeros of the magnitude spectrum, and why.","model":"\\(P(\\omega) = P\\,\\mathrm{sinc}(\\omega P/2)\\) has zeros at \\(2\\pi k/P\\). Scaling gives \\(p(2t) \\leftrightarrow \\tfrac12 P(\\omega/2) = \\tfrac{P}{2}\\mathrm{sinc}(\\omega P/4)\\), whose zeros move out to \\(4\\pi k/P\\) because the pulse is half as wide. A delay only multiplies by \\(e^{-j\\omega t_d}\\), which has magnitude 1, so \\(|P(\\omega)|\\) and its zeros are unchanged; only the phase changes (L6 p.7; L6 p.11 practice 2)."}
]
</script>
