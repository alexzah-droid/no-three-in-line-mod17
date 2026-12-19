"""Negative controls. No C++ geometry is run here."""
import json
from pathlib import Path

import audit
import grid


def expect_rejection(name, test):
    try:
        test()
    except AssertionError:
        print("OK rejected", name)
    else:
        raise ValueError("Unexpected acceptance: "+name)


def controls(work):
    good = audit.normalize(audit.ROOT / "logs/y7.log")
    for name, rows in [
        ("open-tree", good[:-1] + ["INCOMPLETE causal"]),
        ("missing-level", good[:10] + good[12:]),
        ("wrong-root-count", good[:8] + ["D 4 N 320 count 197"] + good[9:]),
        ("wrong-accepted", good[:9] + [good[9].replace("accepted 21 ", "accepted 22 ")] + good[10:])
    ]:
        expect_rejection(name, lambda: audit.tree("y7", rows))
    for name, patch in [
        ("duplicate", [[181, 181, 1], [181, 181, 2]]),
        ("negative", [[181, 181, -10000000]]),
        ("early", [[90, 90, 1]]),
        ("transposed", [[182, 181, 1]]),
        ("non-integer", [[181, 181, 0.5]])
    ]:
        p = Path(work) / (name+".json")
        p.write_text(json.dumps(patch))
        out = p.with_suffix(".dat")
        expect_rejection(name, lambda: grid.apply(work / "y77.dat", p, out))
        assert not out.exists()
