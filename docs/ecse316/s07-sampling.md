# S7. Sampling, aliasing and reconstruction

*Lecture 7, Discrete-time signals and sampling, pp. 14–19*

Sampling turns a continuous-time signal $x(t)$ into a sequence $x[n] = x(nT_s)$. In frequency it makes periodic copies of $X(\omega)$; if the copies do not overlap, an ideal low-pass filter recovers $x(t)$ exactly, and if they do, different signals give the same samples. This page uses the Fourier transform of [S5](s05-fourier-transform.md) and the discrete-time frequencies of [S6](s06-dt-dtft.md). Midterm 2 spent three parts of a question on it.

## Concept map

How this section's ideas connect, with an example for each. Click a concept, then **Explain**, for its example and lecture references; the example cards sit under the map. [Open full screen](maps/s07-concepts.html){target="_blank"}

<iframe class="concept-map" src="../maps/s07-concepts.html" title="S7 concept map" loading="lazy"></iframe>

## Sampling as multiplication by an impulse train

Uniform sampling keeps the values at times $nT_s$, where $T_s > 0$ is the **sampling interval** (L7 p.14):

$$
x[n] = x(nT_s), \qquad f_s = \frac{1}{T_s} \ \text{samples/s}, \qquad \omega_s = 2\pi f_s = \frac{2\pi}{T_s} \ \text{rad/s} .
$$

To use the continuous-time transform, model the sampler as multiplication by a periodic **impulse train**:

$$
p(t) = \sum_{n=-\infty}^{\infty}\delta(t - nT_s), \qquad \tilde{x}(t) = x(t)\,p(t) = \sum_{n=-\infty}^{\infty} x[n]\,\delta(t - nT_s) .
$$

The second form uses $x(t)\delta(t - nT_s) = x(nT_s)\delta(t - nT_s)$ ([S2](s02-operations-impulse.md)). The impulse **weights** (areas) are the sample values. Keep three objects apart:

| Object | What it is |
|---|---|
| $x(t)$ | the continuous-time signal |
| $\tilde{x}(t)$ | a continuous-time train of impulses, weights $x[n]$ |
| $x[n]$ | a sequence indexed by integers |

Sampling does not round the values; quantization is a separate step (L7 p.14).

## Why sampling repeats the spectrum

$p(t)$ is periodic with period $T_s$. Only the impulse at $t = 0$ lies in $(-T_s/2, T_s/2)$, so every Fourier-series coefficient is $d_k = 1/T_s$ (L7 p.15). Each term $\frac{1}{T_s}e^{jk\omega_s t}$ transforms to $\frac{2\pi}{T_s}\delta(\omega - k\omega_s)$ ([S5](s05-fourier-transform.md)), so

$$
P(\omega) = \frac{2\pi}{T_s}\sum_{k=-\infty}^{\infty}\delta(\omega - k\omega_s) .
$$

An impulse train in time has an impulse-train spectrum; closer samples in time mean wider spacing $\omega_s$ in frequency. Sampling is a product in time, so it is a convolution in frequency, with the $1/2\pi$ of the multiplication property (L7 p.15):

$$
\tilde{X}(\omega) = \frac{1}{2\pi}(X * P)(\omega) = \frac{1}{T_s}\sum_{k=-\infty}^{\infty} X(\omega - k\omega_s) .
$$

**Sampling makes copies of $X(\omega)$ centred at every multiple of $\omega_s$, each scaled by $1/T_s$; where copies overlap, they add.**

For a sinusoid this is a list of impulses. $A\cos(\omega_0 t)$ has impulses of weight $A\pi$ at $\pm\omega_0$, so $\tilde{X}$ has impulses of weight $A\pi/T_s$ at $\pm\omega_0 + k\omega_s$ for every integer $k$.

**Link to the DTFT** (L7 p.15). Transforming the weighted impulses directly gives

$$
\tilde{X}(\omega) = \sum_{n} x[n]\,e^{-j\omega nT_s} = X_d(\omega T_s), \qquad \Omega = \omega T_s .
$$

A continuous frequency $\omega$ (rad/s) becomes $\Omega = \omega T_s = 2\pi f/f_s$ (rad/sample). One period $\omega_s$ on the $\omega$ axis is one period $2\pi$ on the $\Omega$ axis, and $\omega = \omega_s/2$ maps to $\Omega = \pi$.

## When do the copies overlap?

Let $x(t)$ be **bandlimited**: $X(\omega) = 0$ for $|\omega| > B$, with $B$ in rad/s (L7 p.16). The central copy ends at $B$ and the next one starts at $\omega_s - B$. There is a gap between them when

$$
B < \omega_s - B \iff \omega_s > 2B .
$$

- $\omega_s > 2B$: separated copies. A low-pass filter can isolate the central copy and $x(t)$ is recoverable.
- $\omega_s = 2B$: copies touch at their edges. For a spectrum that is zero at the edge, like a triangle, recovery still works (L7 p.16). A sinusoid at exactly $B$ can fail: $\sin(Bt)$ sampled at $\omega_s = 2B$, so $T_s = \pi/B$, gives $\sin(\pi n) = 0$ for every $n$, the same samples as the zero signal (derived). This is why the guarantee on L7 p.19 asks for a rate strictly above the Nyquist rate.
- $\omega_s < 2B$: copies overlap and add. Content from different original frequencies lands at the same place. This is **aliasing**, and the samples no longer determine $x(t)$.

![Three rows of triangular spectra. Top: copies at multiples of omega_s with a gap between the central copy, which ends at B, and the next. Middle: copies touching at their corners. Bottom: copies overlapping, with their sum drawn in orange as a raised, flattened curve](img/s07-three-cases.svg)
*The three cases for a triangular $X(\omega)$ of half-width $B$, drawn as $T_s\tilde{X}(\omega)$ so each copy has peak 1. Only the top two can be undone by a filter.*

### Nyquist rate and Nyquist frequency

The two names sound alike and mean different things (L7 p.19):

| Term | Depends on | Value |
|---|---|---|
| **Nyquist rate** | the signal's bandlimit $B$ | $2B$ rad/s, or $B/\pi$ samples/s; with $f_B = B/2\pi$ Hz, it is $2f_B$ |
| **Nyquist frequency** | the chosen sampler | $\omega_s/2$ rad/s, or $f_s/2$ Hz |

- The Nyquist rate is a property of $x(t)$: the threshold the sampling rate must beat. The guarantee uses a rate **strictly above** it (L7 p.19).
- The Nyquist frequency is a property of the sampler: the highest frequency it can represent without folding. It maps to $\Omega = \pi$.
- **Units.** Highest frequency $f_B$ in Hz → Nyquist rate $2f_B$ samples/s. In rad/s: $2B$. Converting between them: $2B / 2\pi = B/\pi = 2f_B$.

!!! exam "On the exam"
    Midterm 2 gave a sum of two cosines in seconds and a sampling rate, and wanted the top frequency in Hz and the signal's Nyquist rate in samples/s (the threshold the sampling rate must exceed). Read the angular frequencies off the cosines, divide by $2\pi$, and double the largest.

    The same question then sampled the signal below its Nyquist rate and asked for the samples as one discrete-time cosine, with the frequency-reduction step written out; then for a sketch of the impulse-sampled spectrum over one band, marking each impulse's frequency and weight; and finally for the output of an ideal low-pass filter. Each copy of a cosine impulse has weight $A\pi/T_s$; copies that land on the same frequency add.

    Midterm 2 wrote the impulse-sampled signal as $x_s(t)$ with spectrum $X_s(\omega)$: the same objects as $\tilde{x}(t)$ and $\tilde{X}(\omega)$ on this page.

**Example 1.** Let $x(t) = 3\cos(20\pi t) + 2\cos(70\pi t)$, with $t$ in seconds, sampled at $f_s = 50$ samples/s to give $x[n] = x(nT_s)$.

(a) Give the highest frequency in $x(t)$ in Hz and rad/s, its Nyquist rate in rad/s and samples/s, and the Nyquist frequency of this sampler in Hz and rad/s. Will the samples alias?

(b) Express $x[n]$ as two discrete-time cosines whose frequencies lie in $[0, \pi]$. Show the step that moves the second frequency.

(c) Model the sampler as $\tilde{x}(t) = x(t)p(t)$. List every impulse of $\tilde{X}(\omega)$ with $|\omega| < 100\pi$: its frequency and its weight.

(d) $\tilde{x}(t)$ passes through an ideal low-pass filter with gain $1/50$ for $|\omega| < 50\pi$ and 0 for $|\omega| > 50\pi$. Find the output $y(t)$. Is it $x(t)$?

(e) Repeat (b) and (d) for $f_s = 80$ samples/s, with filter gain $1/80$ and cutoff $80\pi$ rad/s.

(f) Now sample at $f_s = 25$ samples/s. Write $x[n]$ as two discrete-time cosines and then as one cosine with frequency in $[0, \pi]$. List the impulses of $\tilde{X}(\omega)$ with $|\omega| < 100\pi$, and find the output of an ideal low-pass filter with gain $1/25$ and cutoff $25\pi$ rad/s.

??? success "Solution"
    (a) The tones are at $20\pi$ rad/s (10 Hz) and $70\pi$ rad/s (35 Hz). Highest: $f_B = 35$ Hz, $B = 70\pi$ rad/s.

    - Nyquist rate: $2B = 140\pi$ rad/s, or $B/\pi = 70$ samples/s.
    - Nyquist frequency of the sampler: $f_s/2 = 25$ Hz, or $\omega_s/2 = 50\pi$ rad/s.

    $f_s = 50 < 70$ samples/s, so the 35 Hz tone, above the 25 Hz Nyquist frequency, will alias.

    (b) $T_s = 1/50$ s, so $\Omega = \omega T_s$:

    $$
    x[n] = 3\cos\!\left(\frac{20\pi n}{50}\right) + 2\cos\!\left(\frac{70\pi n}{50}\right) = 3\cos\!\left(\frac{2\pi n}{5}\right) + 2\cos\!\left(\frac{7\pi n}{5}\right) .
    $$

    $7\pi/5 > \pi$, so subtract $2\pi$: $\frac{7\pi}{5}n = 2\pi n - \frac{3\pi}{5}n$, and $\cos(2\pi n - \theta) = \cos\theta$ at integer $n$ (L7 p.8). Hence

    $$
    x[n] = 3\cos\!\left(\frac{2\pi n}{5}\right) + 2\cos\!\left(\frac{3\pi n}{5}\right) .
    $$

    In hertz: $3\pi/5$ rad/sample corresponds to $\frac{3\pi/5}{2\pi} \cdot 50 = 15$ Hz, which is $50 - 35$.

    (c) $X(\omega) = 3\pi[\delta(\omega - 20\pi) + \delta(\omega + 20\pi)] + 2\pi[\delta(\omega - 70\pi) + \delta(\omega + 70\pi)]$. With $\omega_s = 100\pi$ rad/s and $1/T_s = 50$, each impulse of $X$ appears at its own frequency plus every multiple of $100\pi$, with 50 times its weight:

    | Frequency (rad/s) | Comes from | Weight |
    |---|---|---|
    | $\pm20\pi$ | $\pm20\pi$, $k = 0$ | $50 \cdot 3\pi = 150\pi$ |
    | $\pm30\pi$ | $\mp70\pi$ moved by $\pm100\pi$ | $50 \cdot 2\pi = 100\pi$ |
    | $\pm70\pi$ | $\pm70\pi$, $k = 0$ | $100\pi$ |
    | $\pm80\pi$ | $\mp20\pi$ moved by $\pm100\pi$ | $150\pi$ |

    No other shift lands inside $|\omega| < 100\pi$; the next ones are at $\pm120\pi$ and $\pm130\pi$.

    (d) The filter keeps $|\omega| < 50\pi$: the impulses at $\pm20\pi$ and $\pm30\pi$, each multiplied by $1/50$. That leaves $3\pi$ at $\pm20\pi$ and $2\pi$ at $\pm30\pi$, which is the transform of

    $$
    y(t) = 3\cos(20\pi t) + 2\cos(30\pi t) \ne x(t) .
    $$

    The 35 Hz tone comes out at 15 Hz. Check: this $y(t)$ has the same samples as $x(t)$, by (b). A sinc interpolation of 40,000 samples evaluated at $t = 0.013$, $0.031$ and $0.27$ s matches $y(t)$, not $x(t)$.

    (e) Now $T_s = 1/80$ s, so $\Omega = 20\pi/80 = \pi/4$ and $70\pi/80 = 7\pi/8$, both already in $[0, \pi]$: $x[n] = 3\cos(\pi n/4) + 2\cos(7\pi n/8)$. $\omega_s = 160\pi$; the nearest copies of the tones are at $\pm(160\pi - 70\pi) = \pm90\pi$ and beyond, outside the cutoff $80\pi$. The filter keeps $\pm20\pi$ and $\pm70\pi$ with weights $80 \cdot 3\pi / 80 = 3\pi$ and $2\pi$, so $y(t) = x(t)$. This works because $80 > 70$ samples/s.

    (f) $T_s = 1/25$ s, so

    $$
    x[n] = 3\cos\!\left(\frac{20\pi n}{25}\right) + 2\cos\!\left(\frac{70\pi n}{25}\right) = 3\cos\!\left(\frac{4\pi n}{5}\right) + 2\cos\!\left(\frac{14\pi n}{5}\right) .
    $$

    $14\pi/5 > \pi$, so subtract $2\pi$: $\frac{14\pi}{5}n = 2\pi n + \frac{4\pi}{5}n$, and adding $2\pi n$ changes no sample (L7 p.8). Both terms now have the same frequency, so they combine:

    $$
    x[n] = 3\cos\!\left(\frac{4\pi n}{5}\right) + 2\cos\!\left(\frac{4\pi n}{5}\right) = 5\cos\!\left(\frac{4\pi n}{5}\right) .
    $$

    In hertz: 35 Hz is $10 + 25$ Hz, so at 25 samples/s it gives the same samples as 10 Hz.

    $\omega_s = 50\pi$ rad/s and $1/T_s = 25$, so each tone's copies sit at its frequency plus multiples of $50\pi$, with 25 times its weight: $25 \cdot 3\pi = 75\pi$ for the $20\pi$ tone and $25 \cdot 2\pi = 50\pi$ for the $70\pi$ tone. This time the copies **coincide**, and coincident impulses add:

    | Frequency (rad/s) | Copies that land there | Weight |
    |---|---|---|
    | $\pm20\pi$ | $\pm20\pi$ ($k = 0$) and $\pm70\pi$ moved by $\mp50\pi$ | $75\pi + 50\pi = 125\pi$ |
    | $\pm30\pi$ | $\mp20\pi$ moved by $\pm50\pi$ and $\mp70\pi$ moved by $\pm100\pi$ | $125\pi$ |
    | $\pm70\pi$ | $\pm20\pi$ moved by $\pm50\pi$ and $\pm70\pi$ ($k = 0$) | $125\pi$ |
    | $\pm80\pi$ | $\mp20\pi$ moved by $\pm100\pi$ and $\mp70\pi$ moved by $\pm150\pi$ | $125\pi$ |

    Every impulse has weight $125\pi = 25 \cdot 5\pi$, which is the sampled spectrum of $5\cos(20\pi t)$. The filter keeps only $\pm20\pi$, each scaled by $1/25$ to $5\pi$, so

    $$
    y(t) = 5\cos(20\pi t) \ne x(t) .
    $$

    The 35 Hz tone lands on top of the 10 Hz tone and the two amplitudes add. Check: summing the shifted copies for $k = -10, \dots, 10$ in Python gives weight $125\pi$ at each of the eight frequencies; the samples of $x(t)$ equal $5\cos(4\pi n/5)$ for $n = -200, \dots, 199$; and sinc interpolation of 40,001 samples at $t = 0.013$, $0.031$ and $0.27$ s matches $5\cos(20\pi t)$ to $10^{-7}$.

![Impulse spectrum on omega from -100 pi to 100 pi: blue arrows of weight 150 pi at plus and minus 20 pi and plus and minus 80 pi, orange arrows of weight 100 pi at plus and minus 30 pi and plus and minus 70 pi, and a dashed box marking the filter passband from -50 pi to 50 pi](img/s07-impulse-spectrum.svg)
*Example 1(c). The 35 Hz tone has copies at $\pm30\pi$ inside the passband, so the filter returns a 15 Hz tone in its place.*

**Example 2.** A signal has $X(\omega) = 1 - |\omega|/(40\pi)$ for $|\omega| < 40\pi$ rad/s and $X(\omega) = 0$ otherwise.

(a) Give $B$ and the Nyquist rate in rad/s and samples/s.

(b) Sample at $f_s = 50$ samples/s. Evaluate $\tilde{X}(0)$ and $\tilde{X}(30\pi)$, state where the gap between copies lies, and give the gain and cutoff of the ideal reconstruction filter. To which $\Omega$ does the band edge map?

(c) Sample at $f_s = 30$ samples/s instead. Evaluate $\tilde{X}(30\pi)$, and the reconstruction filter's output spectrum at $\omega = 25\pi$. Compare with $X(25\pi)$.

(d) What is the smallest sampling rate at which the copies do not overlap?

??? success "Solution"
    (a) $B = 40\pi$ rad/s ($f_B = 20$ Hz). Nyquist rate $2B = 80\pi$ rad/s $= B/\pi = 40$ samples/s.

    (b) $\omega_s = 100\pi$ rad/s and $1/T_s = 50$. At $\omega = 0$ only the central copy is nonzero: $\tilde{X}(0) = 50 \cdot 1 = 50$. At $30\pi$: $X(30\pi) = 0.25$, and the copies centred at $\pm100\pi$ are zero there, so $\tilde{X}(30\pi) = 50 \cdot 0.25 = 12.5$. The central copy ends at $40\pi$ and the next starts at $100\pi - 40\pi = 60\pi$: the gap is $40\pi < |\omega| < 60\pi$. Filter: gain $T_s = 1/50$, cutoff $\pi/T_s = \omega_s/2 = 50\pi$ rad/s, in the middle of the gap. Band edge: $\Omega = 40\pi \cdot \tfrac{1}{50} = 0.8\pi$ rad/sample, inside $(-\pi, \pi)$.

    (c) $\omega_s = 60\pi < 80\pi$: aliasing. At $30\pi$ the copy centred at $60\pi$ contributes $X(30\pi - 60\pi) = X(-30\pi) = 0.25$, so

    $$
    \tilde{X}(30\pi) = 30\left[X(30\pi) + X(-30\pi)\right] = 30(0.25 + 0.25) = 15 ,
    $$

    twice what the central copy alone gives. The filter has gain $1/30$ and cutoff $30\pi$. At $25\pi$ its output is $X(25\pi) + X(25\pi - 60\pi) = 0.375 + 0.125 = 0.5$, but $X(25\pi) = 0.375$. The output is not $X$: the high-frequency end of the neighbouring copy folded in.

    (d) Copies stop overlapping when $\omega_s \ge 2B = 80\pi$, i.e. $f_s = 40$ samples/s, where they just touch. Because this triangle is zero at its edge, recovery still works at exactly 40 (L7 p.16); the general guarantee asks for $f_s > 40$ samples/s.

    Check (b): $T_s\tilde{X}(0) = 1 = X(0)$, so the filter output at DC is right. ✓ A numerical sum over the copies $k = -10, \dots, 10$ gives the same values as above for both rates.

## Reconstruction with an ideal low-pass filter

Assume $B < \omega_s/2$. Choose the cutoff halfway between the centres of neighbouring copies (L7 p.17):

$$
H(\omega) = \begin{cases} T_s, & |\omega| < \pi/T_s , \\ 0, & |\omega| > \pi/T_s . \end{cases}
$$

- **Gain $T_s$** cancels the $1/T_s$ from sampling.
- **Cutoff $\pi/T_s = \omega_s/2$**, the Nyquist frequency. Inside the passband only the central copy is present, so $Y(\omega) = H(\omega)\tilde{X}(\omega) = X(\omega)$.
- The value of $H$ exactly at the cutoff does not matter, because there is a gap there.

**The filter in time** (L7 p.17). Invert $H$:

$$
h(t) = \frac{1}{2\pi}\int_{-\pi/T_s}^{\pi/T_s} T_s e^{j\omega t}\,d\omega = \frac{\sin(\pi t/T_s)}{\pi t/T_s} = \operatorname{sinc}\!\left(\frac{\pi t}{T_s}\right) ,
$$

with $h(0) = 1$. Its zeros are at $t = mT_s$, $m \ne 0$: every sampling instant except $t = 0$.

![Top: three triangular spectral copies, the central one in blue, with an orange rectangular filter from minus omega_s over 2 to omega_s over 2 that encloses only the central copy. Bottom: h(t) = sinc(pi t / T_s) with orange dots at the integers, equal to 1 at t = 0 and 0 at every nonzero integer](img/s07-lpf-sinc.svg)
*The ideal reconstruction filter keeps only the central copy. Its impulse response is 1 at $t = 0$ and 0 at every sampling instant except $t = 0$.*

## Sinc interpolation

Filtering $\tilde{x}$ is convolving with $h$, and convolving with $\delta(t - nT_s)$ shifts $h$ there (L7 p.18):

$$
x(t) = \tilde{x}(t) * h(t) = \sum_{n=-\infty}^{\infty} x[n]\,h(t - nT_s) = \sum_{n=-\infty}^{\infty} x[n]\operatorname{sinc}\!\left(\pi\,\frac{t - nT_s}{T_s}\right) .
$$

- Each sample weights a sinc centred at its own sampling time, and the sincs add up to the whole waveform, including between samples.
- **It passes through the samples.** At $t = mT_s$, $h(mT_s - nT_s)$ is 1 for $n = m$ and 0 otherwise, so the sum returns $x[m]$.
- It holds under the bandlimit and sampling assumptions, and it generally needs every sample, past and future.

For example, with $x[0] = 1$, $x[1] = \tfrac12$ and all other samples 0, the interpolant is $\operatorname{sinc}(\pi t/T_s) + \tfrac12\operatorname{sinc}(\pi(t - T_s)/T_s)$ (L7 p.18). Halfway between the two samples, at $t = T_s/2$, each sinc equals $\operatorname{sinc}(\pi/2) = 2/\pi$, so the value is $\tfrac32 \cdot \tfrac{2}{\pi} = 3/\pi \approx 0.955$.

!!! tip "Check yourself"
    L7 p.18 draws the two shifted sincs and their sum. Recompute the sum at $t = -T_s/2$ and $t = 2T_s$ and compare with the picture. (Answers: $5/(3\pi) \approx 0.531$ and 0.)

## Different tones, identical samples

Sampling $e^{j\omega t}$ gives $e^{j\omega T_s n}$. Replacing $\omega$ by $\omega + k\omega_s$ adds $2\pi kn$ to the phase, which changes no sample (L7 p.19). For real cosines, $\pm\omega$ give the same cosine as well. So at sampling rate $f_s$:

$$
f, \quad f + kf_s, \quad -f + kf_s \quad \text{(any integer } k\text{) all give the same cosine samples.}
$$

**Folding rule.** To find the frequency a tone appears at after ideal reconstruction, move it by multiples of $f_s$ into $[-f_s/2, f_s/2]$ and drop the sign (for a sine, the sign flips the amplitude). In discrete time this is the label-repetition rule of [S6](s06-dt-dtft.md#frequency-labels-repeat-every-2pi): reduce $\Omega = 2\pi f/f_s$ into $[-\pi, \pi)$.

For example, at $f_s = 10$ samples/s, 7 Hz and 3 Hz give the same samples: $\cos(2\pi \cdot 7n/10) = \cos(2\pi n - 2\pi \cdot 3n/10) = \cos(2\pi \cdot 3n/10)$. A filter that keeps $|f| < 5$ Hz returns the 3 Hz waveform, and the samples carry no hint that the source was at 7 Hz.

![A solid 3 Hz cosine and a dashed 7 Hz cosine over one second, with black dots at the 11 sampling instants t = 0, 0.1, ..., 1 s, where both curves pass through the same points](img/s07-two-tones.svg)
*At 10 samples/s, a 7 Hz cosine (dashed) and a 3 Hz cosine (solid) pass through the same samples; 7 Hz is $-3$ Hz moved up by $f_s$.*

## Quiz

<script type="application/json" class="quiz">
[
  {"type":"num","q":"\\(x(t) = 2\\cos(60\\pi t) + \\cos(140\\pi t)\\), with \\(t\\) in seconds. Give the Nyquist rate (samples per second).","answer":140,"rtol":0,"atol":0.5,"unit":"samples/s","why":"The highest tone is \\(140\\pi\\) rad/s, i.e. \\(f_B = 70\\) Hz, so the Nyquist rate is \\(2f_B = B/\\pi = 140\\) samples/s (L7 p.19)."},
  {"type":"num","q":"A sampler runs at \\(f_s = 400\\) samples/s. What is its Nyquist frequency in rad/s?","answer":1256.6370614359173,"unit":"rad/s","why":"The Nyquist frequency is half the sampling rate: \\(\\omega_s/2 = \\pi f_s = 400\\pi \\approx 1257\\) rad/s, i.e. 200 Hz; it depends on the sampler, not on the signal (L7 p.19)."},
  {"type":"tf","q":"Sampling a signal at exactly its Nyquist rate always lets an ideal low-pass filter recover it. Decide, and write a one-sentence justification or counterexample before checking.","answer":false,"why":"Counterexample: \\(\\sin(10\\pi t)\\) has Nyquist rate 10 samples/s, and sampling at 10 samples/s gives \\(\\sin(\\pi n) = 0\\) at every \\(n\\), so the output is 0; the guarantee needs a rate strictly above the Nyquist rate (L7 p.19)."},
  {"type":"num","q":"A 70 Hz cosine is sampled at 100 samples/s and reconstructed with an ideal low-pass filter of gain \\(T_s\\) and cutoff \\(\\pi/T_s\\). At what frequency, in Hz, is the output cosine?","answer":30,"unit":"Hz","why":"70 Hz is above the Nyquist frequency of 50 Hz; \\(70 - 100 = -30\\) Hz gives the same cosine samples, so the filter returns a 30 Hz cosine (L7 p.19)."},
  {"type":"num","q":"The samples are \\(x[0] = 2\\), \\(x[1] = 1\\) and \\(x[n] = 0\\) otherwise. Using ideal sinc interpolation, find the reconstructed value at \\(t = T_s/2\\).","answer":1.909859317102744,"why":"\\(x(t) = 2\\,\\mathrm{sinc}(\\pi t/T_s) + \\mathrm{sinc}(\\pi(t - T_s)/T_s)\\); at \\(t = T_s/2\\) both sincs equal \\(\\sin(\\pi/2)/(\\pi/2) = 2/\\pi\\), so the value is \\(3 \\cdot 2/\\pi = 6/\\pi \\approx 1.910\\) (L7 p.18)."},
  {"type":"mcq","q":"A bandlimited \\(x(t)\\) is sampled every \\(T_s\\) seconds with no aliasing. Which ideal low-pass filter turns the impulse train \\(\\tilde{x}(t)\\) back into \\(x(t)\\)?","options":["Gain 1, cutoff \\(\\pi/T_s\\) rad/s","Gain \\(T_s\\), cutoff \\(2\\pi/T_s\\) rad/s","Gain \\(T_s\\), cutoff \\(\\pi/T_s\\) rad/s","Gain \\(1/T_s\\), cutoff \\(\\pi/T_s\\) rad/s"],"answer":2,"why":"Sampling scales each copy by \\(1/T_s\\), so the gain must be \\(T_s\\); the cutoff \\(\\omega_s/2 = \\pi/T_s\\) sits between the central copy and its neighbours, while \\(2\\pi/T_s = \\omega_s\\) would let a neighbouring copy through (L7 p.17)."},
  {"type":"num","q":"A 40 Hz cosine is sampled at 50 samples/s. Write the samples as \\(\\cos(\\Omega_0 n)\\) with \\(\\Omega_0\\) in \\([0, \\pi]\\). Find \\(\\Omega_0\\) in rad/sample.","answer":1.2566370614359172,"unit":"rad/sample","why":"\\(\\Omega = 2\\pi \\cdot 40/50 = 1.6\\pi\\); subtracting \\(2\\pi\\) gives \\(-0.4\\pi\\), and cosine is even, so \\(\\Omega_0 = 0.4\\pi \\approx 1.257\\) rad/sample, which corresponds to 10 Hz (L7 pp.8, 15)."},
  {"type":"open","q":"Explain why the spectrum of the impulse-sampled signal \\(\\tilde{x}(t)\\) consists of copies of \\(X(\\omega)\\) spaced \\(\\omega_s\\) apart and scaled by \\(1/T_s\\), and state the condition on \\(\\omega_s\\) under which the copies do not overlap.","model":"\\(\\tilde{x} = x\\,p\\) with \\(p\\) an impulse train of period \\(T_s\\). Its series coefficients are all \\(1/T_s\\), so \\(P(\\omega) = (2\\pi/T_s)\\sum_k \\delta(\\omega - k\\omega_s)\\). A product in time is \\(1/2\\pi\\) times a convolution in frequency, and convolving with a shifted impulse shifts, so \\(\\tilde{X}(\\omega) = (1/T_s)\\sum_k X(\\omega - k\\omega_s)\\). If \\(X = 0\\) for \\(|\\omega| \\gt B\\), the central copy ends at \\(B\\) and the next begins at \\(\\omega_s - B\\), so there is a gap when \\(\\omega_s \\gt 2B\\) (L7 pp.15–16)."},
  {"type":"open","q":"Explain why ideal sinc interpolation reproduces every sample exactly, whatever the samples are.","model":"The interpolant is \\(\\sum_n x[n]\\,\\mathrm{sinc}(\\pi(t - nT_s)/T_s)\\). At a sampling instant \\(t = mT_s\\), the sinc centred at \\(nT_s\\) has argument \\(\\pi(m - n)\\): it equals 1 when \\(n = m\\) and \\(\\sin(\\pi(m - n))/(\\pi(m - n)) = 0\\) otherwise. So only the \\(n = m\\) term survives and the sum equals \\(x[m]\\) (L7 pp.17–18)."}
]
</script>
