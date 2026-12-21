# No-three-in-line · two-pass mod-17 sweep (English summary)

**Conditional bounds · v5.1.** Under the ordered-sweep criterion and four normalized bounds at most one, C > 1.568334666 with angular slack above 1.39 × 10⁻⁹. The stronger hypotheses of Section 6 give the improvement below.
Russian is the main language of this repository; [README.md](README.md) is the full version.

Let `D(n)` be the largest subset of the `n x n` grid with no three collinear points. Under the external hypotheses listed below, the preprint [paper/mod17.tex](paper/mod17.tex) shows

```
liminf D(n)/n  >=  144537722971334025348082073 / 92160000000000000000000000  >  1.568334667657704
```

| Witness | Grid | Unscaled mass | Conditional strict lower bound |
|---|---:|---:|---:|
| Prellberg (19 Dec 2026), prime-tail certificate | 96x96 | 1445362690 / 921600000 | 1.568320049862615 |
| [Y77](patches/y77.json) | 96x96 | 1445370150 / 921600000 | 1.568328144486651 |
| [Y7 on top of Y77](patches/y7.json) | 192x192 | 5781504647 / 3686400000 | 1.568334667657704 |

The 1.568... figure is **our conditional candidate**. It is not a result taken from the literature. Y77 is a correction to the M85 table of radon_spectrist; it must not be added to Prellberg's table.

## What the bound depends on

1. The ordered-sweep criterion of T. Prellberg, arXiv:2612.12629v1, Theorem 2.
2. Four uniform angular upper bounds (interval verifier M83 and our local reruns). Their coverage and rounding direction are checked only by our programs and by the upstream ones. Several replays of the same algorithm do not rule out a common error in the geometry.

Section 2 applies the two-pass reduction of radon_spectrist to the refined grid. The uniformity argument (Lemma 2) and the passage to the liminf are our own arguments in the preprint and also await independent checking. We have not formalised this result in Lean. See [docs/CONDITIONS.md](docs/CONDITIONS.md) for what would be needed to remove each condition.

## Please check (open questions)

1. Does Theorem 2 of the sweep criterion apply to the fixed two-pass construction after refinement?
2. Is the uniformity argument of Lemma 2 sufficient when the maximising receiver varies?
3. Are the M85 and Y77 estimates inherited under the exact clock change (Proposition 3) and the repeated localisation (Lemma 4)?
4. Do the M83 majorants transfer to the whole region of refined triangles? This is the main open point.
5. Does the explicit extension in Proposition 5 attain the claimed optimum under all line tests?

## Another bound in this project

A different, earlier construction (see the [Lean 4 project](https://github.com/alexzah-droid/no-three-in-line-lean4)) gives `liminf D(n)/n >= 1566451108197/1024000000000 ~ 1.5297374`. It also relies on Theorem 2 of Prellberg and an analytic reduction outside Lean, so it is not unconditional either. The two numbers belong to different constructions and are not combined here.

## Verify

```bash
git clone https://github.com/alexzah-droid/no-three-in-line-mod17.git
cd no-three-in-line-mod17
git checkout --detach cccaa85bb9ec3a8b7174192e29335487104a37de
# For the exact replay kit only:
# git checkout --detach ecdac51d4b4ab681b3e846c1908aa7a46a0d16fa
git rev-parse HEAD
sha256sum -c SHA256SUMS            # shasum -a 256 -c on macOS
python3 -B verify.py quick         # Python 3.9+, curl; regenerates the tables and the arithmetic
python3 -B paper/check_source.py   # main numbers, theorem fraction, margins and figure recomputed from, or matched against, mod17.tex
```

Use Clang C++20 and `python3 -B verify.py strict --threads 1` for the traversal from the roots with signed 128-bit accumulators. In v5.1, full aliases strict. Only legacy-full requests the historical full traversal. The strict-sample mode tests four individual addresses. The public [v5 snapshot](https://github.com/alexzah-droid/no-three-in-line-mod17/tree/0f67a45dd4f0664064bb8aa51b48fce1dfb6100f) predates the additional LP tests. Build the final PDF from the accompanying v5.1 manuscript. Run the source check with its matching manuscript. Read the downloaded code before running it: the manifest checks integrity of a revision, not authorship.

## Credits

radon_spectrist (DualverseAI): the mod-17 sweep, the M85 table, the M83 verifier; the clock is credited there to Alswek123. T. Prellberg: the ordered-sweep criterion, his certificate tooling and the late update. Codex and a separate Astra review assisted with code, calculations and the audit.
