"""Exact Python checks of the data and log arithmetic, not an M83 geometry proof."""
from fractions import Fraction as Q
from pathlib import Path
import json
import math
import re
import sys

if not __debug__:
    raise SystemExit("Run without -O")
ROOT = Path(__file__).resolve().parents[1]
SCALE = Q("1.00000073888263036")
SIGNS = ((0, 1), (1, 0))
SPECS = {
    # root subdivision, angular schedule, root count, nodes, leaves, last D, tag
    "base": (8, [320, 640, 960, 1920, 4096, 8192, 16384],
             589824, 9794528, 7493352, 4096, "lattice"),
    "y77": (4, [192, 320, 640, 1472, 4096, 8192, 16384],
            1807, 159975, 120433, 256, "tail"),
    "y7": (4, [320, 640, 1472, 4096, 8192, 16384],
           198, 8662, 6546, 256, "subcells B cut 2131900")}


def table(path, k):
    data = [list(map(int, row.split())) for row in path.read_text().splitlines()]
    assert len(data) == 3*k+2 and data[0] == [k, 17, 1, 4, 1, 100000, 1000000]
    x, y, t = data[1:k+1], data[k+1:2*k+1], data[2*k+1:]
    for f in (x, y, t):
        assert all(len(r) == len(f) for r in f)
        assert f == list(map(list, zip(*f)))
    assert min(map(min, x+y)) >= 0
    assert max(abs(z) for r in t for z in r) <= 3000000
    for i in range(k):
        for j in range(k):
            for a, b in SIGNS:
                assert len({t[i][j], t[i+1][j+1], t[i+a][j+b]}) > 1
    return x, y, t


def at(t, x, y, d):
    k = len(t)-1
    i, j = min(x//d, k-1), min(y//d, k-1)
    u, v = x-i*d, y-j*d
    return ((d-max(u, v))*t[i][j] + min(u, v)*t[i+1][j+1]
            + max(0, v-u)*t[i][j+1] + max(0, u-v)*t[i+1][j])


def changes(name, old, new, factor, count, gain, cut, minimum):
    x, y, t = new
    ox, oy, ot = old
    delta = {}
    for i, row in enumerate(t):
        for j, v in enumerate(row):
            assert v+(factor-1)*2000000 == at(ot, i, j, factor)
    for i in range(len(x)):
        for j in range(len(x)):
            assert x[i][j] == ox[i//factor][j//factor]
            v = y[i][j]-oy[i//factor][j//factor]
            if v:
                delta[i, j] = v
    patch = json.loads((ROOT / "patches" / (name+".json")).read_text())
    assert patch == [[i, j, h] for (i, j), h in sorted(delta.items()) if i <= j]
    assert len(delta) == count and sum(delta.values()) == gain
    assert min(t[i+a][j+b] for i, j in delta for a in range(2) for b in range(2)) == minimum >= cut
    # Count both orientations in every square, then halve by transposition.
    roots = 0
    for i in range(len(x)):
        for j in range(len(x)):
            if max(t[i+a][j+b] for a in range(2) for b in range(2)) <= cut:
                continue
            for u in range(4*i, 4*i+4):
                for v in range(4*j, 4*j+4):
                    m = max(at(t, u, v, 4), at(t, u+1, v+1, 4))
                    for a, b in SIGNS:
                        roots += max(m, at(t, u+a, v+b, 4)) > cut*4
    assert roots == 2*SPECS[name][2]
    print(name, "cells", count, "gain", gain, "min", minimum, "half-roots", roots//2)


def line(field, special):
    k = len(field)
    h = 40 if special else 8
    best = Q(0)
    count = 0
    # For q = a*y-b*x every cell contributes a trapezoid with four slope jumps.
    for a in range(1, h+1):
        for b in range(-h, h+1):
            if not b or math.gcd(a, b) != 1 or ((a+4*b) % 17 == 0) != special:
                continue
            count += 1
            r = abs(b)
            jumps = [0]*((a+r)*k+1)
            for i, row in enumerate(field if b < 0 else field[::-1]):
                z = i*r
                for w in row:
                    jumps[z] += w
                    jumps[z+a] -= w
                    jumps[z+r] -= w
                    jumps[z+a+r] += w
                    z += a
            val = slope = peak = 0
            for d in jumps:
                if val > peak:
                    peak = val
                slope += d
                val += slope
            assert val == slope == 0
            best = max(best, Q(peak, a*r*k*100000))
    if not special:
        count += 2
        best = max(best, Q(max(map(sum, field)), k*100000))
    assert count == (110 if special else 82)
    return best, Q(sum(map(max, field)), (h+1)*k*100000)


def normalize(path):
    return [re.sub(r" (?:elapsed_ns|elapsed_s|ms/tri) [0-9.]+", "", r)
            for r in path.read_text().splitlines() if not re.fullmatch(r"elapsed_ns [0-9]+", r)]


def tree(name, rows):
    d, ns, expected, nodes, leaves, last_d, tag = SPECS[name]
    total = acc = 0
    pos = 8
    while expected:
        n = ns[min((pos-8)//2, len(ns)-1)]
        assert rows[pos] == f"D {d} N {n} count {expected}"
        match = re.fullmatch(
            r"accepted (\d+) digest \d+ remaining (\d+) stage0 (\d+) stage1 (\d+) "
            r"stage_digest \d+ worst_unaccepted_K0 (\d+/\d+) worst_unaccepted_K1 (\d+/\d+)",
            rows[pos+1])
        assert match
        ok, rem, a, b = map(int, match.groups()[:4])
        assert ok+rem == expected and max(a, b) <= rem <= a+b
        if name != "base":
            assert a == 0 and b == rem
        total += expected
        acc += ok
        expected, d, pos = rem*4, d*2, pos+2
    assert (total, acc, d//2) == (nodes, leaves, last_d)
    assert rows[pos+1:] == ["PASS "+tag]
    match = re.fullmatch(
        f"triangles {total} leaves {acc} max_D {last_d} remaining 0 "
        r"K0_accepted_ub (\d+/\d+) K1_accepted_ub (\d+/\d+)", rows[pos])
    assert match
    u, v = map(Q, match.groups())
    assert 0 <= u < 1 and 0 < v < 1
    if name != "base":
        assert u == 0 and v < Q(999999999, 10**9)
    print(name, "tree", total, acc, last_d, "bounds", u, v)
    return u, v


def inspect(name, data, rows):
    x, y, _ = data
    k = len(x)
    mass = sum(map(sum, x+y))
    assert rows[0] == f"mass {mass}/{k*k*100000}"
    combined = [[u+v for u, v in zip(l, r)] for l, r in zip(x, y)]
    loads = []
    for i, (f, factor) in enumerate([(x, 17), (y, Q(17, 16)), (combined, 1)]):
        head, tail = line(f, i < 2)
        assert rows[i+1].startswith(f"line_head {i} ")
        assert rows[i+4].startswith(f"line_tail {i} ")
        assert head*factor == Q(rows[i+1].split()[-1])
        assert tail*factor == Q(rows[i+4].split()[-1])
        loads.extend((head*factor, tail*factor))
    peak = max(loads)
    assert rows[7].startswith("line_ub ") and peak == Q(rows[7].split()[-1])
    assert SCALE*peak < 2
    print(name, "mass numerator", mass, "line loads", *loads, "scaled slack", 2-SCALE*peak)
    return mass, tree(name, rows)


def atan(q, n):
    return sum(Q((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(n))


def run(work):
    base = work / "base"
    m85 = table(base / "m85_p17_cert_final_96.dat", 96)
    y77 = table(work / "y77.dat", 96)
    y7 = table(work / "y7.dat", 192)
    changes("y77", m85, y77, 1, 77, 35651, 1980001, 1980001)
    changes("y7", y77, y7, 2, 7, 24047, 2131900, 2131975)
    logs = {"base": normalize(base / "replays/h4_ubsan_32t_replay.log"),
            "y77": normalize(ROOT / "logs/y77.log"), "y7": normalize(ROOT / "logs/y7.log")}
    assert logs["base"] == normalize(base / "replays/cert_full_replay.log")
    assert logs["y7"] == normalize(ROOT / "logs/replay-y7.log")
    m0, a = inspect("base", m85, logs["base"])
    m1, b = inspect("y77", y77, logs["y77"])
    m2, c = inspect("y7", y7, logs["y7"])
    assert (m0, m1, m2) == (1445334499, 1445370150, 5781504647)
    q = max(*a, *b, *c)
    assert q == a[1] == Q(4423679998341573347235636, 4423680000000000000000000)
    pi_lo = 16*atan(5, 22)-4*atan(239, 9)
    assert 3*SCALE*SCALE*q < Q(303964, 10**6)*pi_lo**2
    bound = SCALE*m2/(192**2*100000)
    assert bound == Q(144537722971334025348082073, 92160000000000000000000000)
    assert bound > Q("1.568334667657704") > SCALE*m1/921600000 > SCALE*1445362690/921600000
    print("C >=", bound, "> 1.568334667657704")
    print("PASS arithmetic and log checks, conditional on M83, the logs and the two-stage reduction")


if __name__ == "__main__":
    run(Path(sys.argv[1]))
