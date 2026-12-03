# S6. Discrete-time signals and the DTFT

*Lecture 7, Discrete-time signals and sampling, pp. 1–13*

A discrete-time signal is a sequence $x[n]$ defined only at integers $n$. Most continuous-time tools carry over with sums in place of integrals: energy and power, shifts, convolution, and a Fourier transform. Two things are new: frequency labels repeat every $2\pi$, and a sampled exponential need not be periodic. Midterm 2 spent most of a question and three short answers on this material.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/s06-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s06-concepts.html" title="S6 concept map" loading="lazy"></iframe>

## Sequences, energy and power

A **discrete-time signal** is a sequence $x[n]$, $n \in \mathbb{Z}$ (L7 p.1). The values may be real or complex and are not rounded: discrete time is about the index, not the amplitudes. There is nothing between $n$ and $n + 1$. Draw it as a **stem plot**, one stem per sample, with no curve joining the dots.

Energy and average power replace the integrals of [S1](s01-signals.md) by sums (L7 p.1):

$$
E_x = \sum_{n=-\infty}^{\infty} |x[n]|^2 , \qquad P_x = \lim_{N\to\infty} \frac{1}{2N + 1}\sum_{n=-N}^{N} |x[n]|^2 .
$$

- The window $-N \le n \le N$ holds $2N + 1$ samples, not $2N$.
- **Energy signal:** $0 < E_x < \infty$, and then $P_x = 0$. **Power signal:** $0 < P_x < \infty$, and then $E_x = \infty$. Some signals are neither.
- A **periodic** sequence with period $N_0$ has $P_x = \dfrac{1}{N_0}\sum_{n=0}^{N_0 - 1}|x[n]|^2$, an average over one period.
- A finite sequence has finite energy, so its power is zero. By contrast, $x[n] = 1$ for every $n$ has $E_x = \infty$ and $P_x = 1$.

!!! exam "On the exam"
    A Midterm 2 short answer gave a sequence of three weighted impulses and asked for its energy and its average power. Square each weight and add; then say why the power is 0 (finite energy divided by $2N + 1 \to \infty$).

**Example 1.** Find $E_x$ and $P_x$ for each sequence and classify it as an energy signal, a power signal or neither.

(a) $x_1[n] = 3\delta[n + 1] - 2\delta[n - 1] + \delta[n - 4]$.

(b) $x_2[n] = 3\cos(\pi n/2)$.

(c) $x_3[n] = (0.8)^n u[n]$.

(d) $u[n]$.

??? success "Solution"
    (a) Three nonzero samples: $E = 3^2 + (-2)^2 + 1^2 = 14$. Then $P = \lim 14/(2N + 1) = 0$. Energy signal.

    (b) The values repeat $3, 0, -3, 0$ with period $N_0 = 4$. Over one period:

    $$
    P = \frac{1}{4}\left(9 + 0 + 9 + 0\right) = 4.5 .
    $$

    Every period adds 18 to the energy, so $E = \infty$. Power signal. Check: a cosine $A\cos(\Omega n)$ with $0 < \Omega < \pi$ has power $A^2/2 = 4.5$, as in continuous time. The condition matters: $A\cos(\pi n) = \pm A$ has power $A^2$.

    (c) $|x_3[n]|^2 = (0.64)^n$ for $n \ge 0$. A geometric series with ratio $0.64 < 1$ (the same series as L7 p.12):

    $$
    E = \sum_{n=0}^{\infty}(0.64)^n = \frac{1}{1 - 0.64} = \frac{25}{9} \approx 2.778 .
    $$

    $P = 0$. Energy signal, even though it never ends.

    (d) $E = \infty$. In the window, $u[n] = 1$ for $n = 0, \dots, N$: that is $N + 1$ samples, so

    $$
    P = \lim_{N\to\infty}\frac{N + 1}{2N + 1} = \frac12 .
    $$

    Power signal. Check: half the samples of the window are on, so half the power of the constant 1.

## Shifts, reversal, decimation and expansion

All four operations act on the **index** (L7 pp.2–3). Track where each sample goes.

| Operation | Definition | Sample at $k$ moves to | Loses samples? |
|---|---|---|---|
| Delay by $n_0 > 0$ | $x[n - n_0]$ | $k + n_0$ | no |
| Advance by $n_0 > 0$ | $x[n + n_0]$ | $k - n_0$ | no |
| Reversal | $x[-n]$ | $-k$ | no |
| Decimation by $M$ | $x[Mn]$ | $k/M$, only if $M \mid k$ | yes: drops samples not at multiples of $M$ |
| Expansion by $L$ | $x[n/L]$ when $L \mid n$, else 0 | $Lk$ | no: inserts $L - 1$ zeros between samples |

- Shifts and reversal keep every sample, so they keep the energy (L7 p.2).
- **Decimation generally loses information** (L7 p.3). Unlike continuous time, $x[2n]$ is not a compression you can undo, because the odd-indexed samples are gone.
- Expansion keeps every value: $z[Lk] = x[k]$. Decimating an expanded sequence by the same factor gives the original back.
- **Combined operations.** Read $x[1 - n]$ as $x[-(n - 1)]$: reverse, then delay by 1. Or find each output sample directly: $w[n] = x[1 - n]$ means $w$ at $n$ is $x$ at $1 - n$.

!!! exam "On the exam"
    A Midterm 2 short answer defined a sequence by keeping every second sample of $x$ and then putting zeros back in between, and asked whether the result always equals $x$. Answer true or false, then give one sequence that shows it.

**Example 2.** Let $x[-1] = 1$, $x[0] = 3$, $x[1] = 2$, $x[2] = -1$, $x[3] = 2$, and $x[n] = 0$ elsewhere.

(a) List the nonzero samples of $w[n] = x[1 - n]$.

(b) Let $d[n] = x[2n]$. List its nonzero samples and compare $E_d$ with $E_x$.

(c) Expand $d$ by 2 to get $z[n]$. Is $z[n] = x[n]$?

(d) If instead you expand $x$ by 3 and then decimate the result by 3, what do you get?

??? success "Solution"
    (a) $w[n] = x[1 - n]$: the sample of $x$ at $k$ lands at $n = 1 - k$.

    | $n$ | $-2$ | $-1$ | 0 | 1 | 2 |
    |---|---|---|---|---|---|
    | $w[n]$ | $x[3] = 2$ | $x[2] = -1$ | $x[1] = 2$ | $x[0] = 3$ | $x[-1] = 1$ |

    Check: $x[-n]$ puts the peak 3 at $n = 0$; the delay by 1 moves it to $n = 1$. ✓ $E_w = E_x = 1 + 9 + 4 + 1 + 4 = 19$.

    (b) $d[n] = x[2n]$: $d[0] = x[0] = 3$, $d[1] = x[2] = -1$, $d[-1] = x[-2] = 0$, $d[2] = x[4] = 0$. So $d$ has only two nonzero samples, and $E_d = 9 + 1 = 10 < 19$. The samples at odd $n$ ($1$, $2$, $2$) were discarded.

    (c) $z[2k] = d[k]$ and $z$ is 0 at odd $n$: $z[0] = 3$, $z[2] = -1$, all else 0. But $x[-1] = 1$, $x[1] = 2$, $x[3] = 2$ are not 0, so $z \ne x$. The two agree only for a sequence that is already 0 at every odd index.

    (d) Expanding by 3 puts $x[k]$ at $3k$. Decimating by 3 keeps exactly the samples at multiples of 3 and moves the one at $3k$ back to $k$. The result is $x[n]$ again: expansion first loses nothing.

![Four stem plots on n from -5 to 7. The first, x, has values 1, 3, 2, -1, 2 at n = -1 to 3. The second, x reversed and delayed by 1, has 2, -1, 2, 3, 1 at n = -2 to 2. The third, x decimated by 2, has 3 at n = 0 and -1 at n = 1. The fourth, that result expanded by 2, has 3 at n = 0 and -1 at n = 2, with orange open circles at n = -1, 1, 3 marking the samples of x that were lost](img/s06-ops.svg)
*Example 2. Reversal and shifts keep all five samples; decimation keeps two, and expansion cannot bring the other three back.*

## The unit impulse and the unit step

The discrete-time **unit impulse** is an ordinary sequence (L7 p.5):

$$
\delta[n] = \begin{cases} 1, & n = 0, \\ 0, & n \ne 0. \end{cases}
$$

It needs no limit or area argument, unlike $\delta(t)$ in [S2](s02-operations-impulse.md). $A\delta[n - k]$ is a single sample of value $A$ at $n = k$, so **every sequence is a sum of weighted, shifted impulses**:

$$
x[n] = \sum_{k=-\infty}^{\infty} x[k]\,\delta[n - k] .
$$

For example, $\delta[n] + 2\delta[n - 1] - \delta[n - 2]$ is the sequence $1, 2, -1$ at $n = 0, 1, 2$. Writing a short sequence this way is the fastest route to its energy, its DTFT and its convolutions.

The **unit step** is $u[n] = 1$ for $n \ge 0$ and 0 for $n < 0$; in particular $u[0] = 1$ (L7 p.6). The two are linked by a difference and a running sum:

$$
\delta[n] = u[n] - u[n - 1], \qquad u[n] = \sum_{k=-\infty}^{n}\delta[k] .
$$

A **pulse from two steps:** $u[n] - u[n - K] = 1$ for $n = 0, 1, \dots, K - 1$ and 0 elsewhere. It has $K$ samples, energy $K$ and power 0. Generalising L7 p.6, $u[n - a] - u[n - b]$ with $a < b$ is 1 for $a \le n \le b - 1$: the second step switches off at $b$, so $b$ itself is excluded.

## Discrete-time convolution

As in continuous time ([S3](s03-convolution.md)), the output of an LTI system is the input convolved with the impulse response (L7 p.4):

$$
y[n] = (x * h)[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n - k] .
$$

There are three ways to evaluate it. Use whichever is fastest, and another as a check.

1. **Flip and shift** (L7 p.4). Keep $x[k]$ fixed. Reverse $h[k]$ to $h[-k]$, slide it to $h[n - k]$, multiply sample by sample and add. Repeat for each $n$.
2. **Sum of shifted impulse responses.** Write $x[n] = \sum_k x[k]\delta[n - k]$. Each $x[k]\delta[n - k]$ produces $x[k]h[n - k]$, a copy of $h$ moved to start at $k$ and scaled by $x[k]$. Add the copies in a table, column by column.
3. **Polynomial multiplication** (L7 p.13). Multiply the two DTFTs as polynomials in $e^{-j\Omega}$; the coefficient of $e^{-j\Omega n}$ is $y[n]$. See [Properties](#dtft-properties) below.

**Support and length** (generalising L7 p.4). If $x$ is nonzero only on $a_1 \le n \le b_1$ and $h$ only on $a_2 \le n \le b_2$, then $y$ can be nonzero only on $a_1 + a_2 \le n \le b_1 + b_2$. A sequence of $L_1$ samples convolved with one of $L_2$ samples has $L_1 + L_2 - 1$ samples. Write the support first; it tells you which $n$ to compute.

**Quick checks** (derived from the convolution property below): $\sum_n y[n] = \left(\sum_n x[n]\right)\left(\sum_n h[n]\right)$, which is $Y_d(0) = X_d(0)H_d(0)$. The same holds for the alternating sums $\sum_n (-1)^n y[n]$, which is $\Omega = \pi$.

!!! exam "On the exam"
    Midterm 2 gave an LTI system at rest with a two-sample impulse response and a two-sample input, and wanted the output written as weighted, shifted unit impulses, with the working shown. Method 2 with a small table is the cleanest presentation.

**Example 3.** An LTI system has $h[n] = \delta[n + 1] + 2\delta[n] - \delta[n - 1]$. The input is $x[n] = 2\delta[n] - \delta[n - 1] + 3\delta[n - 2]$.

(a) Before computing, give the support and the number of samples of $y = x * h$.

(b) Find $y[1]$ by flip and shift.

(c) Find all of $y[n]$ as a sum of shifted impulse responses, and write it with unit impulses.

(d) Check (c) two ways.

??? success "Solution"
    (a) $x$ lives on $0 \le n \le 2$ and $h$ on $-1 \le n \le 1$, so $y$ lives on $-1 \le n \le 3$: $3 + 3 - 1 = 5$ samples.

    (b) $h[1 - k]$ is $h$ reversed and moved so that $h[0]$ sits at $k = 1$: it equals $h[-1] = 1$ at $k = 2$, $h[0] = 2$ at $k = 1$ and $h[1] = -1$ at $k = 0$. Multiply by $x[k]$ and add:

    $$
    y[1] = x[0]h[1] + x[1]h[0] + x[2]h[-1] = 2(-1) + (-1)(2) + 3(1) = -1 .
    $$

    (c) $y[n] = 2h[n] - h[n - 1] + 3h[n - 2]$. Each row is a scaled copy of $h = (1, 2, -1)$ starting one place further right:

    | $n$ | $-1$ | 0 | 1 | 2 | 3 |
    |---|---|---|---|---|---|
    | $2h[n]$ | 2 | 4 | $-2$ | | |
    | $-h[n - 1]$ | | $-1$ | $-2$ | 1 | |
    | $3h[n - 2]$ | | | 3 | 6 | $-3$ |
    | $y[n]$ | 2 | 3 | $-1$ | 7 | $-3$ |

    $$
    y[n] = 2\delta[n + 1] + 3\delta[n] - \delta[n - 1] + 7\delta[n - 2] - 3\delta[n - 3] .
    $$

    The $n = 1$ column agrees with (b). ✓

    (d) Sums: $\sum y = 2 + 3 - 1 + 7 - 3 = 8$ and $\left(\sum x\right)\left(\sum h\right) = 4 \cdot 2 = 8$. ✓ Polynomials, with $q = e^{-j\Omega}$:

    $$
    (2 - q + 3q^2)(q^{-1} + 2 - q) = 2q^{-1} + 3 - q + 7q^2 - 3q^3 ,
    $$

    whose coefficients are $y[-1], \dots, y[3]$. ✓ `np.convolve([2, -1, 3], [1, 2, -1])` gives `[2, 3, -1, 7, -3]` as well.

![Top: blue stems of x with values 2, -1, 3 at k = 0, 1, 2, and orange stems of h reversed and shifted to n = 1, with values -1, 2, 1 at k = 0, 1, 2. Bottom: the output y with values 2, 3, -1, 7, -3 at n = -1 to 3](img/s06-conv.svg)
*Example 3. At $n = 1$ the reversed, shifted $h$ lines up with all three samples of $x$; the products sum to $-1$.*

## Discrete-time exponentials

The discrete-time building block is (L7 p.7)

$$
e^{j\Omega n} = \cos(\Omega n) + j\sin(\Omega n), \qquad \Omega \text{ in rad/sample}.
$$

The phase advances by $\Omega$ per sample, and $|e^{j\Omega n}| = 1$, so its power is 1 and its energy infinite. Two continuous-time habits fail here.

### Frequency labels repeat every $2\pi$

For any integer $m$, $e^{j2\pi mn} = 1$ at every integer $n$, so (L7 p.8)

$$
e^{j(\Omega + 2\pi m)n} = e^{j\Omega n} .
$$

$\Omega$ and $\Omega + 2\pi m$ are **the same sequence**. Only one interval of length $2\pi$ matters, usually $[-\pi, \pi)$, and the largest distinct frequency is $|\Omega| = \pi$:

$$
e^{j\pi n} = (-1)^n ,
$$

which flips sign at every sample: the fastest possible discrete-time oscillation. To reduce a frequency, subtract the multiple of $2\pi$ that lands it in $[-\pi, \pi)$. For example $7\pi/4 - 2\pi = -\pi/4$, so $e^{j(7\pi/4)n} = e^{-j(\pi/4)n}$. For a cosine the sign of the reduced frequency does not matter, since cosine is even: $\cos(7\pi n/4) = \cos(\pi n/4)$. For a sine it flips the sign: $\sin(7\pi n/4) = -\sin(\pi n/4)$.

### Periodic only if $\Omega/2\pi$ is rational

A sequence is periodic with period $N$ (a positive integer) if $x[n + N] = x[n]$ for all $n$; the smallest such $N$ is the **fundamental period** (L7 p.9). For an exponential,

$$
e^{j\Omega(n + N)} = e^{j\Omega n} \iff e^{j\Omega N} = 1 \iff \Omega N = 2\pi k \text{ for some integer } k .
$$

So $e^{j\Omega n}$ is periodic **only if $\Omega/2\pi = k/N$ is rational**. Write $\Omega/2\pi = p/q$ in lowest terms with $q > 0$; then the fundamental period is $N = q$. A constant has period 1.

- $\cos(\pi n/3)$: $\Omega/2\pi = 1/6$, so $N = 6$.
- $\cos(n)$: $\Omega/2\pi = 1/(2\pi)$ is irrational, so it **never repeats exactly**, even though its stem plot looks nearly periodic (L7 p.9).
- The same test applies to $\cos(\Omega n)$ and $\sin(\Omega n)$ (generalising L7 p.9): they are periodic exactly when $\Omega/2\pi$ is rational, with the same fundamental period $q$. The only exception is a sine that is zero at every sample, such as $\sin(\pi n)$.

**Sums** (L7 p.10). If $x_1$ has period $N_1$ and $x_2$ has period $N_2$, both repeat after $\operatorname{lcm}(N_1, N_2)$ samples, so that is a period of $x_1 + x_2$. The lecture shows it is the fundamental period for $e^{j(2\pi/3)n} + e^{j(3\pi/4)n}$, with $N = \operatorname{lcm}(3, 8) = 24$. A periodic sequence plus one non-periodic sinusoid is not periodic.

Keep two statements apart (L7 p.10). Replacing $\Omega$ by $\Omega + 2\pi$ never changes the sequence; that is a fact about **frequency**. Replacing $n$ by $n + N$ leaves it unchanged only when $\Omega N$ is a multiple of $2\pi$; that is a fact about **time**.

!!! exam "On the exam"
    A Midterm 2 short answer asked for the fundamental period of a single discrete-time cosine. Set $\Omega N = 2\pi k$, reduce to integers, and take the smallest positive $N$; state the matching $k$.

**Example 4.** Find the fundamental period of each sequence, or show that it is not periodic.

(a) $x_1[n] = \cos(6\pi n/5)$. Also give the frequency in $[0, \pi]$ that produces the same sequence.

(b) $x_2[n] = \sin(\pi n/4)$.

(c) $x_3[n] = x_1[n] + x_2[n]$.

(d) $x_4[n] = \cos(2n) + x_2[n]$.

??? success "Solution"
    (a) $\dfrac{6\pi}{5}N = 2\pi k \Rightarrow 3N = 5k$. The smallest positive solution is $N_1 = 5$ (with $k = 3$). Equivalently, $\Omega/2\pi = 3/5$ in lowest terms, so $N = 5$. Since $6\pi/5 - 2\pi = -4\pi/5$ and cosine is even, $x_1[n] = \cos(4\pi n/5)$: frequency $4\pi/5$ rad/sample.

    (b) $\dfrac{\pi}{4}N = 2\pi k \Rightarrow N = 8k$, so $N_2 = 8$ ($\Omega/2\pi = 1/8$).

    (c) $\operatorname{lcm}(5, 8) = 40$, so $x_3$ repeats every 40 samples. It is the fundamental period: a direct check of $N = 1, \dots, 39$ finds no smaller period. Intuitively, a period of the sum must also be a period of each tone, because two different frequencies (frequencies distinct after reduction to $[0, \pi]$) cannot cancel each other's change.

    (d) $\Omega/2\pi = 1/\pi$ is irrational, so $\cos(2n)$ never repeats, and neither does $x_4$. Not periodic.

    Check (a) at one sample: $x_1[5] = \cos(6\pi) = 1 = x_1[0]$ ✓, while $x_1[1] = \cos(6\pi/5) \approx -0.809 \ne 1$.

## The discrete-time Fourier transform

The **DTFT pair** (L7 p.11), written $x[n] \overset{\text{DTFT}}{\longleftrightarrow} X_d(\Omega)$:

$$
X_d(\Omega) = \sum_{n=-\infty}^{\infty} x[n]\,e^{-j\Omega n} \quad \text{(analysis)}, \qquad x[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi} X_d(\Omega)\,e^{j\Omega n}\,d\Omega \quad \text{(synthesis)} .
$$

- The time index is an integer, but $\Omega$ is **continuous**, in rad/sample. The subscript $d$ separates it from the continuous-time $X(\omega)$ of [S5](s05-fourier-transform.md), whose $\omega$ is in rad/s.
- Analysis has the minus sign and a sum; synthesis has the plus sign, $1/2\pi$, and an integral over **one** interval of length $2\pi$, because frequencies outside it repeat the same building blocks.
- **Every DTFT is $2\pi$-periodic** (L7 p.11): $e^{-j(\Omega + 2\pi)n} = e^{-j\Omega n}$ at integer $n$, so $X_d(\Omega + 2\pi) = X_d(\Omega)$. This holds even when $x[n]$ does not repeat in time.

**Two evaluations come free** from the analysis sum:

$$
X_d(0) = \sum_n x[n], \qquad X_d(\pi) = \sum_n (-1)^n x[n] ,
$$

the second because $e^{-j\pi n} = (-1)^n$ (L7 pp.8, 12). Use them to check every DTFT you compute.

### A finite sequence

Only the nonzero samples contribute, so the DTFT is a short sum of exponentials (L7 p.12). For $x[n] = \delta[n] + 2\delta[n - 1] - \delta[n - 2]$:

$$
X_d(\Omega) = 1 + 2e^{-j\Omega} - e^{-j2\Omega}, \qquad X_d(0) = 2, \quad X_d(\pi) = 1 - 2 - 1 = -2 .
$$

A sample at $n = n_0$ contributes $x[n_0]e^{-j\Omega n_0}$, so a sample at negative $n$ gives a positive exponent. When the samples are symmetric about $n = 0$, pair $e^{j\Omega k} + e^{-j\Omega k} = 2\cos(\Omega k)$ and the DTFT is real.

### The causal geometric sequence

For $|a| < 1$ (L7 p.12):

$$
a^n u[n] \overset{\text{DTFT}}{\longleftrightarrow} \sum_{n=0}^{\infty}\left(ae^{-j\Omega}\right)^n = \frac{1}{1 - ae^{-j\Omega}} .
$$

The geometric series $\sum_{n\ge0} r^n = 1/(1 - r)$ converges because $|ae^{-j\Omega}| = |a| < 1$. For real $a$, the magnitude is largest where the denominator is smallest:

- $a > 0$: peak $1/(1 - a)$ at $\Omega = 0, \pm2\pi, \dots$ and minimum $1/(1 + a)$ at $\Omega = \pm\pi$ (L7 p.12 shows $a = 1/2$: peak 2, minimum $2/3$). The sequence is smooth, so its content is at low frequency.
- $a < 0$: the samples alternate in sign, and the peak $1/(1 - |a|)$ moves to $\Omega = \pm\pi$.

!!! exam "On the exam"
    Midterm 2 defined a short rectangular sequence with two steps, asked for its DTFT written as a real cosine expression and for its zeros in $[-\pi, \pi)$, then built a new sequence from shifted and reversed copies and asked for its DTFT in terms of the first one, evaluated at one frequency. Count the samples of the step pulse carefully before you write the sum.

**Example 5.** Let $g[n] = u[n + 2] - u[n - 3]$.

(a) Find $G_d(\Omega)$ from the analysis sum and write it as a real expression in cosines.

(b) Check $G_d(0)$ and $G_d(\pi)$, and find every zero of $G_d$ in $[-\pi, \pi)$.

(c) Let $v[n] = g[n - 2] - g[-n - 2]$. Using properties only, write $V_d(\Omega)$ in terms of $G_d$ and simplify.

(d) Evaluate $|V_d(\pi/4)|$ and $\angle V_d(\pi/4)$ in $(-\pi, \pi]$, and check $V_d(0)$.

??? success "Solution"
    (a) The first step turns on at $n = -2$ and the second turns off at $n = 3$, so $g[n] = 1$ for $n = -2, \dots, 2$: five samples. Pair the symmetric terms:

    $$
    G_d(\Omega) = \sum_{n=-2}^{2} e^{-j\Omega n} = 1 + \left(e^{j\Omega} + e^{-j\Omega}\right) + \left(e^{j2\Omega} + e^{-j2\Omega}\right) = 1 + 2\cos\Omega + 2\cos 2\Omega .
    $$

    (b) $G_d(0) = 5$, the number of samples. ✓ $G_d(\pi) = 1 - 2 + 2 = 1$, and $\sum(-1)^n g[n] = 1 - 1 + 1 - 1 + 1 = 1$. ✓

    Zeros: with $c = \cos\Omega$ and $\cos 2\Omega = 2c^2 - 1$, the condition $G_d = 0$ becomes $4c^2 + 2c - 1 = 0$, so $c = \dfrac{-1 \pm \sqrt5}{4}$, that is $c \approx 0.309$ or $c \approx -0.809$. These are $\cos(2\pi/5)$ and $\cos(4\pi/5)$, so the zeros are

    $$
    \Omega = \pm\frac{2\pi}{5}, \ \pm\frac{4\pi}{5} .
    $$

    A direct sum $\sum_{n=-2}^{2}e^{-j\Omega n}$ at these four frequencies gives 0 to machine precision. ✓

    (c) First term: a delay by 2 gives $e^{-j2\Omega}G_d(\Omega)$. Second term: $g[-n - 2] = r[-n]$ with $r[n] = g[n - 2]$. Since $r \leftrightarrow e^{-j2\Omega}G_d(\Omega)$, reversal gives $r[-n] \leftrightarrow e^{j2\Omega}G_d(-\Omega)$. $G_d$ is even (it is a sum of cosines), so $G_d(-\Omega) = G_d(\Omega)$ and

    $$
    V_d(\Omega) = \left(e^{-j2\Omega} - e^{j2\Omega}\right)G_d(\Omega) = -2j\sin(2\Omega)\,\left(1 + 2\cos\Omega + 2\cos 2\Omega\right) .
    $$

    (d) $\sin(\pi/2) = 1$ and $G_d(\pi/4) = 1 + \sqrt2 + 0$, so $V_d(\pi/4) = -2j(1 + \sqrt2)$: magnitude $2 + 2\sqrt2 \approx 4.828$, phase $-\pi/2$.

    Check: $v[n] = -1$ for $n = -4, \dots, -1$ and $+1$ for $n = 1, \dots, 4$, so $\sum v = 0 = V_d(0)$. ✓ $v$ is real and odd, so $V_d$ is purely imaginary. ✓ The direct sum over those eight samples at $\Omega = \pi/4$ also gives $-4.828j$.

**Example 6.** Let $x[n] = (-0.6)^n u[n]$.

(a) Find $X_d(\Omega)$ and say why the sum converges.

(b) Find the largest and smallest values of $|X_d(\Omega)|$ and where they occur.

(c) Evaluate $|X_d(\pi/2)|$ and $\angle X_d(\pi/2)$ in $(-\pi, \pi]$.

(d) Let $w[n] = x[-n]$. Find $W_d(\Omega)$ and $W_d(\pi/2)$ without a new sum.

(e) Let $h[n] = (-0.6)^n u[n - 1]$. Find $H_d(\Omega)$ two ways, and check $H_d(0)$.

??? success "Solution"
    (a) With $a = -0.6$:

    $$
    X_d(\Omega) = \sum_{n=0}^{\infty}\left(-0.6\,e^{-j\Omega}\right)^n = \frac{1}{1 + 0.6e^{-j\Omega}} .
    $$

    The ratio has magnitude $0.6 < 1$, so the geometric series converges.

    (b) $|1 + 0.6e^{-j\Omega}|^2 = (1 + 0.6\cos\Omega)^2 + (0.6\sin\Omega)^2 = 1.36 + 1.2\cos\Omega$, so

    $$
    |X_d(\Omega)| = \frac{1}{\sqrt{1.36 + 1.2\cos\Omega}} .
    $$

    Largest at $\cos\Omega = -1$, that is $\Omega = \pm\pi$: $1/\sqrt{0.16} = 2.5$. Smallest at $\Omega = 0$: $1/\sqrt{2.56} = 0.625$. Both repeat every $2\pi$. Check: $X_d(0) = \sum(-0.6)^n = 1/1.6 = 0.625$ and $X_d(\pi) = \sum(0.6)^n = 1/0.4 = 2.5$. ✓

    (c) $X_d(\pi/2) = \dfrac{1}{1 + 0.6(-j)} = \dfrac{1}{1 - 0.6j}$. Magnitude $1/\sqrt{1.36} \approx 0.857$; phase $0 - \angle(1 - 0.6j) = \tan^{-1}(0.6) \approx 0.540$ rad.

    (d) Reversal: $W_d(\Omega) = X_d(-\Omega) = \dfrac{1}{1 + 0.6e^{j\Omega}}$. So $W_d(\pi/2) = X_d(-\pi/2) = 1/(1 + 0.6j)$: magnitude $0.857$, phase $-0.540$ rad. Same magnitude, opposite phase, as expected for a real sequence reversed.

    (e) Route 1: $h$ is $x$ without its $n = 0$ sample, so $h[n] = x[n] - \delta[n]$ and $H_d = X_d - 1$. Route 2: $h[n] = -0.6\,(-0.6)^{n - 1}u[n - 1] = -0.6\,x[n - 1]$, so $H_d = -0.6e^{-j\Omega}X_d$. Both give

    $$
    H_d(\Omega) = \frac{-0.6e^{-j\Omega}}{1 + 0.6e^{-j\Omega}} .
    $$

    $H_d(0) = -0.6/1.6 = -0.375$, and $\sum_{n\ge1}(-0.6)^n = -0.6 + 0.36 - 0.216 + \dots = -0.375$. ✓ Direct sums of 400 terms match (a) and (e) at $\Omega = 0, 1, \pi/2, \pi$.

![Magnitude of 1 over 1 plus 0.6 e to the minus j Omega for Omega from -2 pi to 2 pi: peaks of 2.5 at plus and minus pi, minima of 0.625 at 0 and plus and minus 2 pi, with the interval from -pi to pi shaded as one period](img/s06-dtft-mag.svg)
*Example 6. The sequence never repeats in time, but $|X_d(\Omega)|$ repeats every $2\pi$. Alternating signs put the peak at $\Omega = \pi$, the highest discrete-time frequency.*

## DTFT properties

Assume $x[n] \overset{\text{DTFT}}{\longleftrightarrow} X_d(\Omega)$ and $h[n] \overset{\text{DTFT}}{\longleftrightarrow} H_d(\Omega)$ (L7 p.13).

| Property | Sequence | DTFT |
|---|---|---|
| Linearity | $Ax[n] + Ch[n]$ | $AX_d(\Omega) + CH_d(\Omega)$ |
| Shift, integer $n_0$ | $x[n - n_0]$ | $e^{-j\Omega n_0}X_d(\Omega)$ |
| Reversal | $x[-n]$ | $X_d(-\Omega)$ |
| Convolution | $(x * h)[n]$ | $X_d(\Omega)H_d(\Omega)$ |
| Multiplication | $x[n]h[n]$ | $\dfrac{1}{2\pi}\displaystyle\int_{-\pi}^{\pi}X_d(\theta)H_d(\Omega - \theta)\,d\theta$ |

- **Shift.** A delay ($n_0 > 0$) multiplies by $e^{-j\Omega n_0}$, an advance by $e^{+j\Omega |n_0|}$. The magnitude is unchanged; only the phase moves. In particular $\delta[n - n_0] \leftrightarrow e^{-j\Omega n_0}$.
- **Shift and reverse together.** For $x[c - n]$, reverse first and then shift, or name the shifted sequence and reverse it, as in Example 5. Either way, $x[c - n] \leftrightarrow e^{-j\Omega c}X_d(-\Omega)$ (derived: substitute $m = c - n$ in the analysis sum).
- **Convolution → product.** This is why the polynomial method works: $X_d$ and $H_d$ are polynomials in $e^{-j\Omega}$ for finite sequences, and multiplying polynomials convolves their coefficient lists (L7 p.13).
- **Multiplication → periodic convolution.** The integral runs over one period only, and $H_d(\Omega - \theta)$ is read from its periodic repetition. The $1/2\pi$ comes from synthesis, as in continuous time.

!!! offslides "Not on the slides"
    The Midterm 2 formula sheet also lists **modulation**, $e^{j\Omega_0 n}x[n] \overset{\text{DTFT}}{\longleftrightarrow} X_d(\Omega - \Omega_0)$, which Lecture 7 does not state. It follows from the analysis sum: $\sum_n x[n]e^{j\Omega_0 n}e^{-j\Omega n} = X_d(\Omega - \Omega_0)$. With $\Omega_0 = \pi$ it says $(-1)^n x[n] \leftrightarrow X_d(\Omega - \pi)$: alternating the signs moves the spectrum by half a period. For instance $(-0.6)^n u[n] = (-1)^n(0.6)^n u[n]$, and shifting $1/(1 - 0.6e^{-j\Omega})$ by $\pi$ gives $1/(1 + 0.6e^{-j\Omega})$, as in Example 6.

**Standard pairs**

| $x[n]$ | $X_d(\Omega)$ | Source |
|---|---|---|
| $\delta[n]$ | $1$ | analysis sum with one term (derived) |
| $\delta[n - n_0]$ | $e^{-j\Omega n_0}$ | shift property, L7 p.13 |
| $a^n u[n]$, $\lvert a \rvert < 1$ | $\dfrac{1}{1 - ae^{-j\Omega}}$ | L7 p.12 |
| $u[n + K] - u[n - K - 1]$ ($2K + 1$ ones) | $1 + 2\sum_{k=1}^{K}\cos(k\Omega)$ | derived as in Example 5 |

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"tf","q":"Let \\(d[n] = x[2n]\\), and let \\(z[n] = d[n/2]\\) for even \\(n\\) and 0 for odd \\(n\\). If \\(x[n] = 0\\) at every odd \\(n\\), then \\(z[n] = x[n]\\) for all \\(n\\). Decide, and write a one-sentence justification or counterexample before checking.","answer":true,"why":"Decimation by 2 only discards the odd-indexed samples, which are already 0 here, and expansion puts each even sample back at its own index and zeros at odd \\(n\\), so nothing is lost; for a general \\(x\\) the statement fails (derived from the definitions on L7 p.3)."},
  {"type":"tf","q":"The sequence \\((0.5)^n u[n]\\) does not repeat in time, so its DTFT is not periodic in \\(\\Omega\\). Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"Every DTFT satisfies \\(X_d(\\Omega + 2\\pi) = X_d(\\Omega)\\) because \\(e^{-j2\\pi n} = 1\\) at integer \\(n\\); periodicity in frequency has nothing to do with periodicity in time (L7 pp.11–12)."},
  {"type":"num","q":"\\(x[n]\\) has samples \\(3, -1, 2, 4\\) at \\(n = 0, 1, 2, 3\\) and is 0 elsewhere. Find \\(X_d(\\pi)\\).","answer":2,"why":"\\(e^{-j\\pi n} = (-1)^n\\), so \\(X_d(\\pi) = \\sum (-1)^n x[n] = 3 + 1 + 2 - 4 = 2\\) (L7 pp.8, 12)."},
  {"type":"num","q":"How many samples long is the fundamental period of \\(x[n] = \\cos(4\\pi n/9) + \\sin(\\pi n/6)\\)?","answer":36,"rtol":0,"atol":0.5,"why":"\\(\\Omega/2\\pi = 2/9\\) gives \\(N_1 = 9\\) and \\(\\Omega/2\\pi = 1/12\\) gives \\(N_2 = 12\\); the sum repeats after \\(\\mathrm{lcm}(9, 12) = 36\\) samples, and no smaller \\(N\\) works (L7 pp.9–10)."},
  {"type":"num","q":"Find the energy \\(E_x\\) of \\(x[n] = (-0.5)^n u[n]\\).","answer":1.3333333333333333,"why":"\\(|x[n]|^2 = 0.25^n\\) for \\(n \\ge 0\\), a geometric series: \\(E_x = 1/(1 - 0.25) = 4/3\\) (L7 pp.1, 12)."},
  {"type":"mcq","q":"Which sequence is identical to \\(e^{j(5\\pi/3)n}\\) at every integer \\(n\\)?","options":["\\(e^{j(\\pi/3)n}\\)","\\(e^{-j(\\pi/3)n}\\)","\\(e^{j(2\\pi/3)n}\\)","None: \\(5\\pi/3\\) rad/sample oscillates faster than any frequency in \\([-\\pi, \\pi)\\)"],"answer":1,"why":"Labels repeat every \\(2\\pi\\): \\(5\\pi/3 - 2\\pi = -\\pi/3\\), so the sequence is \\(e^{-j(\\pi/3)n}\\); dropping the sign would be right for a cosine but not for a complex exponential (L7 p.8)."},
  {"type":"num","q":"\\(x[n] = \\delta[n] - 2\\delta[n-1] + 3\\delta[n-2]\\) and \\(h[n] = 2\\delta[n+1] + \\delta[n]\\). Find \\(y[1]\\) for \\(y = x * h\\).","answer":4,"why":"\\(y[1] = x[0]h[1] + x[1]h[0] + x[2]h[-1] = 1(0) + (-2)(1) + 3(2) = 4\\); the full output is \\(2, -3, 4, 3\\) at \\(n = -1, \\dots, 2\\) (L7 p.4)."},
  {"type":"open","q":"Explain why the DTFT of any sequence is \\(2\\pi\\)-periodic in \\(\\Omega\\), while \\(e^{j\\Omega n}\\) is periodic in \\(n\\) only for some \\(\\Omega\\). Give one frequency for which the exponential is not periodic in time.","model":"Replacing \\(\\Omega\\) by \\(\\Omega + 2\\pi\\) multiplies each term of the analysis sum by \\(e^{-j2\\pi n} = 1\\) at integer \\(n\\), so \\(X_d(\\Omega + 2\\pi) = X_d(\\Omega)\\) for every sequence. Periodicity in time asks for an integer \\(N\\) with \\(e^{j\\Omega N} = 1\\), i.e. \\(\\Omega N = 2\\pi k\\), which needs \\(\\Omega/2\\pi\\) rational. For \\(\\Omega = 1\\) rad/sample the ratio \\(1/2\\pi\\) is irrational, so \\(e^{jn}\\) never repeats (L7 pp.9–11)."},
  {"type":"open","q":"Explain how multiplying two DTFTs checks a discrete-time convolution of two short sequences.","model":"For finite sequences, \\(X_d\\) and \\(H_d\\) are polynomials in \\(e^{-j\\Omega}\\) whose coefficients are the samples. Convolution in time is multiplication of DTFTs, so the coefficient of \\(e^{-j\\Omega n}\\) in \\(X_dH_d\\) is \\(y[n]\\). Expanding the product and reading the coefficients must reproduce the convolution; at \\(\\Omega = 0\\) this also says that the sum of \\(y\\) equals the product of the sums (L7 p.13)."}
]
</script>
