#!/usr/bin/env python3
"""CHSH value of a phase model: local rules, the quantum value and two escapes (iteration I-0001, question Q-0002).

    python analysis/chsh_phase.py            print the table and write analysis/results/chsh_phase.tsv

The model, fixed in the iteration before any number was computed: each particle has a phase phi; an outcome
is +1 or -1 and is a fixed function of the phase and of the local setting, an angle. The rule is
A(a, phi) = sign cos(phi - a). Standard library only. The seed and the number of pairs are the constants below.
"""

import cmath
import math
import os
import random
import sys

SEED = 20261208
PAIRS = 1_000_000          # pairs per setting pair in the Monte Carlo
GRID = 2_000_000           # points of the exact integral over the phase
PI = math.pi
# a, a', b, b': the usual settings
A0, A1, B0, B1 = 0.0, PI / 2, PI / 4, 3 * PI / 4
SETTINGS = [(A0, B0, +1), (A0, B1, -1), (A1, B0, +1), (A1, B1, +1)]   # S = E(a,b) - E(a,b') + E(a',b) + E(a',b')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results", "chsh_phase.tsv")


def sgn(x):
    """sign cos x, with +1 where cos is 0 (a set of measure zero)."""
    return 1 if math.cos(x) >= 0 else -1


def angle(a, b):
    """The angle between two settings, in [0, pi]."""
    d = abs(a - b) % (2 * PI)
    return 2 * PI - d if d > PI else d


def chsh(e):
    """S from a function e(a, b) -> E."""
    return sum(sign * e(a, b) for a, b, sign in SETTINGS)


# --- the exact values -------------------------------------------------------------------------------------

def e_common_phase(a, b, grid=GRID):
    """E for the standard rule when the pair shares a phase: phi_2 = phi_1 + pi. By integration over phi."""
    total = 0
    for i in range(grid):
        phi = (i + 0.5) * 2 * PI / grid
        total += sgn(phi - a) * sgn(phi + PI - b)
    return total / grid


def e_common_phase_formula(a, b):
    return -1 + 2 * angle(a, b) / PI


def e_independent(a, b):
    """Independent uniform phases: E[A] and E[B] are 0, so E[AB] = 0 (not integrated: it is a product)."""
    return 0.0


def singlet_expectation(a, b):
    """<psi| sigma(a) x sigma(b) |psi> for the singlet, from the state vector. sigma(t) = cos t Z + sin t X."""
    def sigma(t):
        return [[math.cos(t), math.sin(t)], [math.sin(t), -math.cos(t)]]

    def kron(m, n):
        return [[m[i // 2][j // 2] * n[i % 2][j % 2] for j in range(4)] for i in range(4)]

    psi = [0, 1 / math.sqrt(2), -1 / math.sqrt(2), 0]            # (|01> - |10>) / sqrt 2
    op = kron(sigma(a), sigma(b))
    out = [sum(op[i][j] * psi[j] for j in range(4)) for i in range(4)]
    return sum(psi[i] * out[i] for i in range(4))


# --- Monte Carlo ------------------------------------------------------------------------------------------

def mc_local(rng, a, b, n, common=True):
    """Standard rule; a shared phase (common) or two independent ones."""
    s = 0
    for _ in range(n):
        p1 = rng.random() * 2 * PI
        p2 = p1 + PI if common else rng.random() * 2 * PI
        s += sgn(p1 - a) * sgn(p2 - b)
    return s / n


def mc_nonlocal(rng, a, b, n):
    """Escape (i): B depends on the far setting a. With psi = phi - a, A = sign cos psi and
    u = (|psi| mod pi/2) / (pi/2) is uniform and independent of A; B = -A if u < (1 + cos theta)/2, else +A."""
    p = (1 + math.cos(angle(a, b))) / 2
    s = 0
    for _ in range(n):
        phi = rng.random() * 2 * PI
        psi = (phi - a + PI) % (2 * PI) - PI                      # in [-pi, pi)
        out_a = sgn(psi)
        u = (abs(psi) % (PI / 2)) / (PI / 2)
        out_b = -out_a if u < p else out_a
        s += out_a * out_b
    return s / n


def mc_dependent(rng, a, b, n):
    """Escape (ii): phi is drawn from rho(phi | a, b). B(b, phi) = -sign cos(phi - b), A(a, phi) = sign cos(phi - a).
    The product A B is -1 times the product of the two signs; rho puts mass (1 + cos theta)/2 on the arcs where
    the product of the signs is +1, and the rest on the others, uniformly on each."""
    p = (1 + math.cos(angle(a, b))) / 2
    s = 0
    for _ in range(n):
        want = 1 if rng.random() < p else -1
        while True:
            phi = rng.random() * 2 * PI
            if sgn(phi - a) * sgn(phi - b) == want:
                break
        s += sgn(phi - a) * -sgn(phi - b)
    return s / n


# --- the cost of the second escape ------------------------------------------------------------------------

def rho(phi_cell_mid, a, b):
    """The density rho(phi | a, b) of escape (ii) at a point, with respect to dphi."""
    theta = angle(a, b)
    p = (1 + math.cos(theta)) / 2
    plus = 2 * PI * (1 - theta / PI)                               # the measure of the arcs where the signs agree
    minus = 2 * PI * theta / PI
    if sgn(phi_cell_mid - a) * sgn(phi_cell_mid - b) == 1:
        return p / plus if plus > 0 else 0.0
    return (1 - p) / minus if minus > 0 else 0.0


def mutual_information_bits(cells=8):
    """I(phi; (a, b)) in bits, for the four setting pairs chosen uniformly. rho is constant on each of the 8 cells
    of width pi/4 (its breakpoints are multiples of pi/4), so the integral over 8 cells is exact; a finer
    number of cells, a multiple of 8, must give the same value, which the test requires."""
    pairs = [(a, b) for a, b, _ in SETTINGS]
    width = 2 * PI / cells
    mids = [(i + 0.5) * width for i in range(cells)]
    dens = [[rho(m, a, b) for m in mids] for a, b in pairs]
    mean = [sum(d[i] for d in dens) / len(pairs) for i in range(cells)]
    total = 0.0
    for d in dens:
        for i in range(cells):
            if d[i] > 0:
                total += d[i] * width * math.log2(d[i] / mean[i]) / len(pairs)
    return total


# --- the table --------------------------------------------------------------------------------------------

def rows(pairs=PAIRS, grid=GRID):
    out = []
    for name, f in (("local, common phase, exact formula", e_common_phase_formula),
                    ("local, common phase, integral over phi", lambda a, b: e_common_phase(a, b, grid)),
                    ("local, independent phases, exact", e_independent),
                    ("quantum singlet, state vector", singlet_expectation)):
        out.append((name, chsh(f), 0.0))
    for name, f in (("local, common phase, Monte Carlo", lambda r, a, b: mc_local(r, a, b, pairs, True)),
                    ("local, independent phases, Monte Carlo", lambda r, a, b: mc_local(r, a, b, pairs, False)),
                    ("escape (i) non-local, Monte Carlo", lambda r, a, b: mc_nonlocal(r, a, b, pairs)),
                    ("escape (ii) setting-dependent, Monte Carlo", lambda r, a, b: mc_dependent(r, a, b, pairs))):
        rng = random.Random(SEED)
        es = [f(rng, a, b) for a, b, _ in SETTINGS]
        se = math.sqrt(sum((1 - e * e) / pairs for e in es))
        out.append((name, sum(sign * e for (_, _, sign), e in zip(SETTINGS, es)), se))
    return out


def table(pairs=PAIRS, grid=GRID):
    lines = ["case\tS\tstandard_error"]
    lines += ["%s\t%.6f\t%.6f" % row for row in rows(pairs, grid)]
    lines.append("mutual information of escape (ii), bits, four setting pairs uniform\t%.6f\t0" % mutual_information_bits())
    return "\n".join(lines) + "\n"


def main():
    text = table()
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
