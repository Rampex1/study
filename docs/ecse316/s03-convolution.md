# S3. Convolution

*Lecture 4, From impulses to convolution, pp. 1–9*

Convolution gives the output of a linear, time-invariant (LTI) system for any input, once you know its response to a single impulse. This page derives the convolution integral, works it graphically (flip, shift, multiply, integrate), and lists the properties that let you skip integrals. Midterm 1 spent a whole 12-mark question on it.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/s03-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s03-concepts.html" title="S3 concept map" loading="lazy"></iframe>

## From impulses to the convolution integral

**Any signal is a sum of impulses.** Sifting at an arbitrary time $t$, with $\tau$ as the integration variable, and using $\delta(\tau - t) = \delta(t - \tau)$ (L4 p.1):

$$
x(t) = \int_{-\infty}^{\infty} x(\tau)\,\delta(t - \tau)\,d\tau .
$$

Read it as a continuous sum of impulses: the one at time $\tau$ has weight $x(\tau)\,d\tau$.

**Impulse response.** The **impulse response** $h(t)$ is the output when the input is $\delta(t)$, with zero initial conditions. Two assumptions about the system do the rest:

- **Linearity:** scaling and adding inputs scales and adds the outputs.
- **Time invariance:** delaying the input by $T$ delays the output by $T$.

So for an LTI system, $\delta(t - \tau) \mapsto h(t - \tau)$, and $x(\tau)\delta(t - \tau) \mapsto x(\tau)h(t - \tau)$. A finite example (L4 p.2): the input $2\delta(t - 1) + 3\delta(t - 3)$ gives the output $2h(t - 1) + 3h(t - 3)$, one scaled and shifted copy of $h$ per impulse. Superposing over every $\tau$ gives the **convolution integral**:

$$
y(t) = (x * h)(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t - \tau)\,d\tau .
$$

The same integral defines $f * g$ for any two signals, with no system in sight.

**$t$ versus $\tau$** (L4 p.2):

- $t$ is the output time you want. It is held fixed while you integrate.
- $\tau$ is the integration variable. It disappears once the integral is done.

For example, $y(2) = \int x(\tau)h(2 - \tau)\,d\tau$ is one number; to get the whole output you repeat this for every $t$.

## Computing a convolution graphically

Hold $t$ fixed and follow five steps (L4 p.3):

1. **Rename the axis:** draw $x(\tau)$ and $h(\tau)$. They are the same shapes as $x(t)$ and $h(t)$.
2. **Reverse:** reflect $h(\tau)$ about $\tau = 0$ to get $h(-\tau)$.
3. **Shift:** move it by $t$ to get $h(t - \tau)$; right for $t > 0$, left for $t < 0$.
4. **Multiply:** form $x(\tau)h(t - \tau)$. It is zero wherever the two do not overlap.
5. **Integrate:** the signed area of the product is $y(t)$.

![Three stacked plots on a tau axis. Top: a pulse x of height 3 on 1 to 3 and a decaying exponential h starting at 0. Middle: h reversed, rising toward tau = 0 from the left. Bottom: the reversed exponential shifted so its edge sits at tau = 2, with the product over 1 to 2 shaded](img/s03-flip-shift.svg)
*Flip and shift for the pair in Example 2, at $t = 2$. The edge of $h(-\tau)$ at 0 moves to $\tau = t$, so the overlap is $1 \le \tau \le 2$.*

**Track edges, not shapes.** If $h$ is nonzero on $[a, b]$, then $h(-\tau)$ is nonzero on $[-b, -a]$ and $h(t - \tau)$ on $[t - b,\ t - a]$. Each case of the convolution is a range of $t$ in which the overlap of $[t - b, t - a]$ with the support of $x$ has the same form. The **breakpoints** are the values of $t$ where an edge of the moving pulse crosses an edge of $x$.

**Support rule.** If $x$ is nonzero only on $[a_1, b_1]$ and $h$ only on $[a_2, b_2]$, then $y$ is nonzero only on

$$
[a_1 + a_2,\ b_1 + b_2] .
$$

The overlap first appears when the right edge of $h(t - \tau)$, at $t - a_2$, reaches $a_1$, and last disappears when its left edge, at $t - b_2$, passes $b_1$. Durations add: the output lasts $(b_1 - a_1) + (b_2 - a_2)$. This works for one-sided signals too: a pulse on $[1, 3]$ convolved with something on $[0, \infty)$ lives on $[1, \infty)$.

### Two rectangular pulses

For two rectangles of heights $A_1, A_2$ and widths $W_1 \le W_2$, the product is the constant $A_1A_2$ on the overlap, so $y(t) = A_1A_2 \times$ (overlap length). The output is a **trapezoid** (L4 pp.3–5):

- it rises linearly for a time $W_1$ while the overlap grows;
- it stays at $A_1A_2W_1$ for a time $W_2 - W_1$ while the narrow pulse sits inside the wide one;
- it falls linearly for a time $W_1$.

Equal widths give a triangle. Endpoint values of a pulse do not change any of these integrals, so it does not matter whether a case uses $<$ or $\le$.

**Example 1.** Let $x(t) = 2[u(t + 1) - u(t - 2)]$ and $h(t) = 3[u(t - 1) - u(t - 3)]$, and $y = x * h$.

(a) From the supports alone, give the interval where $y$ can be nonzero.

(b) Find where $h(t - \tau)$ is nonzero, as an interval of $\tau$ in terms of $t$.

(c) Split $t$ into cases. For each one, state the overlap, write the integral with its limits, then evaluate it.

(d) Find $y(1)$, $y(2.5)$ and $y(4.5)$.

(e) Check that the cases join up at the breakpoints, and that the area of $y$ equals the product of the areas of $x$ and $h$.

??? success "Solution"
    (a) $x$ lives on $[-1, 2]$, $h$ on $[1, 3]$. Support of $y$: $[-1 + 1,\ 2 + 3] = [0, 5]$.

    (b) $h(t - \tau) \ne 0$ when $1 \le t - \tau \le 3$, that is $t - 3 \le \tau \le t - 1$. The reversed pulse has width 2, height 3, and its right edge at $\tau = t - 1$.

    (c) On the overlap the integrand is $2 \cdot 3 = 6$. The narrow pulse (width 2) is the moving one, and $x$ has width 3.

    - $t \le 0$: right edge $t - 1 \le -1$, no overlap. $y(t) = 0$.
    - $0 < t < 2$: the right edge is inside $x$, the left edge $t - 3 < -1$ is not. Overlap $[-1,\ t - 1]$:

        $$
        y(t) = \int_{-1}^{t - 1} 6\,d\tau = 6t .
        $$

    - $2 \le t \le 3$: both edges inside $[-1, 2]$ (need $t - 3 \ge -1$ and $t - 1 \le 2$). Overlap $[t - 3,\ t - 1]$:

        $$
        y(t) = \int_{t - 3}^{t - 1} 6\,d\tau = 12 .
        $$

    - $3 < t < 5$: the left edge is inside, the right edge is past 2. Overlap $[t - 3,\ 2]$:

        $$
        y(t) = \int_{t - 3}^{2} 6\,d\tau = 6(5 - t) .
        $$

    - $t \ge 5$: left edge $t - 3 \ge 2$, no overlap. $y(t) = 0$.

    $$
    y(t) = \begin{cases} 0, & t \le 0, \\ 6t, & 0 < t < 2, \\ 12, & 2 \le t \le 3, \\ 6(5 - t), & 3 < t < 5, \\ 0, & t \ge 5. \end{cases}
    $$

    (d) $y(1) = 6$ (overlap $[-1, 0]$, length 1). $y(2.5) = 12$. $y(4.5) = 6(0.5) = 3$ (overlap $[1.5, 2]$, length 0.5).

    (e) Breakpoints: $6(0) = 0$; $6(2) = 12$; $6(5 - 3) = 12$; $6(5 - 5) = 0$. ✓ The rise and fall each last 2 (the narrow width) and the plateau lasts $3 - 2 = 1$, as the trapezoid rule predicts. Area of $y$: $\tfrac12(5 + 1)(12) = 36$. Area of $x$ times area of $h$: $(2 \cdot 3)(3 \cdot 2) = 36$. ✓

    ![Five panels on a tau axis showing the fixed pulse of height 2 on -1 to 2 and the moving dashed pulse of height 3 at t = -0.5, 1, 2.5, 4 and 5.5, with the overlap shaded; a sixth panel shows the output trapezoid rising from 0 at t = 0 to 12 at t = 2, flat to t = 3, and back to 0 at t = 5](img/s03-rect-cases.svg)
    *Solid: $x(\tau)$. Dashed: $h(t - \tau)$ at one representative $t$ per case. The output is 6 times the shaded overlap length.*

## Piecewise convolution with integration limits

When one signal is not a rectangle, the graphical method still finds the cases; you then integrate the actual product on each overlap. Two habits earn the marks:

- **Limits before evaluating.** For each case, write the overlap as $\tau$ from (larger left edge) to (smaller right edge), and put those limits on the integral before you integrate.
- **Factor out what does not depend on $\tau$.** In $e^{-2(t - \tau)} = e^{-2t}e^{2\tau}$, the factor $e^{-2t}$ is a constant for the integral.

A standard pair, generalising L4 p.8 (which works $a = 1$, $b = 2$), for $a \ne b$, with overlap $0 \le \tau \le t$ when $t \ge 0$:

$$
e^{-at}u(t) * e^{-bt}u(t) = \int_0^t e^{-a\tau}e^{-b(t - \tau)}\,d\tau \; u(t) = \frac{e^{-at} - e^{-bt}}{b - a}\,u(t) .
$$

With $a = 1$, $b = 2$ this is $(e^{-t} - e^{-2t})u(t)$, which peaks at $t = \ln 2$ with value $1/4$. When $a = b$ the integrand is the constant $e^{-at}$, and the result is $t e^{-at}u(t)$.

!!! exam "On the exam"
    Midterm 1's convolution question had three chained parts. First, give the support of the output from the supports of the inputs, with no integral, and say whether the output is zero or positive after the pulse ends. Second (7 marks), the full piecewise output for a rectangular pulse convolved with a decaying exponential, where each nonzero branch had to show its integral and limits before the evaluation. Third, the convolution of time-compressed copies of both signals, written in terms of the original output (Example 3 below works the same idea with a different factor).

**Example 2.** Let $x(t) = 3[u(t - 1) - u(t - 3)]$ and $h(t) = e^{-2t}u(t)$, with time in seconds, and $y = x * h$.

(a) Using only the supports of $x$ and $h$, say where $y$ can be nonzero. Then take any $t > 3$: for which $\tau$ is the integrand $x(\tau)h(t - \tau)$ positive, and what does that tell you about the sign of $y(t)$?

(b) Find $y(t)$ for every $t$. In each nonzero case, write the integral with its limits first.

(c) Evaluate $y(2)$, $y(3)$ and $y(4)$.

(d) Check continuity at the breakpoints and the area property.

??? success "Solution"
    (a) $x$ lives on $[1, 3]$ and $h$ on $[0, \infty)$, so $y$ lives on $[1 + 0,\ \infty) = [1, \infty)$. $h(t - \tau) > 0$ needs $\tau \le t$. For $t > 3$ that holds on all of $(1, 3)$, where $x = 3 > 0$, so the product is positive on $1 < \tau < 3$ and $y(t) > 0$. The output never returns to exactly zero; it decays.

    (b) $x(\tau) \ne 0$ needs $1 \le \tau \le 3$; $h(t - \tau) \ne 0$ needs $\tau \le t$. Breakpoints at $t = 1$ and $t = 3$.

    - $t < 1$: $\tau \le t < 1$ misses $[1, 3]$. $y(t) = 0$.
    - $1 \le t \le 3$: overlap $1 \le \tau \le t$.

        $$
        y(t) = \int_{1}^{t} 3e^{-2(t - \tau)}\,d\tau = 3e^{-2t}\left[\frac{e^{2\tau}}{2}\right]_1^t = \frac32\left(1 - e^{-2(t - 1)}\right) .
        $$

    - $t > 3$: overlap is all of $1 \le \tau \le 3$.

        $$
        y(t) = \int_{1}^{3} 3e^{-2(t - \tau)}\,d\tau = \frac32 e^{-2t}\left(e^{6} - e^{2}\right) = \frac32\left(e^{-2(t - 3)} - e^{-2(t - 1)}\right) .
        $$

    $$
    y(t) = \begin{cases} 0, & t < 1, \\ \tfrac32\left(1 - e^{-2(t - 1)}\right), & 1 \le t \le 3, \\ \tfrac32\left(e^{-2(t - 3)} - e^{-2(t - 1)}\right), & t > 3. \end{cases}
    $$

    (c)

    - $y(2) = \tfrac32(1 - e^{-2}) \approx 1.297$;
    - $y(3) = \tfrac32(1 - e^{-4}) \approx 1.473$, the peak: $y$ rises while the overlap grows and decays after the pulse ends;
    - $y(4) = \tfrac32(e^{-2} - e^{-6}) \approx 0.199$.

    (d) At $t = 1$: $\tfrac32(1 - e^{0}) = 0$, matching the zero branch. At $t = 3$: the middle branch gives $\tfrac32(1 - e^{-4})$, and the last gives $\tfrac32(e^{0} - e^{-4})$, the same. ✓ Area: $x$ has area $3 \times 2 = 6$ and $h$ has area $\int_0^\infty e^{-2t}\,dt = \tfrac12$, so $y$ should have area 3. Integrating the branches:

    $$
    \int_1^3 \tfrac32\left(1 - e^{-2(t-1)}\right)dt + \int_3^\infty \tfrac32\left(e^{-2(t-3)} - e^{-2(t-1)}\right)dt = \left[3 - \tfrac34(1 - e^{-4})\right] + \tfrac34(1 - e^{-4}) = 3 . \ ✓
    $$

    ![The output y(t): zero until t = 1, rising toward 1.5 until t = 3 where it reaches about 1.473, then decaying toward zero](img/s03-pulse-exp.svg)
    *The output of Example 2. It charges toward $3 \times \tfrac12 = 1.5$ while the pulse is on, then decays at the rate of $h$.*

## Properties of convolution

These hold whenever the integrals exist. The first four rows are on L4 p.6; the shift, support and area rows are derived below or above. Use them to avoid new integrals.

| Property | Statement | Use |
|---|---|---|
| Commutative | $x * h = h * x$ | flip whichever signal is simpler |
| Distributive | $x * (ah + bg) = a(x * h) + b(x * g)$ | split a signal into pieces |
| Associative | $(x * h) * g = x * (h * g)$ | regroup a chain of systems |
| Impulse | $x(t) * \delta(t) = x(t)$, $\ x(t) * \delta(t - a) = x(t - a)$ | an impulse at $a$ shifts by $a$ |
| Shifts | $x(t - t_1) * h(t - t_2) = y(t - t_1 - t_2)$ | shifts add (derived below) |
| Support | $[a_1, b_1]$ and $[a_2, b_2]$ give $[a_1 + a_2,\ b_1 + b_2]$ | answer "where is $y$ nonzero" (derived above) |
| Area | $\int y\,dt = \left(\int x\,dt\right)\left(\int h\,dt\right)$ | check any answer (derived below) |
| Step | $(x * u)(t) = \int_{-\infty}^{t} x(\tau)\,d\tau$ | running integral (L4 p.9) |

**Why they hold.**

- **Commutative:** substitute $v = t - \tau$ in the integral (L4 p.6).
- **Impulse:** write $x * \delta(t - a) = \int \delta(\tau - a)\,x(t - \tau)\,d\tau$ and sift at $\tau = a$.
- **Shifts:** $x(t - t_1) = x * \delta(t - t_1)$; regroup with the first three rules.
- **Area:** integrate $y(t)$ over $t$ and swap the order, the same swap as in the associativity proof:

$$
\int_{-\infty}^{\infty} y(t)\,dt = \int_{-\infty}^{\infty} x(\tau)\left[\int_{-\infty}^{\infty} h(t - \tau)\,dt\right]d\tau = \left(\int x\right)\left(\int h\right) .
$$

The area check is fast and catches most algebra slips: Examples 1 and 2 both used it.

!!! offslides "Not on the slides"
    Lecture 4 does not state what time scaling does to a convolution; Midterm 1 question 4(c) asked for it. It follows from the definition with a change of variable, the same move as the commutativity proof (L4 p.6).

**Time scaling.** If $y = x * h$ and $a > 0$, set $g(t) = x(at) * h(at)$. Substituting $s = a\tau$, $d\tau = ds/a$:

$$
g(t) = \int_{-\infty}^{\infty} x(a\tau)\,h(at - a\tau)\,d\tau = \frac1a \int_{-\infty}^{\infty} x(s)\,h(at - s)\,ds = \frac1a\,y(at) .
$$

For $a < 0$ the limits swap, and the factor is $1/|a|$. The $1/a$ is not optional: for $a > 1$, compressing both signals shrinks each overlap by a factor $a$, so the integral shrinks too; for $a < 1$, stretching enlarges it.

**Example 3.** Continue Example 2, with $y = x * h$ found there. Let $x_c(t) = x(3t)$ and $h_c(t) = h(3t)$, both compressed by 3, and $g = x_c * h_c$.

(a) Substitute $s = 3\tau$ in the integral for $g$ and show that $g$ is a scaled, time-scaled copy of $y$; give both factors.

(b) State the support of $g$ and its peak time and value.

(c) Check $g$ at its peak by convolving $x_c$ and $h_c$ directly.

(d) Check the area of $g$ two ways.

??? success "Solution"
    (a) This is time scaling with $a = 3$. Substitute $s = 3\tau$, $d\tau = ds/3$:

    $$
    g(t) = \int_{-\infty}^{\infty} x(3\tau)\,h(3t - 3\tau)\,d\tau = \frac13\int_{-\infty}^{\infty} x(s)\,h(3t - s)\,ds = \frac13\,y(3t) .
    $$

    So $g$ is $y$ scaled in amplitude by $\tfrac13$ and compressed in time by 3.

    (b) $y$ lives on $[1, \infty)$, so $g$ lives where $3t \ge 1$: $[\tfrac13, \infty)$. The peak of $y$ at 3 moves to $t = 1$, with value $g(1) = \tfrac13 y(3) = \tfrac12(1 - e^{-4}) \approx 0.491$.

    (c) $x_c(t) = 3$ on $[\tfrac13, 1]$, and $h_c(t) = e^{-6t}u(t)$. At $t = 1$ the overlap is $\tfrac13 \le \tau \le 1$:

    $$
    g(1) = \int_{1/3}^{1} 3e^{-6(1 - \tau)}\,d\tau = \frac36\left(1 - e^{-4}\right) \approx 0.491 . \ ✓
    $$

    (d) Area of $x_c$ is $3 \times \tfrac23 = 2$ and area of $h_c$ is $\int_0^\infty e^{-6t}\,dt = \tfrac16$, so $g$ has area $\tfrac13$. From (a), with $s = 3t$: $\int \tfrac13 y(3t)\,dt = \tfrac13 \times \tfrac13\int y(s)\,ds = \tfrac19 \times 3 = \tfrac13$. ✓

## Convolution with a step

With $h = u$, the factor $u(t - \tau)$ is 1 for $\tau \le t$ and 0 after, so it just sets the upper limit (L4 p.9):

$$
(x * u)(t) = \int_{-\infty}^{\infty} x(\tau)\,u(t - \tau)\,d\tau = \int_{-\infty}^{t} x(\tau)\,d\tau .
$$

Convolving with a step is a **running integral**: the output at $t$ is the area of $x$ up to time $t$, and it settles at the total area of $x$ when that area is finite. For example, with $a > 0$, $e^{-at}u(t) * u(t) = \frac{1 - e^{-at}}{a}u(t)$, which rises from 0 to $1/a$. A shifted, scaled step $Ku(t - c)$ gives $K\int_{-\infty}^{t - c} x(\tau)\,d\tau$.

**Anticausal inputs.** A signal like $e^{bt}u(-t)$ ($b > 0$) lives on $(-\infty, 0]$. The overlap with a step then has no left edge, the integral starts at $-\infty$, and the output is usually nonzero for every finite $t$. The method is unchanged: find each factor's support in $\tau$, find the breakpoint, integrate per case.

!!! tip "Practice"
    The lecture ends with a step convolution of an input that lives at negative times as a practice problem (L4 p.9). Example 4 uses the same method with new numbers.

**Example 4.** Let $x(t) = 4e^{3t}u(-t)$ and $h(t) = 2u(t - 1)$, and $y = x * h$.

(a) Show that $y(t) = 2\int_{-\infty}^{t - 1} x(\tau)\,d\tau$.

(b) Describe where $x(\tau)$ and $h(t - \tau)$ are nonzero, and find the breakpoint.

(c) Find $y(t)$ in each range of $t$, limits first. Is $y$ zero for any finite $t$?

(d) Check continuity at the breakpoint, find $y(0)$, and check the value of $y$ as $t \to \infty$ against the area of $x$.

??? success "Solution"
    (a) $u(t - \tau - 1) = 1$ exactly when $\tau \le t - 1$, so $y(t) = \int_{-\infty}^{\infty} x(\tau)\,2u(t - 1 - \tau)\,d\tau = 2\int_{-\infty}^{t - 1} x(\tau)\,d\tau$.

    (b) $x(\tau) \ne 0$ on $\tau \le 0$. $h(t - \tau) \ne 0$ on $\tau \le t - 1$: a reversed step whose edge sits at $\tau = t - 1$. Both extend to $-\infty$, so the overlap is $(-\infty,\ \min(0, t - 1)]$. The breakpoint is where the edges meet, $t - 1 = 0$, so $t = 1$.

    (c)

    - $t \le 1$: overlap $\tau \le t - 1$.

        $$
        y(t) = \int_{-\infty}^{t - 1} 2 \cdot 4e^{3\tau}\,d\tau = \frac83 e^{3(t - 1)} .
        $$

    - $t > 1$: overlap $\tau \le 0$, the whole of $x$.

        $$
        y(t) = \int_{-\infty}^{0} 8e^{3\tau}\,d\tau = \frac83 .
        $$

    $$
    y(t) = \begin{cases} \tfrac83 e^{3(t - 1)}, & t \le 1, \\ \tfrac83, & t > 1. \end{cases}
    $$

    $y$ is never zero: it is a positive exponential for $t \le 1$ and a positive constant after. It tends to 0 only as $t \to -\infty$.

    (d) At $t = 1$: $\tfrac83 e^{0} = \tfrac83$, equal to the constant branch. ✓ $y(0) = \tfrac83 e^{-3} \approx 0.133$. Area of $x$: $\int_{-\infty}^0 4e^{3t}\,dt = \tfrac43$. A step of height 2 accumulates twice the whole area, $2 \times \tfrac43 = \tfrac83$, which is the final value. ✓ (The area property does not apply here: $h$ has infinite area, and so does $y$.)

## Impulse trains and periodic extension

Combine the impulse rule with distributivity. For the impulse train $r(t) = \sum_{n=-\infty}^{\infty} \delta(t - nT_0)$ (L4 p.7):

$$
x(t) * r(t) = \sum_{n=-\infty}^{\infty} x(t) * \delta(t - nT_0) = \sum_{n=-\infty}^{\infty} x(t - nT_0) .
$$

Each impulse places one copy of $x$, so the result is periodic with period $T_0$: the **periodic extension** of $x$.

- If $x$ lasts no longer than $T_0$, the copies do not overlap, and one period is just $x$.
- If $x$ lasts longer than $T_0$, neighbouring copies **overlap and add**. The result is still periodic with period $T_0$, but one period no longer looks like $x$. To evaluate it at a time $t$, add $x(t - nT_0)$ over every $n$ whose copy covers $t$.

![Top: a triangle of height 2 on -1 to 1 and unit impulses every 3 seconds. Middle: separate triangles repeating every 3 seconds. Bottom: triangles every 1.5 seconds overlapping, shown dashed, and their sum, which peaks at 2 and dips to a flat level of 1 between peaks](img/s03-periodic.svg)
*A triangle of width 2 convolved with impulse trains. With $T_0 = 3$ each period is one triangle; with $T_0 = 1.5$ the copies overlap and their sum is flat at 1 between peaks, because the falling side of one copy and the rising side of the next add to $2(1 - t) + 2(t - 0.5) = 1$ on $[0.5, 1]$.*

This is the bridge to Fourier series: a periodic signal is a pulse convolved with an impulse train, and that structure gives its coefficients.

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"For any signal \\(x(t)\\), \\(x(t) \\ast \\delta(t + 2) = x(t - 2)\\). Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"An impulse at \\(t = a\\) shifts by \\(a\\): here \\(a = -2\\), so the result is \\(x(t + 2)\\), an advance, not a delay (L4 p.6)."},
  {"type":"num","q":"\\(x(t)\\) is nonzero only on \\([-2, 1]\\) and \\(h(t)\\) only on \\([3, 7]\\). At what time does the support of \\(y = x \\ast h\\) end (time in seconds)?","answer":8,"unit":"s","why":"Supports add: \\([-2 + 3,\\ 1 + 7] = [1, 8]\\). The overlap of \\(x(\\tau)\\) and \\(h(t - \\tau)\\) vanishes once the left edge \\(t - 7\\) passes 1 (L4 p.3)."},
  {"type":"num","q":"A pulse of height 4 on \\([0, 2]\\) is convolved with a pulse of height 0.5 on \\([0, 5]\\). What is the largest value of the output?","answer":4,"why":"The output is a trapezoid; on the plateau the narrow pulse sits inside the wide one, so the overlap length is 2 and the value is \\(4 \\times 0.5 \\times 2 = 4\\) (L4 pp.4–5)."},
  {"type":"mcq","q":"For any input \\(x(t)\\) for which it exists, what is \\(x(t) \\ast u(t)\\)?","options":["\\(\\int_{-\\infty}^{t} x(\\tau)\\,d\\tau\\)","\\(\\frac{dx}{dt}\\)","\\(x(t)\\,u(t)\\)","\\(\\int_{t}^{\\infty} x(\\tau)\\,d\\tau\\)"],"answer":0,"why":"\\(u(t - \\tau) = 1\\) only for \\(\\tau \\le t\\), so it cuts the integral off at \\(t\\): a running integral of \\(x\\) (L4 p.9)."},
  {"type":"num","q":"Let \\(x(t) = 3[u(t) - u(t - 2)]\\) and \\(r(t) = \\sum_{n} \\delta(t - 1.5n)\\). Find \\((x \\ast r)(0.25)\\).","answer":6,"why":"\\(x \\ast r = \\sum_n x(t - 1.5n)\\). At \\(t = 0.25\\) the copies for \\(n = 0\\) (argument 0.25) and \\(n = -1\\) (argument 1.75) both lie in \\([0, 2)\\); the pulse is longer than the period, so they add: \\(3 + 3 = 6\\) (the sum formula of L4 p.7)."},
  {"type":"num","q":"Find the peak value of \\(y(t) = e^{-3t}u(t) \\ast 2e^{-3t}u(t)\\).","answer":0.24525296078096154,"why":"For \\(t \\ge 0\\), \\(y = \\int_0^t 2e^{-3\\tau}e^{-3(t - \\tau)}\\,d\\tau = 2te^{-3t}\\). Setting \\(y' = 0\\) gives \\(t = 1/3\\), and \\(y(1/3) = 2/(3e) \\approx 0.245\\) (L4 p.8)."},
  {"type":"tf","q":"If \\(y = x \\ast h\\), then \\(x(t - 1) \\ast h(t - 2) = y(t - 3)\\). Decide, and write a one-sentence justification or counterexample before checking.","answer":true,"why":"\\(x(t - 1) = x \\ast \\delta(t - 1)\\) and \\(h(t - 2) = h \\ast \\delta(t - 2)\\); regrouping with commutativity and associativity gives \\(y \\ast \\delta(t - 1) \\ast \\delta(t - 2) = y(t - 3)\\) (L4 p.6)."},
  {"type":"mcq","q":"In \\(y(t) = \\int_{-\\infty}^{\\infty} x(\\tau)\\,h(t - \\tau)\\,d\\tau\\), what are the roles of \\(t\\) and \\(\\tau\\)?","options":["\\(\\tau\\) is the output time, held fixed, and \\(t\\) is integrated over","Both \\(t\\) and \\(\\tau\\) are integrated over","\\(t\\) is held fixed during the integral; \\(\\tau\\) is integrated over and disappears","\\(t\\) is held fixed and \\(\\tau\\) is integrated over, but the result is still a function of \\(\\tau\\)"],"answer":2,"why":"\\(t\\) is the output time you want, held fixed; \\(\\tau\\) is the integration variable, gone after integrating. Repeat for each \\(t\\) to get the whole output (L4 p.2)."},
  {"type":"open","q":"Explain why convolving a pulse \\(x(t)\\) of duration \\(D\\) with \\(\\sum_n \\delta(t - nT_0)\\) gives a periodic signal, and what changes when \\(D > T_0\\).","model":"By distributivity and the impulse rule, the result is \\(\\sum_n x(t - nT_0)\\): one copy of \\(x\\) per impulse. Shifting by \\(T_0\\) maps the set of copies onto itself, so the sum has period \\(T_0\\). If \\(D \\le T_0\\) the copies do not overlap and one period is \\(x\\) itself; if \\(D > T_0\\) neighbouring copies overlap and add, so one period is a sum of pieces of \\(x\\), not \\(x\\). L4 p.7 gives the sum formula but shows only the non-overlapping case \\(T_0 > D\\); the overlapping case follows from the same sum."},
  {"type":"open","q":"Show from the definition that \\(x(t) \\ast \\delta(t - a) = x(t - a)\\), and say what this means for a system whose impulse response is \\(\\delta(t - a)\\).","model":"Commute first: \\(x \\ast \\delta(t - a) = \\int \\delta(\\tau - a)\\,x(t - \\tau)\\,d\\tau\\). Sifting at \\(\\tau = a\\) gives \\(x(t - a)\\). So that system is a pure delay by \\(a\\) when \\(a > 0\\), and an advance when \\(a \\lt 0\\); with \\(a = 0\\) it passes the input unchanged (L4 p.6)."}
]
</script>
