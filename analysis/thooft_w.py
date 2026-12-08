#!/usr/bin/env python3
"""'t Hooft's setting-dependent phase distribution (S-0004, Sec. 3.6.1, Eq. 3.25), checked numerically. Stdlib only.

    python analysis/thooft_w.py

The phase c (a polarisation angle, period pi) has density W(c|a,b) = |sin(4c - 2a - 2b)| / 2 given the settings a, b,
and A = sign cos 2(c-a), B = sign cos 2(c-b). The claim of the source is <AB> = cos 2(a-b) (his Eq. 3.13 is not read
here; the quantum value for polarisation-entangled photons with these angles is cos 2(a-b)). The integral is done on
a grid by the midpoint rule, no random numbers. CHSH is taken at a=0, a'=pi/4, b=pi/8, b'=3pi/8.
"""
import math

N = 200000


def sgn(x):
    return 1.0 if x >= 0 else -1.0


def w(c, a, b):
    return abs(math.sin(4 * c - 2 * a - 2 * b)) / 2


def e(a, b):
    h = math.pi / N
    return sum(w((i + .5) * h, a, b) * sgn(math.cos(2 * ((i + .5) * h - a))) * sgn(math.cos(2 * ((i + .5) * h - b))) * h
               for i in range(N))


def norm(a, b):
    h = math.pi / N
    return sum(w((i + .5) * h, a, b) * h for i in range(N))


def chsh():
    a, a2, b, b2 = 0, math.pi / 4, math.pi / 8, 3 * math.pi / 8
    return e(a, b) - e(a, b2) + e(a2, b) + e(a2, b2)


if __name__ == "__main__":
    print("norm(a=0.3,b=1.1) = %.6f" % norm(.3, 1.1))
    for a, b in ((0, math.pi / 8), (.3, 1.1), (0, math.pi / 4)):
        print("a=%.3f b=%.3f  <AB> = %.5f   cos 2(a-b) = %.5f" % (a, b, e(a, b), math.cos(2 * (a - b))))
    print("CHSH S = %.5f (2 sqrt 2 = %.5f)" % (chsh(), 2 * math.sqrt(2)))
