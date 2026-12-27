# Finite Frobenius periods of geometric Hodge realizations

*Rosen's filtration and the distribution of crystalline valuations*

**[Read the paper (PDF, 108 pages)](Geometric-Hodge-Frobenius-Periods.pdf)** · [LaTeX source](main.tex) · [Download the source bundle](downloads/Geometric-Hodge-Frobenius-Periods-source.zip)

For a fixed integer $a$ with $|a|>1$, Fermat's little theorem gives a factor of $p$ in $a^{p-1}-1$ whenever $p$ does not divide $a$. How often is there a second factor? One consequence of the proposed argument is that the non-Wieferich primes have natural density one.

$$
\lim_{x\to\infty}
\frac{\#\{p\le x : p\nmid a,\ p^2\nmid(a^{p-1}-1)\}}{\pi(x)}=1.
$$

**Status.** This December 2026 research manuscript presents a proposed proof of [Rosen's strong sequential period conjecture](https://arxiv.org/abs/1805.01885) for geometric mixed Hodge realizations with rational de Rham structure. The results, including the density statement above, depend on the comparison inputs in §1.4. The additional comparison arguments require independent verification. Section 3.4 describes the remaining question for the full category of Nori motives.

## Main results

- **Theorem A** identifies the Hodge filtration with the filtration detected by crystalline Frobenius divisibility at almost all primes.
- **Theorem B** gives the valuation of each fixed period function, outside a density-zero exceptional set, in terms of its lowest nonzero Hodge degree on the arithmetic component of Frobenius.
- **Section 4** applies the component formula to Fermat quotients, Bernoulli residues, elliptic traces, finite multiple zeta values and Newton polygons.

## Reading guide

| Pages | Contents |
| --- | --- |
| 1–5 | Opening corollary, main statements, comparison inputs and proof map |
| 6–20 | Realizations, arithmetic components, applications and transport across embeddings |
| 21–50 | Weight filtrations, the geometric construction and the scalar congruence |
| 51–83 | The varying-prime estimates and simultaneous realization |
| 84–106 | The fixed-prime argument and the exact Frobenius equation |
| 107–108 | References |

The direct Kummer calculation and the proof of the opening corollary appear on pages 12–13. The four OpenAI source references use [revision 0a7d702ba75d](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints).

## Build and checks

The article is self-contained as a LaTeX source file. To build it with [Tectonic](https://tectonic-typesetting.github.io/), run

```sh
tectonic -X compile main.tex
```

The diagram and bibliography are included in the source. No BibTeX step is needed.

To reproduce the optional finite checks with Python 3.10 or newer, run

```sh
python run_checks.py
```

The [six scripts](tests) use only the standard library. Their [expected output](check-results.txt) records finite checks of the formulas, signs, filtrations and parameter choices. These calculations do not establish the comparison theorems or the density results.
