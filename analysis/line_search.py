#!/usr/bin/env python3
"""The statistic of the plan for candidate B (C-0007), checked on synthetic data only. Standard library only.

    python analysis/line_search.py        print the synthetic checks the plan relies on

The model: the probability of a given outcome is p(t) = p0 [1 + eps cos(2 pi f t + delta)]. For a record of N
outcomes x_i in {0, 1} taken at regular times t_i = i dt, with p0 = 1/2, the statistic at the Fourier frequency
f_j = j / (N dt) is T_j = 4 |X_j|^2 / N, where X_j is the discrete Fourier transform of x_i - mean(x). Under the
null (eps = 0) T_j is exponential with mean 1. At a signal at a Fourier frequency, E[T] = 1 + N eps^2 / 4.

Nothing here reads a data set. The plan that uses it is analysis/plans/plan-b-v1.md.
"""

import cmath
import math
import random
import sys

SEED = 20261209


def fft(a):
    """Iterative radix-2 FFT of a list of complex numbers; the length is a power of two."""
    n = len(a)
    if n & (n - 1):
        raise ValueError("the length must be a power of two")
    a = list(a)
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            a[i], a[j] = a[j], a[i]
    length = 2
    while length <= n:
        w = cmath.exp(-2j * math.pi / length)
        for start in range(0, n, length):
            wk = 1
            for k in range(length // 2):
                u, v = a[start + k], a[start + k + length // 2] * wk
                a[start + k], a[start + k + length // 2] = u + v, u - v
                wk *= w
        length <<= 1
    return a


def power(x):
    """T_j for j = 1 .. N/2 - 1, of a series of 0/1 outcomes taken at regular times."""
    n = len(x)
    mean = sum(x) / n
    spectrum = fft([complex(v - mean) for v in x])
    return [4 * abs(spectrum[j]) ** 2 / n for j in range(1, n // 2)]


def amplitude_and_phase(x, j):
    """eps-hat and delta-hat at the Fourier bin j (1-based as in power()): C = (2/N) Re X, S = -(2/N) Im X,
    p0 eps = sqrt(C^2 + S^2) with p0 = 1/2, so eps = 2 sqrt(C^2 + S^2)."""
    n = len(x)
    mean = sum(x) / n
    spectrum = fft([complex(v - mean) for v in x])
    c, s = 2 * spectrum[j].real / n, -2 * spectrum[j].imag / n
    return 2 * math.hypot(c, s), math.atan2(-s, c)


def draw(rng, n, eps=0.0, j=None, delta=0.0, p0=0.5):
    """n outcomes with p(t) = p0 [1 + eps cos(2 pi f_j t + delta)], t = i/n, so that f_j = j cycles per record."""
    if eps == 0.0 or j is None:
        return [1 if rng.random() < p0 else 0 for _ in range(n)]
    return [1 if rng.random() < p0 * (1 + eps * math.cos(2 * math.pi * j * i / n + delta)) else 0 for i in range(n)]


def global_p(t_max, trials):
    """The probability that the largest of `trials` independent exponential statistics is at least t_max."""
    return -math.expm1(trials * math.log1p(-math.exp(-t_max))) if t_max < 700 else 0.0


def threshold(p_global, trials):
    """The value of T above which the global false-alarm probability over `trials` bins is p_global."""
    return -math.log(-math.expm1(math.log1p(-p_global) / trials))


def band_statistic(t, width):
    """The mean of `width` neighbouring bins: under the null a Gamma(width, 1/width) variable, with mean 1."""
    return [sum(t[i:i + width]) / width for i in range(0, len(t) - width + 1, width)]


def upper_limit(t_obs, n, rng, draws=20000, level=0.95):
    """eps_95 for a line at a known Fourier bin: the amplitude at which a signal of random phase gives a statistic
    at least t_obs with probability `level`. The statistic is built from the two Gaussian components, C and S,
    which have variance 1/(2N) each under the null (the central limit form, checked against draw() in the tests)."""
    sd = 1 / math.sqrt(2 * n)

    def hit(eps):
        a = eps / 2
        count = 0
        for _ in range(draws):
            d = rng.random() * 2 * math.pi
            c, s = rng.gauss(a * math.cos(d), sd), rng.gauss(a * math.sin(d), sd)
            if n * (c * c + s * s) >= t_obs:
                count += 1
        return count / draws

    lo, hi = 0.0, 2.0
    for _ in range(30):
        mid = (lo + hi) / 2
        if hit(mid) < level:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def report():
    rng = random.Random(SEED)
    n = 2 ** 14
    t = power(draw(rng, n))
    m = len(t)
    lines = ["null, N = %d outcomes, %d bins: mean T = %.4f (expected 1), fraction above 3 = %.5f (expected %.5f)"
             % (n, m, sum(t) / m, sum(1 for v in t if v > 3) / m, math.exp(-3))]
    x = draw(rng, n, eps=0.1, j=1000, delta=0.7)
    t = power(x)
    peak = max(range(m), key=t.__getitem__) + 1
    eps_hat, delta_hat = amplitude_and_phase(x, peak)
    lines.append("injected eps = 0.1 at bin 1000: peak at bin %d, T = %.1f (expected about %.1f), global p = %.2e, "
                 "eps-hat = %.3f, delta-hat = %.2f (injected 0.7)" % (peak, t[peak - 1], 1 + n * 0.1 ** 2 / 4,
                                                                     global_p(t[peak - 1], m), eps_hat, delta_hat))
    lines.append("threshold for global p = 0.001 over %d bins: T = %.2f" % (m, threshold(0.001, m)))
    lines.append("upper limit eps_95 for a line with T_obs = 1 at N = %d: %.4f" % (n, upper_limit(1.0, n, rng, draws=4000)))
    return "\n".join(lines)


if __name__ == "__main__":
    print(report())
    sys.exit(0)
