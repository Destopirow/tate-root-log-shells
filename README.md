# Tate-root stabilizers and simultaneous boundary attainment in a local log-shell

**Research preprint · v0.1 · 2026-12-13**  
[Read the paper (PDF)](paper.pdf) · [LaTeX proof](paper.tex) · [先行工作对照](PRIOR-WORK.md) · [Citation metadata](CITATION.cff) · [Checks](checks/)

## Abstract

A continuous automorphism of an explicit tame local field's absolute Galois group can fix the full prescribed Tate-root subfield, in both its additive and multiplicative realizations, together with one independently preselected theta value for each of 251 labels. Yet the additive action can send all 251 products by one common root of unity, and that unit itself, to the smallest valuations permitted by the preserved log-shell. At least 218 choices of this unit are available. The construction combines boundary-preserving Galois transvections with an incidence bound across conjugate radical subfields.

## Theorem in text

Take p = 169889, ell = 503 and e = 2515. Let U = Q_p(mu_(15 ell)) and L = U(varpi) with varpi^e = p; the residue degree is 502. Write v for the valuation with v(p) = 1, and I = p^(-1) log(O_L^×) = p^(-1) m_L for the log-shell. Fix a primitive ell-th root of unity zeta in U and any r in L with r^(2 ell) = p^42. For 1 ≤ j ≤ 251, choose signs epsilon_j and exponents a_j modulo ell independently. Set x_j = epsilon_j zeta^(a_j) r^(j²), x_0 = 1, and c_j = ceil(v(x_j)).

For at least 218 exponents b modulo ell, there is a continuous automorphism of the absolute Galois group of L, trivial on its maximal tame quotient, with additive action F and multiplicative action M. It fixes Q_p(r) pointwise under F and Q_p(r)^× pointwise under M, and fixes each x_j under both F and M. For the same unit a = zeta^b at every label, including j = 0,

    v(F(x_j a)) = c_j − 1 + 1/e    for every j = 0, …, 251.

This is the minimum over additive Q_p-linear maps preserving I and choices of the unit. The Galois automorphism may depend on b and on the chosen theta values; it is not asserted that one automorphism works for all 218 units.

## What was already known, and what this does not show

[Valentim's example at 43](https://github.com/adrianvalentim/Mochizuki-ABC-formalization/blob/0cf5c74abc0b2b83319e61f7ce75912fd0d48387/FULL_MARKING_EXAMPLE.md) already fixes a multiplicative Tate pilot while simultaneously attaining the boundary for the labelled multiplied log-shells. The contribution here is the conjunction of **whole-root-field fixation, preselected theta-point fixation, and one common torsion unit**. The tools of Jannsen–Wingberg, Hoshi–Nishio, and Kondo are cited in the manuscript. We have not found this strengthened statement in the work we checked; we do not assert priority. This is an explicit **local** result. It does not establish admissibility in the original IUT comparison and does not prove or disprove Mochizuki's proof of the abc conjecture.

## 中文摘要

在一个显式温和分歧的 p 进局部域中，可构造绝对 Galois 群的连续自同构，在加法和乘法两种作用下逐点固定整个指定的 Tate 根域，同时固定每个标签预选的 θ 值。即便如此，用同一个单位根乘上所有 251 个标签的值后，加法作用仍能把这些乘积及单位根本身同时送到对数壳允许的最低赋值。至少有 218 个可选单位根，但自同构可以依单位根而变。这比仅固定一个乘法 Tate 参数更强，**不是对 IUT 或 ABC 猜想的证明、反驳或修补**。

**Keywords / 关键词:** Tate curve, Tate parameter, radical extension, non-geometric automorphism, local field, absolute Galois group, p-adic logarithm, log shell, symplectic transvection, theta values, inter-universal Teichmüller theory (IUT, IUT IV), abc conjecture; 泰特曲线、对数壳、远阿贝尔几何、望月新一。

## Check and build

Run with Python 3 and assertions enabled:

    python3 -I checks/check_round6.py
    python3 -I checks/check_round7.py

These scripts check the finite arithmetic and counting bounds, not the Galois realization or a claim about IUT. To build the paper, run `tectonic paper.tex` or run `pdflatex -halt-on-error paper.tex` twice.

## Cite this version

Destopirow (research coordination and release). *Tate-root stabilizers and simultaneous boundary attainment in a local log-shell*. Research preprint, v0.1, 13 December 2026. [CITATION.cff](CITATION.cff).

Prepared with GPT-6.3 Astra and ChatGPT at Destopirow's request. Not peer reviewed. The bounds above should not be reported as formally verified.
