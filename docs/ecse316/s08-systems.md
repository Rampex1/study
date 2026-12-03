# S8. Systems: properties, LTI, filters and interconnection

*Lecture 9, Systems, pp. 1–8*

A system maps an input signal to an output signal. Six yes/no properties describe how it behaves, and the most useful class, linear and time-invariant (LTI) systems, is described completely by its impulse response $h$: the output is a convolution in time and a product in frequency. Midterm 2 asked you to test properties of a system and to read causality and stability off an impulse response.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/s08-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s08-concepts.html" title="S8 concept map" loading="lazy"></iframe>

## Systems and state

A **system** $\mathcal{H}$ maps an input $x$ to an output $y = \mathcal{H}[x]$, in continuous or discrete time (L9 p.1). Three examples from the lecture:

- **Ideal amplifier:** $y(t) = Gx(t)$. With $G = 100$, the input $0.02\cos 5t$ becomes $2\cos 5t$.
- **Mass on a spring** (no damping): Newton's law gives $m\ddot y + ky = f(t)$, where $f$ is the applied force and $y$ the displacement. The input alone does not fix the output: you also need the **state**, the initial position and velocity, because earlier forces may have left the mass displaced or moving.
- **Thermostat:** a controller compares the set point $r(t)$ with the measured temperature $T(t)$ and acts on the error $e = r - T$. Using the measured output to choose the input is **feedback**; see [Interconnection](#interconnection) below.

    ```mermaid
    flowchart LR
      R["set point r(t)"] -->|+| S(("Σ"))
      S -->|"error e"| C["controller"]
      C -->|"heater power"| P["heater and room"]
      P --> T["temperature T(t)"]
      T -->|"− measured"| S
    ```

For a system with state, $\mathcal{H}[x]$ is only defined once the initial state is given (L9 p.1).

## Six system properties

The definitions are the same in continuous and discrete time (L9 pp.2–4). To show a property **holds**, prove it for every input. To show it **fails**, one concrete counterexample is enough, and it is usually faster.

| Property | Definition | Typical counterexample when it fails |
|---|---|---|
| Memoryless | $y$ at each time depends only on $x$ at that same time | an output sample that uses $x$ at another time, e.g. $x[n - 1]$ |
| Causal | $y$ never depends on future inputs: inputs that agree up to $t_0$ give outputs that agree up to $t_0$ | two inputs equal up to $t_0$ whose outputs differ at $t_0$ |
| Linear | $\mathcal{H}[ax_1 + bx_2] = a\mathcal{H}[x_1] + b\mathcal{H}[x_2]$ for all inputs and scalars | the zero input giving a nonzero output; doubling the input not doubling the output |
| Time invariant (TI) | if $x(t) \mapsto y(t)$ then $x(t - t_0) \mapsto y(t - t_0)$ for every $t_0$ | one input and one shift where "shift then apply" differs from "apply then shift" |
| BIBO stable | every bounded input, $\lvert x \rvert \le M_x$, gives a bounded output, $\lvert y \rvert \le M_y$ | one bounded input whose output grows without bound |
| Invertible | distinct inputs give distinct outputs, so $\mathcal{H}^{-1}[\mathcal{H}[x]] = x$ | two different inputs with the same output |

**How to run each test** (L9 pp.2–4):

- **Linear.** Feed $x_3 = ax_1 + bx_2$, write $\mathcal{H}[x_3]$ and compare with $ay_1 + by_2$. The echo $y[n] = x[n] + \tfrac12 x[n - 2]$ passes; squaring fails because $\mathcal{H}[2x] = 4x^2 \ne 2x^2$. **Quick screen:** with $a = b = 0$, a linear system must map the zero input to the zero output, so any added constant, as in $y = x + 2$, breaks linearity.
- **Time invariant.** Compute both sides of the definition. Let $x_s(t) = x(t - t_0)$.
    - Shift then apply: replace **every** $x(\cdot)$ in the rule by $x_s(\cdot)$, leaving $t$ outside $x$ alone.
    - Apply then shift: replace **every** $t$ in $y(t)$, including any $t$ outside $x$, by $t - t_0$.

    A fixed delay $y = x(t - \tau)$ passes. Reversal $y = x(-t)$ fails: shift then apply gives $x(-t - t_0)$, apply then shift gives $x(-t + t_0)$ (L9 p.3). **Red flags** (generalising L9 p.3): a coefficient that depends on $t$ or $n$ (such as $t\,x(t)$ or $\cos(5t)\,x(t)$), reversal, and time scaling $x(2t)$.

- **Causal.** Look at every argument of $x$: anything later than the present ($x[n + 1]$, $x(2t)$ for $t > 0$) makes the system noncausal. A system can have memory and still be causal: $x[n - 1]$ looks back, not ahead (L9 p.2).
- **BIBO.** Bound $\lvert y \rvert$ with the triangle inequality, as for the echo: $\lvert y[n] \rvert \le M_x + \tfrac12 M_x = \tfrac32 M_x$. To disprove it, try $x = 1$ or a step: the accumulator $y[n] = \sum_{k \le n} x[k]$ turns $u[n]$ into $(n + 1)u[n]$, which grows without bound (L9 p.3).
- **Invertible.** Solve for $x$ in terms of $y$ ($y = 2x$ gives $x = y/2$), or find two inputs with the same output ($y = x^2$ sends both $1$ and $-1$ to $1$) (L9 p.4).

!!! exam "On the exam"
    Midterm 2 gave a discrete-time rule that multiplies a delayed input by a gain depending on $n$, and asked whether it is linear and whether it is time invariant. Each verdict needed either a short algebraic check or one specific input that breaks the property. A gain that depends on time keeps linearity but breaks time invariance.

**Example 1.** For each system, decide whether it is memoryless, causal, linear, time invariant, BIBO stable and invertible. Back every "no" with a concrete counterexample.

(a) $y[n] = (n - 1)\,x[n + 1]$.

(b) $y(t) = x(t) + 2$.

(c) $y[n] = x[n] - x[n - 1]$.

(d) $y(t) = x(2t)$.

??? success "Solution"
    (a) **Memory:** yes, $y[n]$ uses $x[n + 1]$, not $x[n]$. **Causal: no.** $x_1 = 0$ and $x_2 = \delta[n - 1]$ agree for $n \le 0$, but $y_2[0] = (0 - 1)x_2[1] = -1 \ne 0 = y_1[0]$.

    **Linear: yes.** $\mathcal{H}[ax_1 + bx_2] = (n - 1)\left(ax_1[n + 1] + bx_2[n + 1]\right) = ay_1[n] + by_2[n]$.

    **TI: no.** Take $x = \delta[n]$: $y[n] = (n - 1)\delta[n + 1] = -2\delta[n + 1]$, since the impulse sits at $n = -1$. Shift the input by 1: $\mathcal{H}[\delta[n - 1]] = (n - 1)\delta[n] = -\delta[n]$. But the shifted output is $y[n - 1] = -2\delta[n]$. Different, because the gain $(n - 1)$ is read at a different $n$.

    **BIBO: no.** $x[n] = 1$ is bounded by 1, but $y[n] = n - 1$ is not bounded.

    **Invertible: no.** $x = \delta[n - 2]$ gives $(n - 1)\delta[n - 1] = 0$ for every $n$ (the gain is 0 exactly where the impulse lands), the same output as $x = 0$.

    (b) **Memoryless, causal, TI** (a shifted input gives $x(t - t_0) + 2 = y(t - t_0)$), **BIBO** ($\lvert y \rvert \le M_x + 2$) and **invertible** ($x = y - 2$). **Linear: no.** $x = 0$ gives $y = 2 \ne 0$.

    (c) **Causal, linear, TI.** **Memory:** uses $x[n - 1]$. **BIBO:** $\lvert y[n] \rvert \le \lvert x[n] \rvert + \lvert x[n - 1] \rvert \le 2M_x$. **Invertible: no.** $x = 0$ and $x = 1$ (a constant) both give $y = 0$: the difference loses the constant level.

    (d) **Linear:** $\mathcal{H}[ax_1 + bx_2] = ax_1(2t) + bx_2(2t)$. **BIBO:** $\lvert y \rvert \le M_x$. **Invertible:** $x(t) = y(t/2)$.

    **Memory, and causal: no.** $y(1) = x(2)$. With $x_1 = 0$ and $x_2 = u(t - 1.5)$, the inputs agree for $t \le 1$ but $y_2(1) = x_2(2) = 1 \ne 0$.

    **TI: no.** Take $x = u(t)$ and $t_0 = 1$. Shift then apply: $\mathcal{H}[u(t - 1)] = u(2t - 1)$ switches on at $t = 0.5$. Apply then shift: $y(t - 1) = u(2t - 2)$ switches on at $t = 1$.

    | | Memoryless | Causal | Linear | TI | BIBO | Invertible |
    |---|---|---|---|---|---|---|
    | (a) $(n - 1)x[n + 1]$ | no | no | yes | no | no | no |
    | (b) $x(t) + 2$ | yes | yes | no | yes | yes | yes |
    | (c) $x[n] - x[n - 1]$ | no | yes | yes | yes | yes | no |
    | (d) $x(2t)$ | no | no | yes | no | yes | yes |

    Check: only (c) is LTI. Its impulse response is $\delta[n] - \delta[n - 1]$, which is causal with $\sum\lvert h \rvert = 2$, matching the bound $2M_x$ above (see [Properties from h](#properties-from-the-impulse-response)).

## Zero-input and zero-state response

When the system is governed by linear equations, superposition applies to the input and the initial state **together** (L9 p.4). The output splits into two parts:

$$
y(t) = y_{zi}(t) + y_{zs}(t) .
$$

- **Zero-input response** $y_{zi}$: keep the initial state, set the input to 0. For the spring, $m\ddot y_{zi} + ky_{zi} = 0$ with $y_{zi}(0) = y_0$, $\dot y_{zi}(0) = v_0$. With $v_0 = 0$ the mass oscillates as $y_{zi} = y_0\cos(\omega_n t)$, $\omega_n = \sqrt{k/m}$: **zero input does not mean zero output.**
- **Zero-state response** $y_{zs}$: set the initial state to 0 (here zero displacement and zero velocity), keep the input. It is due entirely to the input.

Adding the two equations gives the forced equation, and adding the initial conditions gives $y_0, v_0$, so the sum is the full response (L9 p.4). Consequences:

- Doubling the input doubles $y_{zs}$ only; $y_{zi}$ stays the same, so the total does **not** double unless the state is zero.
- The zero-state part is the linear input-output map. From here on, unless a state is given, "the output of an LTI system" means $y_{zs}$ (L9 p.5).

[S9](s09-laplace.md#solving-a-differential-equation) computes both parts with the Laplace transform.

## LTI systems: impulse response and frequency response

Let $h(t) = \mathcal{H}[\delta(t)]$ with zero initial state. For an LTI system every zero-state output is a convolution (L9 p.5), worked in detail in [S3](s03-convolution.md) and, for sequences, [S6](s06-dt-dtft.md#discrete-time-convolution):

$$
y(t) = (x * h)(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau , \qquad y[n] = (x * h)[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k] .
$$

!!! exam "On the exam"
    Midterm 2 gave a two-sample impulse response and a two-sample input and wanted the output as a sum of weighted, shifted unit impulses, with the working shown. Write $y[n] = \sum_k x[k]h[n - k]$ as a sum of shifted copies of $h$ in a small table, as in [S6 Example 3](s06-dt-dtft.md#discrete-time-convolution).

**A system is a filter.** Convolution in time is multiplication in frequency ([S5](s05-fourier-transform.md#properties), [S6](s06-dt-dtft.md#dtft-properties)), so (L9 p.5)

$$
Y(\omega) = X(\omega)H(\omega), \qquad Y_d(\Omega) = X_d(\Omega)H_d(\Omega), \quad H_d(\Omega + 2\pi) = H_d(\Omega) .
$$

$H$ is the **frequency response**. At each frequency, $\lvert H \rvert$ scales the amplitude, $\angle H$ shifts the phase, and $H = 0$ removes the component. Because the product acts frequency by frequency,

$$
X(\omega) = 0 \implies Y(\omega) = 0 :
$$

**an LTI system creates no new frequencies** (L9 p.5). For a single tone, $\cos(\omega_0 t) \mapsto \lvert H(\omega_0) \rvert\cos\left(\omega_0 t + \angle H(\omega_0)\right)$ for a real $h$ (derived from the product rule, since $H(-\omega_0) = H^*(\omega_0)$). A **nonlinear** system can create new ones: squaring $\cos(\omega_0 t)$ gives $\tfrac12 + \tfrac12\cos(2\omega_0 t)$ (derived), with components at 0 and $2\omega_0$. So can a **time-varying** one, such as the modulator of [S5](s05-fourier-transform.md#modulation).

## Ideal filters

An ideal filter has gain 1 in its **passband** and 0 in its **stopband** (L9 p.6).

| Type | Continuous time $H(\omega)$ | Discrete time $H_d(\Omega)$ on $[-\pi, \pi]$ |
|---|---|---|
| Low-pass | 1 for $\lvert\omega\rvert \le \omega_c$, 0 for $\lvert\omega\rvert > \omega_c$ | 1 for $\lvert\Omega\rvert \le \Omega_c$, 0 for $\Omega_c < \lvert\Omega\rvert \le \pi$ |
| High-pass | 0 for $\lvert\omega\rvert \le \omega_c$, 1 for $\lvert\omega\rvert > \omega_c$ | 0 for $\lvert\Omega\rvert \le \Omega_c$, 1 for $\Omega_c < \lvert\Omega\rvert \le \pi$ |
| Band-pass | 1 for $\omega_1 < \lvert\omega\rvert < \omega_2$, else 0 | 1 for $\Omega_1 < \lvert\Omega\rvert < \Omega_2$, else 0 |

In discrete time the formula gives **one period**, $-\pi \le \Omega \le \pi$, with $0 < \Omega_c < \pi$ or $0 < \Omega_1 < \Omega_2 < \pi$; $H_d$ repeats every $2\pi$ (L9 p.6). Two consequences:

- A discrete-time **low-pass** filter also passes everything near $\pm 2\pi, \pm 4\pi, \dots$, since those labels name the same low-frequency sequences ([S6](s06-dt-dtft.md#frequency-labels-repeat-every-2pi)).
- A discrete-time **high-pass** filter passes a band around $\Omega = \pi$, the fastest possible oscillation $(-1)^n$, and its passband ends at $\pi$. In continuous time the high-pass band runs on to infinity.

![Six panels. Left column, continuous time: a low-pass rectangle of height 1 between minus omega c and omega c; a high-pass that is 1 outside that interval; a band-pass with rectangles between omega 1 and omega 2 on each side. Right column, discrete time from minus 2 pi to 2 pi: the same three shapes drawn in blue on the shaded period from minus pi to pi, with grey dashed copies repeating every 2 pi outside it](img/s08-ideal-filters.svg)
*Ideal filters (L9 p.6). In discrete time only the shaded period is specified; the dashed copies follow from $H_d(\Omega + 2\pi) = H_d(\Omega)$.*

**Filtering a sum of tones in discrete time.** Process one tone at a time:

1. Reduce each frequency into $[-\pi, \pi]$ by subtracting a multiple of $2\pi$ ([S6](s06-dt-dtft.md#frequency-labels-repeat-every-2pi)). For a cosine, drop the sign of the reduced frequency. For a sine, a negative reduced frequency flips the amplitude's sign.
2. Compare $\lvert\Omega\rvert$ with the passband. An ideal filter keeps the tone unchanged (gain 1, no phase shift) or removes it.
3. Add the surviving tones. Write the output with the reduced frequencies.

The constant term is the tone at $\Omega = 0$.

!!! tip "Practice"
    L9 p.14 practice 1 filters a four-term input through an ideal band-pass; one of its tones only lands in the passband's range after reduction. Work it after Example 2.

**Example 2.** An ideal discrete-time band-pass filter has $H_d(\Omega) = 1$ for $\pi/3 < \lvert\Omega\rvert < 2\pi/3$ and $H_d(\Omega) = 0$ elsewhere in $[-\pi, \pi]$. The input is

$$
x[n] = 2 + 4\cos\!\left(\frac{\pi n}{2}\right) - 3\cos\!\left(\frac{5\pi n}{4}\right) + 2\sin\!\left(\frac{8\pi n}{5}\right) + \cos\!\left(\frac{\pi n}{6}\right) .
$$

(a) List every passband of $H_d$ in $[-2\pi, 2\pi]$.

(b) Write each input frequency in $[-\pi, \pi]$ and rewrite $x[n]$ with those frequencies.

(c) Find $y[n]$.

(d) Check (c) without reducing the frequencies.

??? success "Solution"
    (a) One period gives $(-2\pi/3, -\pi/3)$ and $(\pi/3, 2\pi/3)$. Shifting each by $\pm 2\pi$ and keeping what lies in $[-2\pi, 2\pi]$ adds $(-5\pi/3, -4\pi/3)$ and $(4\pi/3, 5\pi/3)$. Four passbands in all.

    (b)

    | Term | Frequency | In $[-\pi, \pi]$ | Rewritten | $\lvert\Omega\rvert$ in passband? |
    |---|---|---|---|---|
    | $2$ | 0 | 0 | $2$ | no |
    | $4\cos(\pi n/2)$ | $\pi/2$ | $\pi/2$ | $4\cos(\pi n/2)$ | yes ($\pi/3 < \pi/2 < 2\pi/3$) |
    | $-3\cos(5\pi n/4)$ | $5\pi/4$ | $5\pi/4 - 2\pi = -3\pi/4$ | $-3\cos(3\pi n/4)$ | no ($3\pi/4 > 2\pi/3$) |
    | $2\sin(8\pi n/5)$ | $8\pi/5$ | $8\pi/5 - 2\pi = -2\pi/5$ | $-2\sin(2\pi n/5)$ | yes ($\pi/3 < 2\pi/5 < 2\pi/3$) |
    | $\cos(\pi n/6)$ | $\pi/6$ | $\pi/6$ | $\cos(\pi n/6)$ | no |

    The sine changes sign because $\sin(-2\pi n/5) = -\sin(2\pi n/5)$; the cosine does not, because cosine is even.

    (c) Only two tones survive, each with gain 1:

    $$
    y[n] = 4\cos\!\left(\frac{\pi n}{2}\right) - 2\sin\!\left(\frac{2\pi n}{5}\right) .
    $$

    Every output frequency was already in the input. ✓

    (d) Compare the original frequencies with the passbands from (a): $5\pi/4 \approx 1.25\pi$ lies in no passband (the nearest is $4\pi/3 \approx 1.33\pi$ to $5\pi/3$), while $8\pi/5 = 1.6\pi$ lies in $(4\pi/3, 5\pi/3)$. Same verdicts. ✓ Numerically, all five tones repeat every $\operatorname{lcm}(1, 4, 8, 5, 12) = 120$ samples; zeroing the FFT bins of $x$ outside the passband over one period of 120 samples reproduces $y[n]$ to $10^{-13}$.

![Two panels over Omega from minus pi to pi with the passbands from pi/3 to 2 pi/3 drawn as dashed orange rectangles. Top, the input: stems of height 2 at 0, 0.5 at plus and minus pi/6, 1 at plus and minus 2 pi/5, 2 at plus and minus pi/2 and 1.5 at plus and minus 3 pi/4. Bottom, the output: only the stems at plus and minus 2 pi/5 and plus and minus pi/2 remain](img/s08-bandpass-tones.svg)
*Example 2. A tone of amplitude $A$ has coefficient $A/2$ on each of $e^{\pm j\Omega n}$; the constant has 2 at $\Omega = 0$. Only the tones at $2\pi/5$ (the folded $8\pi/5$) and $\pi/2$ fall inside the passband.*

## Interconnection

LTI systems combine into larger LTI systems; the rules below are for zero-state responses and hold in continuous and discrete time (L9 p.7).

**Parallel.** The same input drives both systems and their outputs add.

```mermaid
flowchart LR
    X["x"] --> H1["h1"]
    X --> H2["h2"]
    H1 --> S(("+"))
    H2 --> S
    S --> Y["y"]
```

$$
y = x * h_1 + x * h_2 = x * (h_1 + h_2): \qquad h = h_1 + h_2, \quad H = H_1 + H_2 .
$$

**Cascade.** The output of the first is the input of the second.

```mermaid
flowchart LR
    X["x"] --> H1["h1"] -->|"y1"| H2["h2"] --> Y["y"]
```

$$
y = (x * h_1) * h_2 = x * (h_1 * h_2): \qquad h = h_1 * h_2, \quad H = H_1H_2 .
$$

Convolution is commutative, so the order of two LTI blocks in cascade does not matter (L9 p.7).

**Negative feedback.** The output, processed by $B$, is subtracted from the input to form the error $E$.

```mermaid
flowchart LR
    X["X(ω)"] -->|"+"| S(("Σ"))
    S -->|"E(ω)"| G["G(ω)"]
    G --> Y["Y(ω)"]
    Y --> B["B(ω)"]
    B -->|"−"| S
```

From $E = X - BY$ and $Y = GE$: $Y = GX - GBY$, so (L9 p.7)

$$
H(\omega) = \frac{Y(\omega)}{X(\omega)} = \frac{G(\omega)}{1 + G(\omega)B(\omega)} .
$$

With **positive** feedback ($E = X + BY$) the denominator is $1 - GB$. Feedback is best handled in the frequency (or Laplace) domain; in time it would be a convolution equation in $y$ (derived; not on the slides).

**Example 3.** Two discrete-time LTI systems have $h_1[n] = 2\delta[n] - \delta[n - 1]$ and $h_2[n] = \delta[n] + \delta[n - 1]$.

(a) Find the overall impulse response $h_p$ of the parallel connection and $h_c$ of the cascade.

(b) Which connection is memoryless? Are both causal?

(c) If $\lvert x[n] \rvert \le 1$ for all $n$, bound $\lvert y[n] \rvert$ for each connection using its impulse response. For the cascade, give an input that reaches the bound.

(d) In continuous time, a block $G(\omega) = \dfrac{4}{2 + j\omega}$ is placed in negative feedback with a constant $B(\omega) = 0.5$. Find the closed-loop $H(\omega)$, its impulse response, and compare the gain at $\omega = 0$ with that of $G$ alone.

??? success "Solution"
    (a) Parallel: add the samples.

    $$
    h_p[n] = (2 + 1)\delta[n] + (-1 + 1)\delta[n - 1] = 3\delta[n] .
    $$

    Cascade: convolve, or multiply polynomials in $z = e^{-j\Omega}$: $(2 - z)(1 + z) = 2 + z - z^2$, so

    $$
    h_c[n] = 2\delta[n] + \delta[n - 1] - \delta[n - 2] .
    $$

    (b) The parallel connection is $y[n] = 3x[n]$, memoryless: its impulse response is $G\delta[n]$ with $G = 3$ (L9 p.8). Both are causal: $h_p$ and $h_c$ are zero for $n < 0$.

    (c) $\lvert y[n] \rvert = \left\lvert\sum_k h[k]x[n - k]\right\rvert \le \sum_k \lvert h[k] \rvert$ when $\lvert x \rvert \le 1$ (L9 p.8). Parallel: $\lvert y \rvert \le 3$. Cascade: $\lvert y \rvert \le 2 + 1 + 1 = 4$.

    The bound is reached when every product $h[k]x[n - k]$ is $+\lvert h[k] \rvert$. At $n = 2$, choose $x[2] = \operatorname{sign}h_c[0] = 1$, $x[1] = \operatorname{sign}h_c[1] = 1$, $x[0] = \operatorname{sign}h_c[2] = -1$, and 0 elsewhere:

    $$
    y[2] = h_c[0]x[2] + h_c[1]x[1] + h_c[2]x[0] = 2 + 1 + 1 = 4 .
    $$

    `np.convolve([-1, 1, 1], [2, 1, -1])` gives `[-2, 1, 4, 0, -1]`. ✓

    (d)

    $$
    H(\omega) = \frac{\dfrac{4}{2 + j\omega}}{1 + \dfrac{4}{2 + j\omega}\cdot 0.5} = \frac{4}{2 + j\omega + 2} = \frac{4}{4 + j\omega} .
    $$

    From $e^{-at}u(t) \leftrightarrow 1/(a + j\omega)$ ([S5](s05-fourier-transform.md#transforms-from-the-definition)), $h(t) = 4e^{-4t}u(t)$. At $\omega = 0$: $G(0) = 2$ but $H(0) = 1$. The feedback halves the low-frequency gain and moves the corner of $\lvert H \rvert$ from 2 rad/s to 4 rad/s.

    Check at $\omega = 3$ rad/s: $G(3)/(1 + 0.5G(3))$ and $4/(4 + 3j)$ both give $0.64 - 0.48j$. ✓

!!! tip "Practice"
    L9 p.14 practice 2 puts two short impulse responses in parallel and in cascade; one connection turns out memoryless. Work it with the steps of Example 3.

## Properties from the impulse response

If a system is already known to be LTI, its impulse response settles four of the six properties (L9 p.8).

| Property | Condition on $h$ | Why |
|---|---|---|
| Causal | $h(t) = 0$ for $t < 0$; $h[n] = 0$ for $n < 0$ | in $y[n] = \sum_k h[k]x[n - k]$, a term with $k < 0$ uses the future sample $x[n - k]$ |
| BIBO stable | $\displaystyle\int_{-\infty}^{\infty}\lvert h(t) \rvert\,dt < \infty$; $\displaystyle\sum_{n=-\infty}^{\infty}\lvert h[n] \rvert < \infty$ | then $\lvert y \rvert \le M_x\int\lvert h \rvert$ for every $t$ |
| Memoryless | $h(t) = G\delta(t)$; $h[n] = G\delta[n]$ | then $y = Gx$ |
| Invertible | some $h_{inv}$ with $h * h_{inv} = \delta$, i.e. $H_{inv} = 1/H$ | the inverse undoes $h$ in cascade |

- **BIBO is "if and only if"** for LTI systems (L9 p.8). The bound $M_y = M_x\int\lvert h \rvert$ proves sufficiency.
- **Impulses in $h$:** each impulse $c\,\delta(t - t_1)$ adds $\lvert c \rvert$ to the bound (L9 p.8).
- **Examples from the lecture:** $e^{-2t}u(t)$ is causal and stable ($\int\lvert h \rvert = 1/2$); $e^{t}u(t)$ is causal and unstable.
- **The inverse need not be causal.** The one-sample delay $\delta[n - 1]$ is undone by the advance $\delta[n + 1]$ (L9 p.8).

!!! exam "On the exam"
    Midterm 2 finished its systems question with a 2-mark part: for the LTI system it had just convolved, decide causality and BIBO stability, each with a one-line reason. Read both straight off $h[n]$: which indices are nonzero, and whether $\sum\lvert h[n] \rvert$ is finite.

**Example 4.** Each system is LTI with the given impulse response. Decide causality and BIBO stability, giving the value of $\sum\lvert h \rvert$ or $\int\lvert h \rvert$ when it is finite. In (c), find a bounded input with an unbounded output. In (d), find the inverse system.

(a) $h[n] = (0.5)^n u[n + 2]$.

(b) $h(t) = e^{-3t}u(t) + \delta(t - 1)$.

(c) $h(t) = \cos(2t)\,u(t)$.

(d) $h[n] = \delta[n] - 0.5\,\delta[n - 1]$.

??? success "Solution"
    (a) $u[n + 2]$ switches on at $n = -2$, so $h[-2] = 0.5^{-2} = 4 \ne 0$ and $h[-1] = 2 \ne 0$: **not causal.** The sum is geometric:

    $$
    \sum_{n=-2}^{\infty}0.5^n = 4 + 2 + \sum_{n=0}^{\infty}0.5^n = 4 + 2 + 2 = 8 < \infty ,
    $$

    so it is **BIBO stable**, with $\lvert y \rvert \le 8M_x$.

    (b) Both terms vanish for $t < 0$: **causal.** $\displaystyle\int_0^\infty e^{-3t}\,dt + \lvert 1 \rvert = \frac13 + 1 = \frac43$: **BIBO stable.**

    (c) **Causal.** Over each interval of length $\pi$, $\int\lvert\cos 2t \rvert\,dt = 2$, so $\int_0^\infty\lvert h \rvert\,dt = \infty$: **not BIBO stable.** Counterexample: $x(t) = \cos(2t)u(t)$, bounded by 1. For $t \ge 0$,

    $$
    y(t) = \int_0^t \cos(2\tau)\cos\big(2(t - \tau)\big)\,d\tau = \frac{t}{2}\cos 2t + \frac14\sin 2t ,
    $$

    using $\cos A\cos B = \tfrac12[\cos(A - B) + \cos(A + B)]$. The first term grows like $t/2$. Numerical integration at $t = 1, 5, 20$ s gives $0.0193$, $-2.234$ and $-6.483$, matching the formula. The input sits exactly at the frequency where $h$ oscillates, so the output keeps building up.

    (d) $h$ is causal and stable ($\sum\lvert h \rvert = 1.5$). Try $h_{inv}[n] = (0.5)^n u[n]$:

    $$
    (h * h_{inv})[n] = 0.5^n u[n] - 0.5\cdot 0.5^{n - 1}u[n - 1] = 0.5^n\left(u[n] - u[n - 1]\right) = \delta[n] . \checkmark
    $$

    In frequency, $H_d = 1 - 0.5e^{-j\Omega}$ and $H_{inv} = 1/(1 - 0.5e^{-j\Omega})$, the DTFT of $0.5^n u[n]$ ([S6](s06-dt-dtft.md#the-causal-geometric-sequence)). This inverse is causal and stable ($\sum = 2$). Numerically, `np.convolve([1, -0.5], 0.5**np.arange(30))` is $1, 0, 0, \dots$ up to the truncation at the end.

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"The system \\(y[n] = x[n] + 1\\) is linear. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"A linear system must send the zero input to the zero output (take \\(a = b = 0\\) in superposition), but \\(x = 0\\) gives \\(y[n] = 1\\) (L9 p.2)."},
  {"type":"tf","q":"The modulator \\(y(t) = \\cos(5t)\\,x(t)\\) is linear and time invariant. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"It is linear but not time invariant: \\(\\delta(t) \\mapsto \\delta(t)\\), yet \\(\\delta(t - \\pi/5) \\mapsto \\cos(\\pi)\\delta(t - \\pi/5) = -\\delta(t - \\pi/5)\\), not the shifted output (TI test, L9 p.3)."},
  {"type":"tf","q":"If the input to an LTI system is \\(3\\cos(2t) + \\cos(5t)\\), its zero-state output has no component at 4 rad/s. Decide, and write a one-sentence justification or counterexample before checking.","answer":true,"why":"\\(Y(\\omega) = X(\\omega)H(\\omega)\\) is zero wherever \\(X\\) is zero, so the output can only contain components at 2 and 5 rad/s (possibly scaled, shifted or removed); a nonlinear system such as a squarer could create 4 rad/s (L9 p.5)."},
  {"type":"mcq","q":"An ideal discrete-time high-pass filter has \\(H_d(\\Omega) = 1\\) for \\(\\pi/2 \\lt |\\Omega| \\le \\pi\\) and 0 for \\(|\\Omega| \\le \\pi/2\\). Which input passes through unchanged?","options":["\\(\\cos(7\\pi n/4)\\)","\\(\\cos(5\\pi n/4)\\)","\\(\\cos(2\\pi n)\\)","\\(\\cos(\\pi n/3)\\)"],"answer":1,"why":"Reduce to \\([-\\pi, \\pi]\\): \\(5\\pi/4 \\to -3\\pi/4\\), and \\(3\\pi/4 \\gt \\pi/2\\) passes; \\(7\\pi/4 \\to -\\pi/4\\) is stopped, \\(\\cos(2\\pi n) = 1\\) is \\(\\Omega = 0\\), and \\(\\pi/3\\) is below the cutoff (L9 p.6)."},
  {"type":"mcq","q":"A linear system with a nonzero initial state is driven by \\(x(t)\\). The input is doubled and the initial state is kept. What happens to the output?","options":["The whole output doubles, because the system is linear","Only the zero-input part doubles","Only the zero-state part doubles; the zero-input part is unchanged","Neither part changes, because the state fixes the output"],"answer":2,"why":"\\(y = y_{zi} + y_{zs}\\); \\(y_{zi}\\) depends only on the initial state and \\(y_{zs}\\) is linear in the input, so only \\(y_{zs}\\) doubles and the total does not double (L9 p.4)."},
  {"type":"num","q":"A block \\(G(\\omega) = 10/(1 + j\\omega)\\) is placed in negative feedback with the constant \\(B(\\omega) = 0.4\\). Find the closed-loop gain \\(H(0)\\).","answer":2,"why":"\\(H = G/(1 + GB)\\) with \\(G(0) = 10\\): \\(H(0) = 10/(1 + 4) = 2\\) (L9 p.7)."},
  {"type":"num","q":"\\(h_1[n] = \\delta[n] + 3\\delta[n-1]\\) and \\(h_2[n] = 2\\delta[n] - \\delta[n-1]\\) are connected in cascade. Find \\(h[1]\\) of the overall system.","answer":5,"why":"\\(h = h_1 * h_2\\): \\(h[1] = h_1[0]h_2[1] + h_1[1]h_2[0] = 1(-1) + 3(2) = 5\\); the full response is \\(2, 5, -3\\) (L9 p.7)."},
  {"type":"num","q":"An LTI system has \\(h[n] = (-0.8)^n u[n]\\) and the input satisfies \\(|x[n]| \\le 2\\). Find the output bound \\(M_x\\sum|h[n]|\\).","answer":10,"why":"\\(\\sum|h[n]| = \\sum_{n \\ge 0} 0.8^n = 1/(1 - 0.8) = 5\\), so \\(|y[n]| \\le 2 \\cdot 5 = 10\\) (L9 p.8)."},
  {"type":"open","q":"An LTI system has \\(h(t) = e^{-t}u(t + 2)\\). Decide whether it is causal and whether it is BIBO stable, justifying each from \\(h\\).","model":"Not causal: \\(h(-1) = e \\ne 0\\), and any nonzero \\(h\\) at negative time means the output uses future input values. BIBO stable: \\(\\int|h|\\,dt = \\int_{-2}^{\\infty} e^{-t}\\,dt = e^{2} \\approx 7.39\\), which is finite, so \\(|y| \\le 7.39M_x\\) (L9 p.8)."},
  {"type":"open","q":"For the undamped mass on a spring, explain the zero-input and zero-state responses and why the total response is their sum.","model":"The zero-input response keeps the initial position and velocity and sets the force to zero; with \\(\\dot y(0) = 0\\) it is \\(y_0\\cos(\\omega_n t)\\), \\(\\omega_n = \\sqrt{k/m}\\), so zero input does not give zero output. The zero-state response keeps the force and sets position and velocity to zero. Adding the two equations gives the forced equation and adding their initial conditions gives the true ones, so by linearity \\(y = y_{zi} + y_{zs}\\) (L9 p.4)."}
]
</script>
