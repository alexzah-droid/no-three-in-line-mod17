"""Check the numbers and the two signed cell maps printed in mod17.tex."""
from fractions import Fraction
import json
from pathlib import Path
import re

PAPER = Path(__file__).resolve().parent
PATCHES = PAPER.parent / "patches"


def verify(tex):
    coarse, fine = [json.loads((PATCHES / name).read_text())
                    for name in ("y77.json", "y7.json")]
    # The coarse table has four blocks of triples on each line.
    triples = re.findall(r"(\d+) & (\d+) & \\\(([+-]\d+)\\\)", tex)
    if sorted([int(x) for x in row] for row in triples) != coarse:
        raise ValueError("Y77 table")
    rows = tex.replace(r"\,", "").splitlines()
    def numbers(tag):
        row, = [line for line in rows if line.startswith(tag)]
        return [int(s) for s in re.findall(r"[+-]?\d+", row)]

    ij = numbers(r"\((i,j)\)")
    delta = numbers(r"\(\Delta Y\)")
    if len(ij) != 2*len(fine) or len(delta) != len(fine) or [
            [i, j, h] for i, j, h in zip(ij[::2], ij[1::2], delta)] != fine:
        raise ValueError("Y7 table")
    if numbers("Multiplicity") != [1 if i == j else 2 for i, j, _ in fine]:
        raise ValueError("Y7 multiplicities")

    # Read each sign from its centre in the LaTeX picture, in points.
    marks = re.findall(r"^\\sqedit\{([.\d]+)\}\{([.\d]+)\}\{(\w+)\}\{([+-]+)\}%?$",
                       tex, re.M)
    actual = [(Fraction(x), Fraction(y), colour, sign) for x, y, colour, sign in marks]
    expected = []
    for edits, lo, origin, step in [(coarse, 84, 40, 10), (fine, 180, 220, Fraction(55, 2))]:
        for i, j, h in edits:
            colour, sign = ("teal", "+") if h > 0 else ("rust", "--")
            for a, b in {(i, j), (j, i)}:
                x = origin + Fraction(2*(a-lo)+1, 2)*step
                y = 17 + Fraction(2*(b-lo)+1, 2)*step
                expected.append((x, y, colour, sign))
    if sorted(actual) != sorted(expected):
        raise ValueError("Figure 1")


if __name__ == "__main__":
    verify((PAPER / "mod17.tex").read_text())
    print("PASS 43 + 5 orbits and 77 + 7 signed cells in Figure 1")
