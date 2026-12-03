# S9. The Laplace transform

*Lecture 9, Systems, pp. 9–14*

The Laplace transform weights a signal by $e^{-\sigma t}$ before taking a Fourier-type integral, so it exists for growing signals that have no Fourier transform. It turns a linear differential equation with initial conditions into algebra: transform, solve for $Y(s)$, split into partial fractions, read the answer off a table. The same algebra gives the transfer function $H(s)$, whose poles decide stability.

The midterm formula sheets had no Laplace table: the six pairs and the derivative rule below were not on them.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/s09-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s09-concepts.html" title="S9 concept map" loading="lazy"></iframe>

## Definition and region of convergence

From here on, systems are causal continuous-time LTI systems and inputs are zero for $t < 0$. With the complex variable $s = \sigma + j\omega$, the **unilateral Laplace transform** is (L9 p.9)

$$
X(s) = \mathcal{L}\{x(t)\} = \int_{0^-}^{\infty} x(t)\,e^{-st}\,dt .
$$

- The lower limit $0^-$ includes an impulse at $t = 0$, so $\mathcal{L}\{\delta(t)\} = 1$.
- $e^{-st} = e^{-\sigma t}e^{-j\omega t}$: the real part $\sigma$ is an exponential weight that tames growth, and the imaginary part $\omega$ plays the role of the Fourier frequency in rad/s.

The **region of convergence (ROC)** is the set of $s$ for which the integral converges (L9 p.9). For real $a$,

$$
\mathcal{L}\{e^{at}u(t)\} = \int_0^\infty e^{-(s - a)t}\,dt = \left[\frac{-e^{-(s - a)t}}{s - a}\right]_0^\infty = \frac{1}{s - a}, \qquad \operatorname{Re}(s) > a ,
$$

because the term at infinity vanishes only when $\operatorname{Re}(s - a) > 0$. For example $e^{t}u(t)$ has no Fourier transform, but its Laplace transform $1/(s - 1)$ exists for $\operatorname{Re}(s) > 1$.

- For a unilateral transform the ROC is a **right half-plane** $\operatorname{Re}(s) > \sigma_0$, to the right of a vertical line, or the whole plane, as for $\delta(t)$ (L9 p.9).
- For a rational $X(s)$, the boundary passes through the **rightmost pole**: $\operatorname{Re}(s) > \max_p \operatorname{Re}(p)$ (L9 p.11).
- For a sum, both integrals must converge, so the ROC contains the overlap of the individual ROCs (usually it equals it; it can be larger when terms cancel) (generalising the linearity row of L9 p.10, which holds "wherever the transforms converge").

### When $X(s)$ gives the Fourier transform

On the imaginary axis, $s = j\omega$, the Laplace integral is the Fourier integral of [S5](s05-fourier-transform.md) (the signal is 0 for $t < 0$). So

$$
X(\omega) = X(s)\big|_{s = j\omega} \quad \text{when the imaginary axis lies inside the ROC} \quad \text{(L9 pp.9, 11)}.
$$

- $e^{-2t}u(t)$: ROC $\operatorname{Re}(s) > -2$ contains the axis, so $X(\omega) = 1/(2 + j\omega)$, as in S5.
- $e^{t}u(t)$: ROC $\operatorname{Re}(s) > 1$ misses the axis, so substituting $s = j\omega$ into $1/(s - 1)$ does **not** give a Fourier transform; there is none (L9 p.9).
- If a pole sits **on** the axis (as for $u(t)$, with a pole at 0), the axis is the ROC's boundary, not inside it, and the substitution again fails.

## Transform pairs and properties

Here $a$ is real, $\omega_0 > 0$ and $m$ is a positive integer (L9 p.10).

| Signal | Transform | ROC |
|---|---|---|
| $\delta(t)$ | $1$ | all $s$ |
| $u(t)$ | $\dfrac{1}{s}$ | $\operatorname{Re}(s) > 0$ |
| $e^{at}u(t)$ | $\dfrac{1}{s - a}$ | $\operatorname{Re}(s) > a$ |
| $\dfrac{t^{m-1}}{(m-1)!}e^{at}u(t)$ | $\dfrac{1}{(s - a)^m}$ | $\operatorname{Re}(s) > a$ |
| $\cos(\omega_0 t)u(t)$ | $\dfrac{s}{s^2 + \omega_0^2}$ | $\operatorname{Re}(s) > 0$ |
| $\sin(\omega_0 t)u(t)$ | $\dfrac{\omega_0}{s^2 + \omega_0^2}$ | $\operatorname{Re}(s) > 0$ |

With $x(t) \overset{\mathcal{L}}{\longleftrightarrow} X(s)$ (L9 p.10):

| Property | Signal | Transform |
|---|---|---|
| Linearity | $ax_1(t) + bx_2(t)$ | $aX_1(s) + bX_2(s)$ |
| Delay, $T \ge 0$ | $x(t - T)u(t - T)$ | $e^{-sT}X(s)$ |
| Exponential weighting | $e^{at}x(t)$ | $X(s - a)$ |
| Time scaling, $c > 0$ | $x(ct)$ | $\dfrac{1}{c}X\!\left(\dfrac{s}{c}\right)$ |
| Convolution | $\displaystyle\int_0^t x_1(\tau)x_2(t - \tau)\,d\tau$ | $X_1(s)X_2(s)$ |

- **Delay** needs the whole signal shifted, including its step: $x(t - T)u(t - T)$, not $x(t - T)u(t)$.
- **Exponential weighting** shifts the ROC too: $e^{at}x(t)$ converges where $s - a$ is in the old ROC, so the boundary moves right by $a$. Applied to the cosine and sine rows it gives the damped pairs $e^{-at}\cos(\omega_0 t)u(t) \leftrightarrow \dfrac{s + a}{(s + a)^2 + \omega_0^2}$ and $e^{-at}\sin(\omega_0 t)u(t) \leftrightarrow \dfrac{\omega_0}{(s + a)^2 + \omega_0^2}$, which partial fractions need.
- **Convolution** has limits 0 to $t$ because both signals are zero for negative time.

### Derivatives and initial conditions

$0^-$ is the instant just before $t = 0$: $y(0^-) = \lim_{t \uparrow 0}y(t)$. Integration by parts gives (L9 p.10)

$$
\mathcal{L}\{\dot y\} = sY(s) - y(0^-), \qquad \mathcal{L}\{\ddot y\} = s^2Y(s) - s\,y(0^-) - \dot y(0^-) .
$$

The same rules apply to derivatives of the input. The initial conditions enter the algebra directly; this is what makes the method useful. For example, $\ddot y + y = f(t)$ with $y(0^-) = c$, $\dot y(0^-) = v$ becomes $(s^2 + 1)Y(s) = F(s) + sc + v$ (L9 p.10).

**Example 1.** Use the table and properties, with no new integrals.

(a) $x_1(t) = 3e^{-2t}u(t) - 2u(t)$: find $X_1(s)$ as one fraction, and its ROC.

(b) $x_2(t) = t\,e^{-3t}u(t)$: find $X_2(s)$ and its ROC.

(c) $x_3(t) = e^{-t}\cos(2t)\,u(t)$: find $X_3(s)$ and its ROC.

(d) $x_4(t) = e^{-(t - 1)}u(t - 1)$: find $X_4(s)$ and its ROC.

(e) $x_5(t) = x_3(2t)$: find $X_5(s)$ from $X_3$, then check it against the table.

(f) Which of $x_1, \dots, x_5$ have a Fourier transform equal to $X(s)$ at $s = j\omega$? Give $X_2(\omega)$.

??? success "Solution"
    (a) Linearity with the $e^{at}u(t)$ row ($a = -2$) and the $u(t)$ row:

    $$
    X_1(s) = \frac{3}{s + 2} - \frac{2}{s} = \frac{3s - 2(s + 2)}{s(s + 2)} = \frac{s - 4}{s(s + 2)} .
    $$

    ROC: the overlap of $\operatorname{Re}(s) > -2$ and $\operatorname{Re}(s) > 0$, so $\operatorname{Re}(s) > 0$. The rightmost pole is at 0. ✓

    (b) The $t^{m-1}e^{at}u(t)/(m-1)!$ row with $m = 2$, $a = -3$ (and $1! = 1$): $X_2(s) = \dfrac{1}{(s + 3)^2}$, ROC $\operatorname{Re}(s) > -3$.

    (c) Exponential weighting with $a = -1$ applied to $\cos(2t)u(t) \leftrightarrow s/(s^2 + 4)$: replace $s$ by $s + 1$.

    $$
    X_3(s) = \frac{s + 1}{(s + 1)^2 + 4} = \frac{s + 1}{s^2 + 2s + 5}, \qquad \operatorname{Re}(s) > -1 .
    $$

    The poles are $-1 \pm 2j$, real part $-1$. ✓

    (d) This is $x(t - 1)u(t - 1)$ with $x(t) = e^{-t}u(t)$, so the delay property gives $X_4(s) = \dfrac{e^{-s}}{s + 1}$, ROC $\operatorname{Re}(s) > -1$.

    (e) Time scaling with $c = 2$:

    $$
    X_5(s) = \frac12 X_3\!\left(\frac{s}{2}\right) = \frac12\cdot\frac{s/2 + 1}{(s/2 + 1)^2 + 4} = \frac{s + 2}{(s + 2)^2 + 16} .
    $$

    Directly, $x_5 = e^{-2t}\cos(4t)u(t)$, and the damped-cosine pair with $a = 2$, $\omega_0 = 4$ gives the same. ✓ ROC $\operatorname{Re}(s) > -2$.

    (f) The imaginary axis must lie inside the ROC: true for $x_2$, $x_3$, $x_4$ and $x_5$, false for $x_1$ (its ROC $\operatorname{Re}(s) > 0$ stops at the axis; the $-2u(t)$ term has no ordinary Fourier transform). For $x_2$:

    $$
    X_2(\omega) = \frac{1}{(3 + j\omega)^2} .
    $$

    Check by numerical integration of $\int_0^\infty x(t)e^{-st}\,dt$ at real $s$ inside each ROC: $X_1(1) = -1$, $X_2(0) = 1/9$, $X_3(0) = 0.2$, $X_4(0) = 1$, $X_5(0) = 0.1$, all matched. At $s = 0$ the integral is the signal's area: for instance $\int_0^\infty e^{-t}\cos 2t\,dt = 1/5$.

## Transfer functions, poles and stability

The **transfer function** is $H(s) = \mathcal{L}\{h(t)\}$. With zero initial state, $y = x * h$ becomes (L9 p.11)

$$
Y(s) = X(s)H(s), \qquad H(s) = \frac{Y(s)}{X(s)} .
$$

**From a differential equation.** Transform both sides with **all initial conditions zero**, then divide. For the spring, $m\ddot y + ky = f$ gives $(ms^2 + k)Y = F$, so $H(s) = \dfrac{1}{ms^2 + k}$ (L9 p.11). In general, for

$$
a_2\ddot y + a_1\dot y + a_0y = b_1\dot x + b_0x \quad \Longrightarrow \quad H(s) = \frac{b_1s + b_0}{a_2s^2 + a_1s + a_0} ,
$$

the coefficients on the left form the denominator and those on the right the numerator (generalising L9 p.11). $H(s)$ never depends on the initial conditions; they only add a zero-input term (see [below](#solving-a-differential-equation)).

**Poles and zeros** (L9 p.11). Write $H(s) = N(s)/D(s)$ and **cancel common factors first**. Then

- **zeros** are the roots of $N$, marked ○ on the $s$-plane;
- **poles** are the roots of $D$, marked ×;
- the ROC is $\operatorname{Re}(s) > \max_p \operatorname{Re}(p)$;
- when the imaginary axis is in the ROC, $H(\omega) = H(s)|_{s = j\omega}$ is the frequency response of [S8](s08-systems.md#lti-systems-impulse-response-and-frequency-response).

**BIBO stability from the poles.** For a proper rational $H(s)$ ($\deg N \le \deg D$) (L9 p.11):

$$
\text{BIBO stable} \iff \operatorname{Re}(p) < 0 \text{ for every pole } p .
$$

All poles in the open left half-plane is the same as "the ROC contains the imaginary axis". It matches the impulse-response test of [S8](s08-systems.md#properties-from-the-impulse-response): a pole at $p$ contributes $e^{pt}$ to $h(t)$, which is absolutely integrable only if $\operatorname{Re}(p) < 0$.

| $H(s)$ | Zeros | Poles | ROC | $h(t)$ | BIBO stable? |
|---|---|---|---|---|---|
| $\dfrac{s + 3}{(s + 1)(s + 2)}$ | $-3$ | $-1, -2$ | $\operatorname{Re}(s) > -1$ | $(2e^{-t} - e^{-2t})u(t)$ | yes |
| $\dfrac{1}{s^2 + 1}$ | none | $\pm j$ | $\operatorname{Re}(s) > 0$ | $\sin(t)\,u(t)$ | no |
| $\dfrac{1}{s - 1}$ | none | $1$ | $\operatorname{Re}(s) > 1$ | $e^{t}u(t)$ | no |

(From L9 p.11.) Poles **on** the axis, like $\pm j$, are not stable: $\int_0^\infty\lvert\sin t \rvert\,dt = \infty$, and the bounded input $\sin(t)u(t)$ produces a response that grows like $t$ (derived), the same mechanism as [S8 Example 4(c)](s08-systems.md#properties-from-the-impulse-response).

**Example 2.** An LTI system at rest obeys $\ddot y + 2\dot y + 10y = \dot x + 3x$.

(a) Find $H(s)$.

(b) Find its zeros, poles and ROC, and sketch them on the $s$-plane.

(c) Is the system BIBO stable?

(d) Find $h(t)$.

(e) Find the frequency response $H(\omega)$ and evaluate $H(0)$ and $\lvert H(3) \rvert$, with $\omega$ in rad/s.

??? success "Solution"
    (a) Zero initial conditions: $(s^2 + 2s + 10)Y = (s + 3)X$, so

    $$
    H(s) = \frac{s + 3}{s^2 + 2s + 10} .
    $$

    (b) Zero: $s = -3$. Poles: $s = \dfrac{-2 \pm \sqrt{4 - 40}}{2} = -1 \pm 3j$. No common factor cancels. ROC: $\operatorname{Re}(s) > -1$.

    (c) Both poles have real part $-1 < 0$, and $H$ is proper: **BIBO stable**. Equivalently, the ROC contains the imaginary axis.

    (d) Complete the square, $s^2 + 2s + 10 = (s + 1)^2 + 9$, so $a = 1$, $\omega_0 = 3$. Split the numerator as $(s + 1) + 2$:

    $$
    H(s) = \frac{s + 1}{(s + 1)^2 + 9} + \frac{2}{3}\cdot\frac{3}{(s + 1)^2 + 9}
    \quad\Longrightarrow\quad
    h(t) = e^{-t}\left[\cos 3t + \frac23\sin 3t\right]u(t) .
    $$

    (e) The axis is in the ROC, so substitute $s = j\omega$:

    $$
    H(\omega) = \frac{3 + j\omega}{10 - \omega^2 + 2j\omega} .
    $$

    $H(0) = 3/10 = 0.3$. At $\omega = 3$: $H = \dfrac{3 + 3j}{1 + 6j}$, so $\lvert H(3) \rvert = \sqrt{18}/\sqrt{37} \approx 0.697$.

    Checks: $H(0) = \int_0^\infty h\,dt$, and numerical integration of $h$ gives 0.3. ✓ Numerical Laplace integrals of $h$ at $s = 1$ and $s = 2.5$ match $H(s)$ (0.3077 and 0.2588). ✓ Finite differences confirm $\ddot h + 2\dot h + 10h = 0$ for $t > 0$. ✓

![s-plane from -4 to 2.5 on the real axis and -4 to 4 on the imaginary axis. A circle marks the zero at -3 on the real axis. Two crosses mark the poles at -1 plus 3j and -1 minus 3j. A dashed vertical line at real part -1 bounds the shaded ROC to its right, which contains the imaginary axis](img/s09-pole-zero.svg)
*Example 2. The ROC lies to the right of the rightmost poles and contains the imaginary axis, so the system is stable and $H(\omega) = H(s)\big|_{s=j\omega}$.*

### Feedback and a stable gain range

The feedback formula of [S8](s08-systems.md#interconnection) holds with $s$ in place of $\omega$, since the block algebra is the same (generalising L9 p.7):

$$
H(s) = \frac{G(s)}{1 + G(s)B(s)} .
$$

Feedback moves the poles. With an adjustable gain, find the closed-loop pole(s) as a function of the gain, then impose $\operatorname{Re}(p) < 0$.

**Example 3.** An unstable plant obeys $\dot y - 2y = 3e(t)$, starting from rest. A controller feeds back the output: $e(t) = x(t) - b\,y(t)$ with a real constant $b$.

(a) Eliminate $e$ and find $H(s) = Y(s)/X(s)$. Confirm it with the feedback formula.

(b) For which $b$ is the closed loop BIBO stable? List the pole for $b = 0, 0.5, 2/3, 1, 2$.

(c) At the boundary value of $b$, find the response to $x(t) = u(t)$.

(d) With $b = 1$ and $x(t) = u(t)$, find $y(t)$ by partial fractions and check it.

??? success "Solution"
    (a) Substitute $e$: $\dot y - 2y = 3x - 3by$, so $\dot y + (3b - 2)y = 3x$. With zero initial state,

    $$
    H(s) = \frac{3}{s + 3b - 2} .
    $$

    Feedback formula: the plant alone is $G(s) = 3/(s - 2)$ and $B(s) = b$, so $\dfrac{G}{1 + Gb} = \dfrac{3}{s - 2 + 3b}$. ✓

    (b) One pole, $p = 2 - 3b$. Stable iff $2 - 3b < 0$:

    $$
    b > \frac23 .
    $$

    | $b$ | 0 | 0.5 | 2/3 | 1 | 2 |
    |---|---|---|---|---|---|
    | pole $2 - 3b$ | 2 | 0.5 | 0 | $-1$ | $-4$ |
    | stable? | no | no | no | yes | yes |

    With $b = 0$ (no feedback) the plant's own pole at 2 remains: $h = 3e^{2t}u(t)$.

    (c) $b = 2/3$: $H = 3/s$, $Y = 3/s^2$, so $y(t) = 3t\,u(t)$, a ramp. A bounded input gives an unbounded output, so the boundary itself is unstable and the inequality is strict.

    (d) $b = 1$: $Y(s) = \dfrac{3}{s(s + 1)} = \dfrac{A}{s} + \dfrac{B}{s + 1}$ with $A = \dfrac{3}{s + 1}\Big|_{s=0} = 3$ and $B = \dfrac{3}{s}\Big|_{s=-1} = -3$:

    $$
    y(t) = 3\left(1 - e^{-t}\right)u(t) .
    $$

    Checks: $y(0^+) = 0$, as the system starts at rest. In $\dot y + y = 3$: $3e^{-t} + 3 - 3e^{-t} = 3$. ✓ Final value $3 = H(0)$. ✓

!!! tip "Practice"
    L9 p.11 practice asks for the pole-zero plot, ROC and stability of a transfer function whose numerator cancels one denominator factor; cancel first. L9 p.14 practice 3 is a first-order feedback loop with a gain $b$: find the stable range of $b$, then a step response.

## Partial fractions

To invert a rational $X(s)$, write it as a sum of table entries (L9 p.12).

1. **Cancel** common factors of numerator and denominator.
2. **Improper** ($\deg N \ge \deg D$)? Divide first: polynomial + strictly proper fraction. A constant term gives an impulse (higher powers of $s$ give derivatives of impulses).
3. **Expand** the proper part by the type of each denominator factor:

| Denominator factor | Terms | Coefficients | Inverse |
|---|---|---|---|
| distinct real pole $(s - p_i)$ | $\dfrac{A_i}{s - p_i}$ | $A_i = (s - p_i)X(s)\big\rvert_{s = p_i}$ | $A_ie^{p_it}u(t)$ |
| repeated pole $(s - p)^m$ | $\dfrac{A_1}{s - p} + \dots + \dfrac{A_m}{(s - p)^m}$ | multiply out and match powers of $s$ | $\dfrac{A_k}{(k - 1)!}t^{k-1}e^{pt}u(t)$ |
| irreducible quadratic $(s + a)^2 + \omega_0^2$ | $\dfrac{Bs + C}{(s + a)^2 + \omega_0^2}$ | multiply out and match powers of $s$ | $e^{-at}\left[B\cos\omega_0t + \dfrac{C - aB}{\omega_0}\sin\omega_0t\right]u(t)$ |

The quadratic row comes from rewriting the numerator to match the damped pairs (L9 p.12):

$$
\frac{Bs + C}{(s + a)^2 + \omega_0^2} = B\,\frac{s + a}{(s + a)^2 + \omega_0^2} + \frac{C - aB}{\omega_0}\cdot\frac{\omega_0}{(s + a)^2 + \omega_0^2} .
$$

A repeated quadratic needs a linear numerator over each power. The lecture's repeated-pole example: $\dfrac{1}{s(s + 1)^2} = \dfrac1s - \dfrac{1}{s + 1} - \dfrac{1}{(s + 1)^2}$, so the inverse is $\left[1 - e^{-t} - te^{-t}\right]u(t)$ (L9 p.12).

**Shortcuts.** For a repeated pole, the top coefficient $A_m$ comes from the cover-up rule, $A_m = (s - p)^mX(s)|_{s = p}$ (as in the lecture example, where setting $s = -1$ gives it). Matching the highest power of $s$ then usually gives the rest. **Check** every expansion by recombining at one test value of $s$.

**Example 4.** Find $x(t)$ for each transform (all ROCs to the right of the poles).

(a) $X(s) = \dfrac{s^2 + 2s + 6}{s(s + 1)(s + 3)}$.

(b) $X(s) = \dfrac{2s + 3}{(s + 1)^2(s + 3)}$.

(c) $X(s) = \dfrac{2s + 10}{s(s^2 + 4s + 8)}$.

(d) $X(s) = \dfrac{s^2 + 5s + 5}{s^2 + 3s + 2}$.

??? success "Solution"
    (a) Three distinct poles. Cover-up:

    $$
    A_1 = \frac{6}{(1)(3)} = 2, \quad A_2 = \frac{1 - 2 + 6}{(-1)(2)} = -\frac52, \quad A_3 = \frac{9 - 6 + 6}{(-3)(-2)} = \frac32 .
    $$

    $$
    x(t) = \left[2 - \frac52e^{-t} + \frac32e^{-3t}\right]u(t) .
    $$

    Check at $s = 1$: $X(1) = 9/8 = 1.125$ and $2 - 1.25 + 0.375 = 1.125$. ✓

    (b) Write $\dfrac{A}{s + 1} + \dfrac{B}{(s + 1)^2} + \dfrac{C}{s + 3}$, so $2s + 3 = A(s + 1)(s + 3) + B(s + 3) + C(s + 1)^2$.

    - $s = -1$: $1 = 2B$, so $B = \tfrac12$.
    - $s = -3$: $-3 = 4C$, so $C = -\tfrac34$.
    - Coefficient of $s^2$: $0 = A + C$, so $A = \tfrac34$.

    $$
    x(t) = \left[\frac34e^{-t} + \frac12te^{-t} - \frac34e^{-3t}\right]u(t) .
    $$

    Check at $s = 0$: $X(0) = 3/3 = 1$ and $\tfrac34 + \tfrac12 - \tfrac14 = 1$. ✓

    (c) $s^2 + 4s + 8 = (s + 2)^2 + 4$ has complex roots: $a = 2$, $\omega_0 = 2$. Write $\dfrac{A}{s} + \dfrac{Bs + C}{s^2 + 4s + 8}$, so $2s + 10 = A(s^2 + 4s + 8) + (Bs + C)s$.

    - $s = 0$: $10 = 8A$, so $A = \tfrac54$.
    - $s^2$: $0 = A + B$, so $B = -\tfrac54$.
    - $s^1$: $2 = 4A + C$, so $C = -3$.

    Then $\dfrac{C - aB}{\omega_0} = \dfrac{-3 + \tfrac52}{2} = -\dfrac14$, and

    $$
    x(t) = \left[\frac54 - e^{-2t}\left(\frac54\cos 2t + \frac14\sin 2t\right)\right]u(t) .
    $$

    Check: $x(0) = \tfrac54 - \tfrac54 = 0$ ✓, and $X(1) = 12/13 \approx 0.923 = \tfrac54 + (-\tfrac54 - 3)/13$. ✓

    (d) Equal degrees: divide. $s^2 + 5s + 5 = (s^2 + 3s + 2) + (2s + 3)$, so

    $$
    X(s) = 1 + \frac{2s + 3}{(s + 1)(s + 2)} = 1 + \frac{1}{s + 1} + \frac{1}{s + 2} ,
    $$

    with cover-up values $\tfrac{1}{1} = 1$ at $s = -1$ and $\tfrac{-1}{-1} = 1$ at $s = -2$. Hence

    $$
    x(t) = \delta(t) + \left(e^{-t} + e^{-2t}\right)u(t) .
    $$

    Check at $s = 0$: $5/2 = 1 + 1 + \tfrac12$. ✓

    All four expansions also agree with the original fractions at $s = 0.7, 1.9, 3.3$, and numerical Laplace integrals of (a)–(c) match $X(s)$ at two real $s$ each.

## Solving a differential equation

The recipe (L9 p.13):

1. Transform both sides, **including every initial-condition term**.
2. Collect the $Y(s)$ terms and solve for $Y(s)$.
3. Split into partial fractions and read $y(t)$, $t \ge 0$, off the table.
4. Check the initial values, and substitute back into the equation.

After step 2, $Y(s)$ separates on its own into two parts:

$$
Y(s) = \underbrace{\frac{\text{initial-condition terms}}{D(s)}}_{Y_{zi}(s)} + \underbrace{H(s)X(s)}_{Y_{zs}(s)} ,
$$

the **zero-input** and **zero-state** responses of [S8](s08-systems.md#zero-input-and-zero-state-response). The lecture's spring with $m = k = 1$, a unit-step force and $y(0^-) = c$, $\dot y(0^-) = v$ gives $Y = \dfrac{sc + v}{s^2 + 1} + \dfrac{1}{s(s^2 + 1)}$, hence $y = \underbrace{c\cos t + v\sin t}_{y_{zi}} + \underbrace{1 - \cos t}_{y_{zs}}$ for $t \ge 0$ (L9 p.13).

A step input causes no jump in $y$ or $\dot y$ for a second-order equation like this one, so $y(0^+) = y(0^-)$ and $\dot y(0^+) = \dot y(0^-)$ (L9 p.13): check the answer against them.

**Example 5.** Solve $\ddot y + 5\dot y + 4y = 8u(t)$ with $y(0^-) = 1$ and $\dot y(0^-) = -2$.

(a) Transform the equation and solve for $Y(s)$, separating $Y_{zi}$ and $Y_{zs}$.

(b) Find $y_{zi}(t)$ and $y_{zs}(t)$ and add them.

(c) Check the initial conditions of each part, the equation, and the final value.

??? success "Solution"
    (a) With the derivative rules:

    $$
    \left[s^2Y - s(1) - (-2)\right] + 5\left[sY - 1\right] + 4Y = \frac{8}{s} \quad\Longrightarrow\quad (s^2 + 5s + 4)Y = (s + 3) + \frac{8}{s} .
    $$

    Since $s^2 + 5s + 4 = (s + 1)(s + 4)$,

    $$
    Y(s) = \underbrace{\frac{s + 3}{(s + 1)(s + 4)}}_{Y_{zi}} + \underbrace{\frac{8}{s(s + 1)(s + 4)}}_{Y_{zs}} .
    $$

    (b) Cover-up on each:

    $$
    Y_{zi} = \frac{2/3}{s + 1} + \frac{1/3}{s + 4}, \qquad Y_{zs} = \frac{2}{s} - \frac{8/3}{s + 1} + \frac{2/3}{s + 4} .
    $$

    $$
    y_{zi}(t) = \frac23e^{-t} + \frac13e^{-4t}, \qquad y_{zs}(t) = 2 - \frac83e^{-t} + \frac23e^{-4t}, \qquad t \ge 0,
    $$

    $$
    y(t) = 2 - 2e^{-t} + e^{-4t}, \qquad t \ge 0 .
    $$

    (c) $y_{zi}(0) = 1$ and $\dot y_{zi}(0) = -\tfrac23 - \tfrac43 = -2$: it carries the initial state. ✓ $y_{zs}(0) = 2 - \tfrac83 + \tfrac23 = 0$ and $\dot y_{zs}(0) = \tfrac83 - \tfrac83 = 0$: it starts at rest. ✓ So $y(0) = 1$ and $\dot y(0) = -2$. ✓

    In the equation, $\ddot y + 5\dot y + 4y = (-2e^{-t} + 16e^{-4t}) + 5(2e^{-t} - 4e^{-4t}) + 4(2 - 2e^{-t} + e^{-4t}) = 8$. ✓ Final value: $y \to 2 = 8/4$, the constant balance $4y = 8$. ✓ Finite-difference residuals of all three functions are below $10^{-6}$.

    The output first falls, because it starts moving down at $-2$, reaches a minimum of $\approx 0.809$ at $t = \tfrac13\ln 2 \approx 0.231$ s, then rises to 2.

![Three curves for t from 0 to 5 seconds: the zero-input response, grey dashed, decays from 1 to 0; the zero-state response, orange dotted, rises from 0 to 2; their sum, blue, starts at 1, dips to about 0.81 near t = 0.23 and then rises to 2](img/s09-ode-response.svg)
*Example 5. The zero-input part fades with the initial state; the zero-state part carries the step to its final value 2.*

### A buffer with initial work

Rate-balance problems are first-order equations: **rate of change = rate in − rate out**.

**Example 6.** A buffer holds $q(t)$ units of work. Work arrives at $r(t) = 6e^{-t}u(t)$ units/s and is served at $3q(t)$ units/s, with $t$ in seconds. Just before $t = 0$ the buffer holds 1 unit.

(a) Write the rate balance and the initial condition.

(b) Use the unilateral Laplace transform to find $q_{zi}$, $q_{zs}$ and $q(t)$ for $t \ge 0$.

(c) Find $q(0^+)$. Is the buffer filling or draining just after $t = 0$? Find its largest content.

??? success "Solution"
    (a) $\dot q(t) = r(t) - 3q(t)$, so $\dot q + 3q = 6e^{-t}u(t)$, with $q(0^-) = 1$.

    (b) Transform: $sQ - 1 + 3Q = \dfrac{6}{s + 1}$, so

    $$
    Q(s) = \underbrace{\frac{1}{s + 3}}_{Q_{zi}} + \underbrace{\frac{6}{(s + 1)(s + 3)}}_{Q_{zs}}, \qquad \frac{6}{(s + 1)(s + 3)} = \frac{3}{s + 1} - \frac{3}{s + 3} .
    $$

    $$
    q_{zi} = e^{-3t}, \qquad q_{zs} = 3e^{-t} - 3e^{-3t}, \qquad q(t) = 3e^{-t} - 2e^{-3t} \text{ units}, \quad t \ge 0 .
    $$

    (c) $q(0^+) = 3 - 2 = 1$ unit: the arrivals contain no impulse, so the content cannot jump. ✓ From the rate balance, $\dot q(0^+) = r(0^+) - 3q(0^+) = 6 - 3 = 3$ units/s $> 0$: **filling**. It peaks where $\dot q = -3e^{-t} + 6e^{-3t} = 0$, that is $e^{2t} = 2$, $t = \tfrac12\ln 2 \approx 0.347$ s, with

    $$
    q_{\max} = \frac{3}{\sqrt2} - \frac{2}{2\sqrt2} = \sqrt2 \approx 1.414 \text{ units},
    $$

    and then drains to 0 as the arrivals die out. Check: $\dot q + 3q = (-3e^{-t} + 6e^{-3t}) + (9e^{-t} - 6e^{-3t}) = 6e^{-t}$. ✓ A grid search on $[0, 5]$ s finds the same peak.

!!! tip "Practice"
    L9 p.14 practice 4 is a buffer whose arrival rate decays at the same rate as the service term, so $Q(s)$ has a repeated pole; use the repeated-pole row. L9 p.13 also has a first-order practice with a step input.

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"Substituting \\(s = j\\omega\\) into \\(\\mathcal{L}\\{e^{3t}u(t)\\} = 1/(s - 3)\\) gives the Fourier transform of \\(e^{3t}u(t)\\). Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"The ROC is \\(\\mathrm{Re}(s) \\gt 3\\), which does not contain the imaginary axis; the Fourier integral of a growing exponential diverges, so there is no Fourier transform (L9 p.9)."},
  {"type":"tf","q":"For a linear constant-coefficient ODE, changing the initial conditions leaves the transfer function \\(H(s)\\) unchanged. Decide, and write a one-sentence justification or counterexample before checking.","answer":true,"why":"\\(H(s) = Y(s)/X(s)\\) is defined with zero initial state, so it depends only on the coefficients; initial conditions only add the zero-input term \\(Y_{zi}(s)\\) (L9 pp.11, 13)."},
  {"type":"num","q":"Evaluate the Laplace transform of \\(t\\,e^{-2t}u(t)\\) at \\(s = 0\\).","answer":0.25,"why":"\\(t\\,e^{-2t}u(t) \\leftrightarrow 1/(s + 2)^2\\) with ROC \\(\\mathrm{Re}(s) \\gt -2\\), which contains 0, so \\(X(0) = 1/4\\), the area of the signal (L9 p.10)."},
  {"type":"num","q":"The ROC of \\(X(s) = \\dfrac{s + 2}{(s + 1)(s - 4)}\\) is \\(\\mathrm{Re}(s) \\gt \\sigma_0\\). Find \\(\\sigma_0\\).","answer":4,"why":"The ROC lies to the right of the rightmost pole; the poles are \\(-1\\) and \\(4\\), so \\(\\sigma_0 = 4\\) (L9 p.11)."},
  {"type":"mcq","q":"Which transfer function is BIBO stable?","options":["\\(\\dfrac{1}{s^2 + 9}\\)","\\(\\dfrac{1}{s^2 - 2s + 5}\\)","\\(\\dfrac{s - 2}{(s + 1)(s + 3)}\\)","\\(\\dfrac{1}{s(s + 2)}\\)"],"answer":2,"why":"Stability depends on the poles only: \\(-1, -3\\) are in the left half-plane, and the zero at 2 does not matter. \\(\\pm 3j\\) and \\(0\\) lie on the axis, and \\(1 \\pm 2j\\) are in the right half-plane (L9 p.11)."},
  {"type":"num","q":"A plant \\(G(s) = 4/(s - 1)\\) is placed in negative feedback with a constant gain \\(b\\). The closed loop is BIBO stable exactly when \\(b \\gt b_0\\). Find \\(b_0\\).","answer":0.25,"why":"\\(H = G/(1 + Gb) = 4/(s - 1 + 4b)\\) has its pole at \\(1 - 4b\\), which is negative iff \\(b \\gt 1/4\\) (feedback formula L9 p.7; pole test L9 p.11)."},
  {"type":"num","q":"Write \\(\\dfrac{s + 5}{(s + 1)(s + 2)} = \\dfrac{A}{s + 1} + \\dfrac{B}{s + 2}\\). Find \\(A\\).","answer":4,"why":"Cover-up: \\(A = (s + 5)/(s + 2)\\) at \\(s = -1\\), which is \\(4/1 = 4\\); similarly \\(B = -3\\), so \\(x(t) = (4e^{-t} - 3e^{-2t})u(t)\\) (L9 p.12)."},
  {"type":"num","q":"Solve \\(\\dot y + 2y = 6u(t)\\) with \\(y(0^-) = 1\\), and evaluate \\(y(\\ln 2)\\) (t in seconds).","answer":2.5,"why":"\\((s + 2)Y = 1 + 6/s\\), so \\(Y = 1/(s + 2) + 3/s - 3/(s + 2)\\) and \\(y = 3 - 2e^{-2t}\\); at \\(t = \\ln 2\\), \\(y = 3 - 2/4 = 2.5\\) (L9 p.13)."},
  {"type":"open","q":"Explain when the Fourier transform of a causal signal can be read off its Laplace transform by setting \\(s = j\\omega\\), and give one signal for which it works and one for which it does not.","model":"The Laplace integral at \\(s = j\\omega\\) is the Fourier integral, so the substitution is valid exactly when the imaginary axis lies inside the ROC, i.e. every pole has negative real part. For \\(e^{-2t}u(t)\\) the ROC \\(\\mathrm{Re}(s) \\gt -2\\) contains the axis and \\(X(\\omega) = 1/(2 + j\\omega)\\); for \\(e^{t}u(t)\\) the ROC \\(\\mathrm{Re}(s) \\gt 1\\) misses the axis and the Fourier transform does not exist (L9 p.9)."},
  {"type":"open","q":"Describe how to solve a second-order linear ODE with nonzero initial conditions and a step input using the Laplace transform, and how to identify the zero-input and zero-state responses in the result.","model":"Transform both sides using \\(\\mathcal{L}\\{\\dot y\\} = sY - y(0^-)\\) and \\(\\mathcal{L}\\{\\ddot y\\} = s^2Y - sy(0^-) - \\dot y(0^-)\\), collect the \\(Y\\) terms and solve. The terms built from the initial conditions, divided by the characteristic polynomial, form \\(Y_{zi}\\); the input transform times \\(H(s)\\) forms \\(Y_{zs}\\). Invert each by partial fractions and the table, add them, and check \\(y(0^+)\\), \\(\\dot y(0^+)\\) and the equation (L9 p.13)."}
]
</script>
