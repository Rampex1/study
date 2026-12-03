# S1. Signals, energy and power

*Lecture 3, Signals, operations, and impulses, pp. 1–3*

A signal is a quantity indexed by time (or position). This page sorts signals along two independent axes, defines periodicity, and measures a signal's size with energy and average power. Energy and power come back in every later section and are a reliable 2-mark short answer.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/s01-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s01-concepts.html" title="S1 concept map" loading="lazy"></iframe>

## Signals and their classification

A **signal** assigns a value to each index. The index is usually time, but it can be position or several variables at once:

- $x(t)$: sound pressure at time $t$ (one-dimensional, continuous index);
- $x[n]$: the $n$th temperature reading (one-dimensional, integer index);
- $I(x, y)$ or $I[m, n]$: an image (two-dimensional).

The dimension of a signal is the number of independent variables, not the number of values it takes (L3 p.1).

Two classifications describe a signal, and they are **separate questions**:

| Question | Answer A | Answer B |
|---|---|---|
| Where is it defined in time? | **Continuous time:** $x(t)$ is defined for every real $t$ | **Discrete time:** $x[n]$ is defined only at integers $n$; uniform samples sit at $t = nT_s$ |
| What values can it take? | **Analog amplitude:** any value in a range | **Digital amplitude:** a finite set of levels, such as $\{0, 1, 2\}$ |

All four combinations exist. A continuous-time signal can be digital (a switch that is on or off at every instant), and a discrete-time signal can be analog (samples stored with full precision).

![Four panels: continuous-time analog, continuous-time digital, discrete-time analog and discrete-time digital versions of the same waveform](img/s01-ct-dt-grid.svg)
*The same waveform in all four classes. Top row: defined at every instant. Bottom row: defined only at sample times. Right column: amplitudes rounded to a few levels.*

A continuous-time signal may have jumps; "continuous time" says nothing about the curve being continuous. Rounding samples to integers changes the amplitude class (analog to digital) but not the time class.

### Periodic signals

$x(t)$ is **periodic** if some $T > 0$ satisfies

$$
x(t + T) = x(t) \quad \text{for all } t.
$$

If $T$ is a period, so are $2T, 3T, \dots$ The **fundamental period** $T_0$ is the smallest positive period, when one exists. A signal with no such $T$ is **aperiodic**.

- $A\cos(\omega_0 t + \theta)$ with $A \ne 0$ and $\omega_0 > 0$ has $T_0 = 2\pi/\omega_0$. The amplitude and the phase do not change $T_0$.
- A constant is periodic with every $T > 0$, so it has no smallest period and no fundamental period.
- A one-sided signal such as $\cos(t)\,u(t)$ is not periodic: the condition must hold for all $t$, including $t < 0$.

## Energy and average power

The signed area $\int x(t)\,dt$ is a poor measure of size because positive and negative parts cancel: $+1$ on $[0,1)$ followed by $-1$ on $[1,2)$ has zero area. Squaring the magnitude makes every contribution nonnegative (L3 p.2).

**Signal energy**

$$
E_x = \int_{-\infty}^{\infty} |x(t)|^2 \, dt .
$$

For real signals $|x(t)|^2 = x^2(t)$. $x$ is an **energy signal** if $0 < E_x < \infty$.

**Average power**

$$
P_x = \lim_{T \to \infty} \frac{1}{2T} \int_{-T}^{T} |x(t)|^2 \, dt .
$$

The window $[-T, T]$ has length $2T$, which is the number you divide by. $x$ is a **power signal** if $0 < P_x < \infty$.

**The two classes exclude each other.** If $E_x$ is finite, the integral over $[-T, T]$ is at most $E_x$, so the average is at most $E_x/(2T) \to 0$. If $P_x$ is finite and nonzero, $E_x$ must be infinite, since finite energy would have forced zero power:

$$
0 < E_x < \infty \implies P_x = 0, \qquad 0 < P_x < \infty \implies E_x = \infty .
$$

$P_x = 0$ on its own does not tell you whether $E_x$ is finite. The zero signal ($E_x = P_x = 0$) is treated separately and is in neither class.

### Periodic signals

For a periodic signal, every period contributes the same energy, so the long-time average equals the average over one period. Any full period works:

$$
P_x = \frac{1}{T_0} \int_{t_a}^{t_a + T_0} |x(t)|^2 \, dt .
$$

A nonzero periodic signal has infinite energy (infinitely many equal, positive contributions), so it is a power signal whenever one period has finite energy.

A special case: if $s(t) = \sum_k p(t - kT)$ is built from nonoverlapping copies of a pulse $p$ with energy $E_p$, one period contains exactly one copy, so

$$
P_s = \frac{E_p}{T}, \qquad E_s = \infty .
$$

### Standard results

| Signal | $E_x$ | $P_x$ | Class |
|---|---|---|---|
| $A$ for $0 \le t < D$, else 0 | $\lvert A\rvert^2 D$ | 0 | energy |
| $e^{-at}$ for $t \ge 0$, else 0 ($a > 0$) | $\dfrac{1}{2a}$ | 0 | energy |
| constant $C \ne 0$ for all $t$ | $\infty$ | $\lvert C\rvert^2$ | power |
| $A\cos(\omega_0 t + \theta)$, $A \ne 0$, $\omega_0 > 0$ | $\infty$ | $\dfrac{A^2}{2}$ | power |
| $t$ | $\infty$ | $\infty$ | neither |
| $1/\sqrt{1 + \lvert t\rvert}$ | $\infty$ | 0 | neither |

Notes on the table (L3 pp.2–3):

- The exponential lasts forever but still has finite energy. Infinite duration does not imply infinite energy.
- For the sinusoid, use $\cos^2\theta = \tfrac12(1 + \cos 2\theta)$. The $\cos 2\theta$ part averages to zero, leaving $A^2/2$. Phase and frequency do not matter.
- "Neither" has two flavours: both measures infinite (a growing signal), or infinite energy with zero power (a signal that decays too slowly). For $1/\sqrt{1+|t|}$ the integral over $[-T, T]$ is $2\ln(1+T)$, which grows without bound, but $\ln(1+T)/T \to 0$.

!!! exam "On the exam"
    Midterm 1 had a 2-mark short answer on a signal made of nonoverlapping, evenly spaced copies of one finite-energy pulse: decide whether its total energy is finite, and write its average power using the pulse energy and the spacing. The answer is infinite energy and $P = E_p/T$. Example 2 works a concrete version.

**Example 1.** Classify each signal as an energy signal, a power signal or neither, and give $E_x$ and $P_x$. Work from the definitions.

(a) $x_a(t) = 5$ for $0 \le t < 0.4$, and 0 otherwise.

(b) $x_b(t) = 3e^{-2t}$ for $t \ge 0$, and 0 for $t < 0$.

(c) $x_c(t) = -5\cos(3t + 1)$.

(d) $x_d(t) = 3$ for $t \ge 0$, and 0 for $t < 0$.

(e) $x_e(t) = \sqrt{|t|}$.

(f) $x_f(t) = (1 + |t|)^{-1/4}$.

??? success "Solution"
    (a) Finite pulse: $E = \int_0^{0.4} 25\,dt = 25(0.4) = 10$. Finite energy forces $P = 0$. **Energy signal**, $E = 10$, $P = 0$.

    (b) $E = \int_0^\infty 9e^{-4t}\,dt = 9 \cdot \dfrac{1}{4} = 2.25$, the $1/(2a)$ result with $a = 2$, scaled by $3^2$. $P = 0$. **Energy signal**.

    (c) A sinusoid with amplitude 5: $P = 5^2/2 = 12.5$. The minus sign, the phase 1 rad and the frequency 3 rad/s do not change it. $E = \infty$. **Power signal**.

    (d) Only half the window is nonzero:

    $$
    \frac{1}{2T}\int_{-T}^{T} |x_d|^2\,dt = \frac{1}{2T}\int_0^T 9\,dt = \frac{9T}{2T} = 4.5 .
    $$

    $P = 4.5$ (half of the two-sided constant's 9), and $E = \lim 9T = \infty$. **Power signal**.

    (e) $|x_e|^2 = |t|$, so $\int_{-T}^{T}|t|\,dt = T^2$ and the average is $T^2/(2T) = T/2 \to \infty$. Both $E$ and $P$ are infinite. **Neither**.

    (f) $|x_f|^2 = (1+|t|)^{-1/2}$, so

    $$
    \int_{-T}^{T} (1+|t|)^{-1/2}\,dt = 2\int_0^T (1+t)^{-1/2}\,dt = 4\left(\sqrt{1+T} - 1\right) \to \infty,
    $$

    and the average is $4(\sqrt{1+T}-1)/(2T) \to 0$, since $\sqrt{T}/T \to 0$. $E = \infty$, $P = 0$. **Neither**.

    **Check.** Every finite-energy answer (a, b) has $P = 0$, and every power signal (c, d) has $E = \infty$, as the exclusion rule requires. Numerically, at $T = 1000$ the window average in (f) is 0.061, still falling.

**Example 2.** Let $p(t) = 2(1 - t)$ for $0 \le t < 1$ and 0 otherwise, and let $s(t) = \sum_{k=-\infty}^{\infty} p(t - 2k)$.

![A periodic train of falling ramps: each copy starts at height 2 at an even time and falls to 0 one second later, then stays at 0 for one second](img/s01-pulse-train.svg)
*$s(t)$: one copy of $p(t)$ every 2 s, with a 1 s gap between copies.*

(a) Find the pulse energy $E_p$.

(b) Is the total energy of $s$ finite? Explain in one sentence.

(c) Find $P_s$ from $E_p$ and the spacing.

(d) Check (c) with the periodic power formula, integrating over the window $[0.5, 2.5]$.

(e) The pulse height is doubled and the spacing is cut to 1 s (copies now touch but do not overlap). Find the new average power.

??? success "Solution"
    (a)

    $$
    E_p = \int_0^1 4(1-t)^2\,dt = 4\left[-\frac{(1-t)^3}{3}\right]_0^1 = \frac{4}{3} \approx 1.333 .
    $$

    (b) No. Each of the infinitely many copies adds $4/3$, so $E_s = \infty$.

    (c) One period ($T_0 = 2$ s) holds exactly one copy:

    $$
    P_s = \frac{E_p}{T_0} = \frac{4/3}{2} = \frac{2}{3} \approx 0.667 .
    $$

    (d) On $[0.5, 2.5]$ the signal is the tail of the copy at 0 (on $[0.5, 1)$) and the head of the copy at 2 (on $[2, 2.5)$):

    $$
    \int_{0.5}^{1} 4(1-t)^2\,dt + \int_{2}^{2.5} 4(3-t)^2\,dt = \frac{4}{3}(0.125) + \frac{4}{3}(0.875) = \frac{4}{3} .
    $$

    Dividing by $T_0 = 2$ gives $2/3$ again. The window cut the pulse in two, but a full period still holds one pulse's worth of energy.

    (e) Doubling the height multiplies $E_p$ by $2^2 = 4$, giving $16/3$. With spacing 1 s, $P = (16/3)/1 = 16/3 \approx 5.333$.

    **Check.** Averaging $s^2(t)$ numerically over $[-1000, 1000]$ gives 0.6667, matching (c).

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"mcq","q":"A digital audio recorder stores a 16-bit number 48,000 times per second. How is the stored signal classified?","options":["Continuous time, analog amplitude","Continuous time, digital amplitude","Discrete time, analog amplitude","Discrete time, digital amplitude"],"answer":3,"why":"Values exist only at sample instants (discrete time), and 16 bits allow only a finite set of levels (digital amplitude). The two classifications are independent (L3 p.1)."},
  {"type":"tf","q":"A signal whose value is only ever 0 or 1 must be a discrete-time signal. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"Counterexample: a switch state defined at every instant t is continuous time with digital amplitude; time and amplitude are separate classifications (L3 p.1)."},
  {"type":"num","q":"Find the fundamental period of \\(x(t) = 3\\cos(8t - 1)\\).","answer":0.7853981633974483,"unit":"s","why":"\\(T_0 = 2\\pi/\\omega_0 = 2\\pi/8 = \\pi/4 \\approx 0.785\\) s; amplitude and phase do not affect it (L3 p.1; L5 p.4)."},
  {"type":"tf","q":"The constant signal \\(x(t) = 5\\) has a fundamental period. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"Every \\(T > 0\\) is a period of a constant, so there is no smallest positive period; the fundamental period is defined only when one exists (L3 p.1)."},
  {"type":"num","q":"A signal equals \\(-4\\) for \\(1 \\le t \\lt 2.5\\) and 0 elsewhere. Find its energy \\(E_x\\).","answer":24,"why":"\\(E_x = |A|^2 D = 16 \\times 1.5 = 24\\); the sign of the amplitude does not matter (L3 p.2)."},
  {"type":"num","q":"Find the average power \\(P_x\\) of \\(x(t) = 6\\cos(5t + 0.3)\\).","answer":18,"why":"\\(P_x = A^2/2 = 36/2 = 18\\); frequency and phase do not change the power of a sinusoid (L3 p.3)."},
  {"type":"mcq","q":"You find that a nonzero signal has \\(P_x = 0\\). What can you conclude about \\(E_x\\)?","options":["\\(E_x\\) must be finite, so it is an energy signal","\\(E_x\\) must be infinite, so it is in neither class","Nothing yet: \\(E_x\\) may be finite or infinite","\\(E_x = 0\\), because energy and power vanish together"],"answer":2,"why":"Finite energy forces zero power, but zero power does not force finite energy: \\(1/\\sqrt{1+|t|}\\) has \\(P_x = 0\\) and \\(E_x = \\infty\\) (L3 pp.2–3)."},
  {"type":"tf","q":"A signal that is nonzero for all \\(t \\ge 0\\) cannot be an energy signal. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"Counterexample: \\(e^{-at}u(t)\\) with \\(a > 0\\) is nonzero for all \\(t \\ge 0\\) yet has \\(E_x = 1/(2a)\\); infinite duration does not imply infinite energy (L3 p.2)."},
  {"type":"open","q":"Explain why a nonzero periodic signal can never be an energy signal, and give the formula you would use instead to measure its size.","model":"Each period contributes the same positive amount of energy, and there are infinitely many periods, so \\(E_x = \\infty\\). Use average power over one full period, \\(P_x = \\frac{1}{T_0}\\int_{t_a}^{t_a+T_0} |x(t)|^2\\,dt\\), which is finite when one period has finite energy, so the signal is a power signal (L3 p.3)."}
]
</script>
