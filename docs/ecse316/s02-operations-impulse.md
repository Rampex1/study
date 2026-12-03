# S2. Operations, steps and the impulse

*Lecture 3, Signals, operations, and impulses, pp. 4–11*

Most signals on an exam are a simple shape that has been shifted, stretched, flipped or switched on and off. This page gives one method, landmark mapping, for sketching any $Ax(at+b)$, shows how to write piecewise signals with unit steps, and introduces the unit impulse and its sifting property, which convolution and the Fourier transform rely on.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/s02-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s02-concepts.html" title="S2 concept map" loading="lazy"></iframe>

## Amplitude scaling and time shifting

Describe a signal by its **landmarks**: the points $(s, x(s))$ where its shape changes (corners, peaks, ends). An operation moves each landmark; you then reconnect them with the same kind of pieces (lines stay lines).

| Operation | Landmark map | Effect |
|---|---|---|
| $y(t) = Ax(t)$ | $(s, x(s)) \mapsto (s,\ Ax(s))$ | times fixed; values scaled; $A < 0$ also flips vertically |
| $y(t) = x(t - t_d)$ | $(s, x(s)) \mapsto (s + t_d,\ x(s))$ | delay if $t_d > 0$, advance if $t_d < 0$ |
| $y(t) = x(at)$, $a > 0$ | $(s, x(s)) \mapsto (s/a,\ x(s))$ | compress if $a > 1$, stretch if $0 < a < 1$; durations scale by $1/a$ |
| $y(t) = x(-t)$ | $(s, x(s)) \mapsto (-s,\ x(s))$ | time reversal: mirror about $t = 0$ |

The shift rule trips people up: in $x(t - 2)$ the feature at $s$ appears where $t - 2 = s$, so at $t = s + 2$, two units **later**. Always ask "when does the argument equal $s$?" rather than guessing a direction (L3 p.4).

Two kinds of reversal (L3 p.5):

- **Time reversal** $x(-t)$ moves feature times and keeps their values.
- **Amplitude reversal** $-x(t)$ keeps feature times and negates their values.

## Combined operations: $Ax(at + b)$

For $y(t) = Ax(at + b)$ with $a \ne 0$, an input feature at time $s$ appears when $at + b = s$:

$$
(s,\ x(s)) \;\mapsto\; \left(\frac{s - b}{a},\ A\,x(s)\right).
$$

**Method** (L3 p.6):

1. List the landmarks of $x$.
2. Map each one with the rule above.
3. Sort the new points by output time. If $a < 0$, the order reverses.
4. Connect them with the same pieces as the original, and write the nonzero interval.
5. Check one landmark by substituting its output time back into $at + b$.

The new duration is the old one divided by $|a|$. A useful way to see the order of operations: $x(at + b) = x\big(a(t + b/a)\big)$, which is $x(at)$ shifted by $-b/a$, not by $-b$. For example, $x(2t - 2)$ is $x(2t)$ delayed by 1, not by 2.

To get a formula rather than a sketch, substitute: replace every $s$ in the piecewise definition of $x(s)$ by $at + b$, and solve each interval condition for $t$.

!!! tip "Practice"
    The lecture's practice set phrases these as: map the landmarks, state the nonzero interval, sketch, and check the peak by substitution (L3 p.11).

We use one trapezoid throughout this page:

$$
g(t) = \begin{cases} 3(t + 1), & -1 \le t \le 0, \\ 3, & 0 < t \le 1, \\ \tfrac{3}{2}(3 - t), & 1 < t \le 3, \\ 0, & \text{otherwise,} \end{cases}
$$

with landmarks $(-1, 0)$, $(0, 3)$, $(1, 3)$, $(3, 0)$. It is asymmetric (a steep left side, a gentle right side), so a reversal is easy to spot.

**Example 1.** For the trapezoid $g(t)$ above:

(a) Map the four landmarks of $y_1(t) = 3g(2t + 1)$, give its nonzero interval, and check one point by substitution.

(b) Do the same for $y_2(t) = -g(-t/2 + 1)$.

(c) Write $y_1(t)$ as a piecewise formula.

(d) Find $y_1(-3/4)$ two ways: from the formula in (c), and directly from $g$.

??? success "Solution"
    (a) $a = 2$, $b = 1$, $A = 3$. Solve $2t + 1 = s$: $t = (s - 1)/2$, value $3g(s)$.

    | $s$ | $-1$ | $0$ | $1$ | $3$ |
    |---|---|---|---|---|
    | $t = (s-1)/2$ | $-1$ | $-1/2$ | $0$ | $1$ |
    | value $3g(s)$ | $0$ | $9$ | $9$ | $0$ |

    Nonzero on $-1 < t < 1$. Duration $4/2 = 2$, as expected for $a = 2$. Check: at $t = -1/2$ the argument is $2(-1/2) + 1 = 0$, and $3g(0) = 9$. ✓

    (b) $a = -1/2$, $b = 1$, $A = -1$. Solve $-t/2 + 1 = s$: $t = 2 - 2s$, value $-g(s)$.

    | $s$ | $-1$ | $0$ | $1$ | $3$ |
    |---|---|---|---|---|
    | $t = 2 - 2s$ | $4$ | $2$ | $0$ | $-4$ |
    | value $-g(s)$ | $0$ | $-3$ | $-3$ | $0$ |

    Sorted by time: $(-4, 0)$, $(0, -3)$, $(2, -3)$, $(4, 0)$. The order reversed because $a < 0$. Nonzero on $-4 < t < 4$, duration $4/(1/2) = 8$. The gentle side of $g$ is now on the left. Check: at $t = 2$ the argument is $-1 + 1 = 0$, and $-g(0) = -3$. ✓

    ![Three stacked plots: the trapezoid g(t) with landmarks at -1, 0, 1, 3; 3g(2t+1), compressed to the interval -1 to 1 with height 9; and -g(-t/2+1), stretched to -4 to 4, flipped in time and negated to depth -3](img/s02-landmarks.svg)
    *Landmarks (orange) move by $t = (s - b)/a$. Middle: compressed by 2, advanced by ½ and tripled. Bottom: stretched by 2, time-reversed, delayed by 2 and negated.*

    (c) Replace $s$ by $2t + 1$ in each piece of $g$ and multiply by 3:

    - $-1 \le 2t + 1 \le 0 \iff -1 \le t \le -\tfrac12$: $\;3 \cdot 3(2t + 2) = 18t + 18$;
    - $0 < 2t + 1 \le 1 \iff -\tfrac12 < t \le 0$: $\;3 \cdot 3 = 9$;
    - $1 < 2t + 1 \le 3 \iff 0 < t \le 1$: $\;3 \cdot \tfrac32(3 - 2t - 1) = 9 - 9t$.

    $$
    y_1(t) = \begin{cases} 18t + 18, & -1 \le t \le -\tfrac12, \\ 9, & -\tfrac12 < t \le 0, \\ 9 - 9t, & 0 < t \le 1, \\ 0, & \text{otherwise.} \end{cases}
    $$

    (d) From (c): $18(-0.75) + 18 = 4.5$. Directly: the argument is $2(-0.75) + 1 = -0.5$, and $3g(-0.5) = 3 \cdot 3(0.5) = 4.5$. ✓ The pieces also join up: $18(-\tfrac12) + 18 = 9$ and $9 - 9(1) = 0$.

## The unit step

$$
u(t) = \begin{cases} 0, & t < 0, \\ 1, & t \ge 0. \end{cases}
$$

The course convention is $u(0) = 1$. A transformed step equals 1 exactly where its argument is nonnegative (L3 p.7):

| Signal | Equals 1 when |
|---|---|
| $u(t - a)$ | $t \ge a$ |
| $u(-t)$ | $t \le 0$ |
| $u(c - t)$ | $t \le c$ |
| $u(2 - 2t)$ | $t \le 1$ |

Because $u(0) = 1$, $u(-t)$ and $1 - u(t)$ differ at the single point $t = 0$ (the first is 1 there, the second 0). An isolated point does not change an ordinary integral, but a question that asks for the value at a switching time wants you to use $u(0) = 1$.

### Gates and piecewise signals

For $a < b$, a difference of steps is a **gate** that is 1 on $[a, b)$:

$$
u(t - a) - u(t - b) = \begin{cases} 1, & a \le t < b, \\ 0, & \text{otherwise.} \end{cases}
$$

Multiplying $f(t)$ by the gate keeps $f$ only on $[a, b)$ (L3 p.8). Two ways to write a piecewise signal:

- **Gate each piece and add:** $x(t) = \sum_i f_i(t)\,[u(t - a_i) - u(t - a_{i+1})]$.
- **Add the changes:** at each breakpoint, add a step for each jump in level, and a ramp $(t - a)u(t - a)$ times the change in slope. This gives a shorter expression. Equivalently, at each breakpoint $a$, add (new expression − old expression)$\cdot u(t - a)$.

Check either form interval by interval: on each interval, only the steps whose switch time has passed are 1.

**Example 2.** Use unit steps (with $u(0) = 1$).

(a) Write the trapezoid $g(t)$ with gates, one per piece.

(b) Write $g(t)$ again as a sum of ramps, one per change of slope, and check it at $t = 0.5$, $t = 2$ and $t = 4$.

(c) A signal is 0 before $t = -2$, equals 1 on $[-2, 0)$, 4 on $[0, 2)$, $-2$ on $[2, 5)$, and 0 from 5 on. Write it as a sum of scaled, shifted steps and give its value at $t = 2$.

(d) Sketch $w(t) = 3u(1 - t) - 2u(t + 1)$, label its level on every interval, and give $w(-1)$ and $w(1)$.

??? success "Solution"
    (a) One gate per piece:

    $$
    g(t) = 3(t + 1)[u(t + 1) - u(t)] + 3[u(t) - u(t - 1)] + \tfrac32(3 - t)[u(t - 1) - u(t - 3)] .
    $$

    (b) The slope is 0, then 3 from $t = -1$, then 0 from $t = 0$, then $-\tfrac32$ from $t = 1$, then 0 from $t = 3$. The slope changes are $+3$, $-3$, $-\tfrac32$, $+\tfrac32$, and there are no jumps:

    $$
    g(t) = 3(t + 1)u(t + 1) - 3t\,u(t) - \tfrac32(t - 1)u(t - 1) + \tfrac32(t - 3)u(t - 3) .
    $$

    - $t = 0.5$: $3(1.5) - 3(0.5) = 3$. ✓
    - $t = 2$: $3(3) - 3(2) - \tfrac32(1) = 1.5 = \tfrac32(3 - 2)$. ✓
    - $t = 4$: $3(5) - 3(4) - \tfrac32(3) + \tfrac32(1) = 15 - 12 - 4.5 + 1.5 = 0$. ✓

    (c) The jumps are $+1$ at $-2$, $+3$ at 0, $-6$ at 2, and $+2$ at 5:

    $$
    q(t) = u(t + 2) + 3u(t) - 6u(t - 2) + 2u(t - 5) .
    $$

    At $t = 2$ the first three steps are on (since $u(0) = 1$): $q(2) = 1 + 3 - 6 = -2$, the level of the interval that starts at 2. Check after 5: $1 + 3 - 6 + 2 = 0$. ✓

    (d) $u(1 - t) = 1$ for $t \le 1$; $u(t + 1) = 1$ for $t \ge -1$.

    | Interval | $3u(1-t)$ | $-2u(t+1)$ | $w(t)$ |
    |---|---|---|---|
    | $t < -1$ | 3 | 0 | 3 |
    | $-1 \le t \le 1$ | 3 | $-2$ | 1 |
    | $t > 1$ | 0 | $-2$ | $-2$ |

    At both switching times both steps have argument $\ge 0$: $w(-1) = 3 - 2 = 1$ and $w(1) = 3u(0) - 2u(2) = 1$. The middle level includes both endpoints because the reflected step is on up to and including $t = 1$.

    ![Left: a staircase q(t) with levels 0, 1, 4, -2, 0 switching at -2, 0, 2 and 5, filled dots at the left end of each new level. Right: w(t) equal to 3 before -1, 1 on the closed interval from -1 to 1, and -2 after 1](img/s02-steps.svg)
    *Filled dots mark the value taken at a switching time. In $w$, the middle level owns both endpoints.*

## The unit impulse

Take a rectangular pulse of width $\varepsilon$ centred at 0, with its height set so the area is always 1 (L3 p.9):

$$
p_\varepsilon(t) = \begin{cases} 1/\varepsilon, & -\varepsilon/2 < t < \varepsilon/2, \\ 0, & \text{otherwise,} \end{cases} \qquad \int_{-\infty}^{\infty} p_\varepsilon(t)\,dt = 1 .
$$

As $\varepsilon \to 0^+$ the width shrinks, the height grows without bound, and the area stays 1. The idealised limit is the **unit impulse** $\delta(t)$, defined by what it does under an integral:

$$
\delta(t) = 0 \ \ (t \ne 0), \qquad \int_{-\infty}^{\infty} \delta(t)\,dt = 1 .
$$

![Left: unit-area rectangular pulses of width 2, 1 and 0.5 with heights 0.5, 1 and 2. Middle: an arrow at t = 0 labelled 1, the limit delta(t). Right: arrows at -2 labelled 2.5, at 0 labelled 1, and a downward arrow at 1.5 labelled -1](img/s02-impulse.svg)
*Narrower pulses are taller, but each has area 1; the limit is drawn as an arrow labelled with its weight. Right: arrow labels are weights, and a negative weight points down.*

**Weight, not height.** $A\delta(t - t_0)$ is an impulse at location $t_0$ with **weight** $A$:

$$
\int_{-\infty}^{\infty} A\,\delta(t - t_0)\,dt = A .
$$

The number beside the arrow is this area. It is not a peak value; the "height" of an impulse is not a finite number. In sketches, the arrow length is drawn in proportion to the weight only for readability.

**The impulse is even:** $\delta(-t) = \delta(t)$. So a reflected impulse sits where its argument is zero:

$$
\delta(t_0 - t) = \delta(t - t_0), \qquad \delta(-t - a) = \delta(t + a) .
$$

In each case, set the argument to zero and solve for $t$ to find the location.

**Area and energy differ.** Every $p_\varepsilon$ has area 1, but its energy is

$$
E_{p_\varepsilon} = \int_{-\varepsilon/2}^{\varepsilon/2} \frac{1}{\varepsilon^2}\,dt = \frac{1}{\varepsilon} \to \infty .
$$

That is a statement about the approximating pulses. The energy formula is not applied to $\delta$ itself (L3 p.9).

## Sifting

If $f$ is continuous at $t_0$, integrating it against the shifted pulse $p_\varepsilon(t - t_0)$ gives the average of $f$ over a window of width $\varepsilon$ around $t_0$. As the window shrinks, that average tends to $f(t_0)$. The impulse inherits the limit (L3 p.10):

$$
\int_{-\infty}^{\infty} f(t)\,\delta(t - t_0)\,dt = f(t_0) .
$$

**Rules for evaluating sifting integrals**

1. Rewrite every reflected impulse with evenness, $\delta(c - t) = \delta(t - c)$, so you can read off its location.
2. Over a finite interval, keep only the impulses whose location lies inside it. An impulse outside contributes 0.
3. Each impulse contributes (its weight) × (the rest of the integrand at its location).

**Multiplying by an impulse** (no integral) keeps an impulse, with a new weight:

$$
f(t)\,\delta(t - t_0) = f(t_0)\,\delta(t - t_0) .
$$

The product is a signal (an impulse of weight $f(t_0)$); its integral is a number. Do not confuse the two: $(t^2 - 4t)\delta(t - 3)$ simplifies to $-3\delta(t - 3)$, while its integral over all $t$ is $-3$.

!!! exam "On the exam"
    Midterm 1 had a 2-mark short answer: an integral over all time of a polynomial times an impulse whose argument had $-t$ in it. The model solution rewrites the impulse with evenness first, then sifts. A common slip is to sift at the wrong sign, such as $t = 5$ for $\delta(-t - 5)$, which is located at $t = -5$.

**Example 3.** Evaluate, writing the location of each impulse first.

(a) $\displaystyle\int_{-\infty}^{\infty} e^{-t}\cos(\pi t)\,\delta(1 - t)\,dt$

(b) $\displaystyle\int_{-\infty}^{\infty} (t^2 + 3t)\,\delta(-t - 2)\,dt$

(c) $\displaystyle\int_{-1}^{2} (t^2 + 1)\big[3\delta(t - 1) - 2\delta(t + 3) + \delta(-t)\big]\,dt$

(d) Simplify $(t^2 - 4t)\,\delta(t - 3)$, then integrate it over all $t$.

(e) $\displaystyle\int_{-\infty}^{\infty} y_1(t)\,\delta(t + \tfrac34)\,dt$, where $y_1(t) = 3g(2t + 1)$ from Example 1.

??? success "Solution"
    (a) $\delta(1 - t) = \delta(t - 1)$: location $t = 1$, weight 1.

    $$
    e^{-1}\cos(\pi) = -e^{-1} \approx -0.368 .
    $$

    (b) $\delta(-t - 2) = \delta(t + 2)$: location $t = -2$.

    $$
    (-2)^2 + 3(-2) = 4 - 6 = -2 .
    $$

    (c) Locations: $t = 1$ (weight 3, inside $[-1, 2]$), $t = -3$ (outside, drop it), and $\delta(-t) = \delta(t)$ at $t = 0$ (weight 1, inside).

    $$
    3(1^2 + 1) + 1\cdot(0^2 + 1) = 6 + 1 = 7 .
    $$

    (d) $(t^2 - 4t)\delta(t - 3) = (9 - 12)\delta(t - 3) = -3\delta(t - 3)$, an impulse at 3 of weight $-3$ (drawn as a downward arrow). Its integral over all $t$ is the number $-3$.

    (e) Location $t = -3/4$. Sifting gives $y_1(-3/4) = 4.5$, found two ways in Example 1(d).

    **Check.** In (c), the dropped impulse at $-3$ would have added $-2(9 + 1) = -20$; leaving it in is the usual finite-interval error.

**Example 4.** A pulse $v_\varepsilon(t)$ has height $h$ on $1 - \varepsilon/2 < t < 1 + \varepsilon/2$, is zero elsewhere, and has area 3 for every $\varepsilon > 0$.

(a) Find $h$ and the energy of $v_\varepsilon$ as functions of $\varepsilon$, and evaluate both at $\varepsilon = 0.2$ and $\varepsilon = 0.1$.

(b) What does $v_\varepsilon$ approach as $\varepsilon \to 0^+$? State its location and weight, and what the arrow label means.

(c) Evaluate $\int_{-\infty}^{\infty} (t^2 + 1)\,v_\varepsilon(t)\,dt$ exactly for $\varepsilon = 0.2$, and compare it with the sifting result for the limit.

??? success "Solution"
    (a) Area $= h\varepsilon = 3$, so $h = 3/\varepsilon$. Energy $= h^2\varepsilon = 9/\varepsilon$.

    - $\varepsilon = 0.2$: $h = 15$, energy $= 45$.
    - $\varepsilon = 0.1$: $h = 30$, energy $= 90$.

    The height and energy grow without bound; the area stays 3.

    (b) $v_\varepsilon(t) \to 3\delta(t - 1)$: location $t = 1$, weight 3. The label 3 is the area under the impulse, not a height.

    (c)

    $$
    \frac{3}{0.2}\int_{0.9}^{1.1}(t^2 + 1)\,dt = 15\left[\frac{t^3}{3} + t\right]_{0.9}^{1.1} = 15\left(\frac{1.331 - 0.729}{3} + 0.2\right) = 15(0.40067) = 6.01 .
    $$

    The limit gives $\int (t^2 + 1)\,3\delta(t - 1)\,dt = 3(1 + 1) = 6$. The pulse version is 3 times the average of $t^2 + 1$ over a window around 1, which is already within 0.01 of the sifting answer.

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"The signal \\(\\delta(4 - t)\\) is an impulse located at \\(t = -4\\). Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"The impulse is even, so \\(\\delta(4 - t) = \\delta(t - 4)\\), which sits where its argument is zero, at \\(t = 4\\) (L3 p.9)."},
  {"type":"mcq","q":"A sketch shows an arrow at \\(t = -1\\) labelled 5. What does the 5 tell you?","options":["The peak value of the signal at \\(t = -1\\)","The area under the impulse (its weight)","The energy of the impulse","The width of the pulse the impulse came from"],"answer":1,"why":"\\(5\\delta(t + 1)\\) has weight 5: its integral is 5. The label is integrated weight, not a finite peak amplitude (L3 p.9)."},
  {"type":"num","q":"Evaluate \\(\\int_{-\\infty}^{\\infty} (t^2 + 2t + 5)\\,\\delta(-t - 1)\\,dt\\).","answer":4,"why":"\\(\\delta(-t - 1) = \\delta(t + 1)\\), located at \\(t = -1\\): \\(1 - 2 + 5 = 4\\) (L3 pp.9–10)."},
  {"type":"num","q":"Evaluate \\(\\int_{0}^{5} \\cos(\\pi t)\\,[\\delta(t - 2) + \\delta(t + 2) + 3\\delta(t - 4.5)]\\,dt\\).","answer":1,"why":"Only \\(t = 2\\) and \\(t = 4.5\\) lie in \\([0, 5]\\): \\(\\cos(2\\pi) + 3\\cos(4.5\\pi) = 1 + 0 = 1\\); the impulse at \\(-2\\) is outside (L3 p.10)."},
  {"type":"num","q":"A signal \\(x(t)\\) has its peak at \\(t = 4\\). At what time is the peak of \\(x(-2t + 6)\\)?","answer":1,"why":"The peak appears when \\(-2t + 6 = 4\\), so \\(t = (4 - 6)/(-2) = 1\\) (L3 p.6)."},
  {"type":"mcq","q":"Using the course convention \\(u(0) = 1\\), for which \\(t\\) does \\(u(2 - t) = 1\\)?","options":["\\(t \\lt 2\\)","\\(t \\ge 2\\)","\\(t \\le 2\\)","\\(t \\ge -2\\)"],"answer":2,"why":"A step equals 1 where its argument is nonnegative: \\(2 - t \\ge 0\\) gives \\(t \\le 2\\), and the endpoint is included because \\(u(0) = 1\\) (L3 p.7)."},
  {"type":"num","q":"A centred rectangular pulse has width 0.1 and area 2. Find its energy.","answer":40,"why":"Height \\(= 2/0.1 = 20\\), so energy \\(= 20^2 \\times 0.1 = 40\\). Area stays fixed as the width shrinks, but energy grows like \\(1/\\varepsilon\\) (L3 p.9)."},
  {"type":"tf","q":"\\((t^2 + 1)\\,\\delta(t - 2)\\) and \\(5\\,\\delta(t - 2)\\) are the same signal. Decide, and write a one-sentence justification or counterexample before checking.","answer":true,"why":"Multiplying by an impulse keeps the impulse and replaces the multiplier by its value at the location: \\(f(t)\\delta(t - 2) = f(2)\\delta(t - 2) = 5\\delta(t - 2)\\) (L3 p.10)."},
  {"type":"open","q":"A signal is 0 for \\(t \\lt -1\\), equals 2 on \\([-1, 1)\\), equals \\(t\\) on \\([1, 3)\\), and is 0 from \\(t = 3\\) on. Write it with unit steps, once by gating each piece and once by adding the changes, and check your second form at \\(t = 2.5\\).","model":"Gated: \\(x(t) = 2[u(t+1) - u(t-1)] + t[u(t-1) - u(t-3)]\\). Changes: \\(x(t) = 2u(t+1) + (t - 2)u(t-1) - t\\,u(t-3)\\), since at \\(t = 1\\) the signal switches from 2 to \\(t\\) (add \\(t - 2\\)) and at \\(t = 3\\) it switches from \\(t\\) to 0 (subtract \\(t\\)). Check at \\(t = 2.5\\): \\(2 + 0.5 = 2.5 = t\\); for \\(t \\ge 3\\): \\(2 + t - 2 - t = 0\\) (L3 p.8)."},
  {"type":"open","q":"Explain the difference between \\((t^3 + 2)\\,\\delta(t + 1)\\) and \\(\\int_{-\\infty}^{\\infty} (t^3 + 2)\\,\\delta(t + 1)\\,dt\\), and give each one.","model":"The first is a signal: an impulse at \\(t = -1\\) with weight \\(f(-1) = -1 + 2 = 1\\), so it equals \\(\\delta(t + 1)\\). The second is a number, the sifting result \\(f(-1) = 1\\). Multiplying keeps an impulse; integrating turns it into a scalar (L3 p.10)."}
]
</script>
