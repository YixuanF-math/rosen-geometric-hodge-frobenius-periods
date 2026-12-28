# Finite Frobenius periods of geometric Hodge realizations

*Rosen's filtration and the distribution of crystalline valuations*

**[Read the paper (PDF, 108 pages)](Geometric-Hodge-Frobenius-Periods.pdf)** · [LaTeX source](main.tex) · [Download the source bundle](downloads/Geometric-Hodge-Frobenius-Periods-source.zip)

## Main result

**Theorem A** gives a proposed proof of [Rosen's strong sequential period conjecture](https://arxiv.org/abs/1805.01885) **for the category of geometric mixed Hodge realizations** with rational de Rham structure. In particular, it covers **mixed Tate motives** and **pure Hodge motives**.

For every integer $i$, the statement is

$$
\mathrm{per}_{\mathcal R}^{-1}\left(F^i\mathcal R\right)
=F^i\mathcal P^{\mathrm{dR}}.
$$

In other words, a de Rham period belongs to the Hodge filtration step $F^i$ precisely when its crystalline Frobenius evaluations have valuation at least $i$ at all but finitely many primes.

- **Mixed Tate motives.** Section 4 identifies the full mixed Tate group on each finite system and treats Kummer extensions and multiple zeta values.
- **Pure Hodge motives.** The theorem applies to the compatible Betti and de Rham realizations of smooth projective cohomology, including Tate twists, tensor constructions and subquotients.

**Status.** This December 2026 manuscript relies on the comparison inputs listed in §1.4. The additional comparison arguments require independent verification. Section 3.4 explains the remaining question for the full category of Nori motives.

## Further results

**[Theorem B](main.tex#L250-L277)** determines the distribution of crystalline valuations. For a fixed period function $f$, let $n_\sigma(f)$ be its lowest nonzero Hodge degree on the arithmetic component $\sigma$, with value $+\infty$ if $f$ vanishes identically there. If $\sigma_p$ is the component of geometric Frobenius at $p$, then outside a set of primes of density zero,

$$
v_p(f(\varphi_p))=n_{\sigma_p}(f).
$$

When the group is connected, each nonzero finite period remains nonzero modulo $p$ on a density-one set of primes. Theorem B and the six consequences below share the [comparison hypotheses of §1.4](main.tex#L355-L393).

The density results in this paper were inspired by Mao Sheng.

### Non-Wieferich primes

For every fixed rational base $a$ other than $0$ and $\pm1$, the non-Wieferich primes have natural density one. We omit primes dividing the numerator or denominator of $a$. For an integer base with $|a|\ge 2$, the [opening corollary](main.tex#L162-L173) reads

$$
\lim_{x\to\infty}
\frac{\left|\lbrace p\le x : p\nmid a,\quad p^2\nmid(a^{p-1}-1)\rbrace\right|}{\pi(x)}=1.
$$

Here $\pi(x)$ counts the primes up to $x$. The conclusion holds simultaneously for any fixed finite list of bases, even if they are multiplicatively dependent. [Kummer calculation and proof, §4.1](main.tex#L1009-L1091)

### Fermat quotients

Let $a_1,\ldots,a_d$ be nonzero rational numbers that are multiplicatively independent modulo torsion. For each base, reduce the Fermat quotient $q_p(a_j)=(a_j^{p-1}-1)/p$ modulo $p$ as the prime varies. The resulting sequences are algebraically independent over $\mathbf Q$ in the finite period ring $\mathcal A=(\prod_p\mathbf F_p)/(\bigoplus_p\mathbf F_p)$. [Corollary 4.4](main.tex#L1121-L1176)

### Bernoulli numbers

The Bernoulli residues $B_{p-3}, B_{p-5}, B_{p-7},\ldots$, viewed as sequences modulo $p$, are jointly algebraically independent over $\mathbf Q$ in $\mathcal A$. In fact, any fixed nonzero polynomial over $\mathbf Q$ in finitely many of these sequences, the Fermat quotients above and the trace $a_p(E)$ of a fixed non-CM elliptic curve over $\mathbf Q$ vanishes modulo $p$ only on a density-zero set of primes. [Equation (1.4)](main.tex#L284-L298)

### Kaneko–Zagier conjecture

The correspondence between finite and symmetrized multiple zeta values gives an isomorphism from the algebra of finite multiple zeta values to $\mathcal Z/\zeta(2)\mathcal Z$, where $\mathcal Z$ is the algebra of ordinary multiple zeta values. A fixed polynomial relation that fails in this quotient can hold for the finite sums modulo $p$ only on a set of primes of density zero. [Corollary 4.5](main.tex#L1199-L1221)

### Ordinary reduction

For any fixed finite collection of smooth projective varieties over a number field, one finite extension suffices for simultaneous ordinary reduction at a density-one set of finite places. At each such place the Newton and Hodge polygons agree in every cohomological degree for every variety in the collection. [Theorem 4.6 and Corollary 4.7](main.tex#L1241-L1310)

### Mustață–Srinivas weak ordinarity conjecture

The ordinary reduction result implies the Mustață–Srinivas conjecture by specialization. For a smooth projective variety $X$ of dimension $n$ in characteristic zero, a model over a finitely generated integral $\mathbf Z$-algebra has a Zariski-dense set of closed points $s$ at which Frobenius acts bijectively on $H^n(X_s,\mathcal O_{X_s})$. [End of §4.4](main.tex#L1311-L1326)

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
