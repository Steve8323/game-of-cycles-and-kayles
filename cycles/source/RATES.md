# Explicit bounds on when the parity prediction fails

Let εₙ be the absolute difference between 1/2 and the probability of an incorrect prediction, with the [same rules as in the main proof](../paper.md). We obtain the following bounds for two different distributions. All sample sizes here are vertex counts, not numbers of trials.

| Distribution of trees | Size | Bound on εₙ |
|---|---:|---:|
| Uniform unlabelled, unrooted | every n ≥ 100,000,000 | 0.0004 |
| Uniform unlabelled, unrooted | every n ≥ 120,000,000 | 0.00000001 |
| Uniform labelled (Cayley) | n = 1,000,000 | 0.013 |
| Uniform labelled (Cayley) | n = 2,000,000 | 0.00033 |
| Uniform labelled (Cayley) | n = 5,000,000 | 0.000000006 |
| Uniform labelled (Cayley) | every n ≥ 10,000,000 | 0.000006 |

The bounds for single labelled sizes use inclusion-exclusion. They are stronger than the simpler estimate uniform over a tail. The thresholds are sufficient and potentially very conservative. The checks in [bounds.py](bounds.py) use only rational arithmetic, including directed rounding for large powers. There is no Monte Carlo sampling.

## Six exchanges

Use spiders with the following lists of markable leg lengths, so each actual leg is one edge longer.

* Odd m, g=0. Use (1,3,7) and (1,4,6), each rooted at any of the three neighbours of a leaf.
* Even m, g=0. Use (1,2,3,4) rooted at any of the four neighbours of a leaf and (0,1,3,6) rooted at the two such vertices on the two longest legs.

These twelve shapes on 15 vertices have no nonidentity automorphisms since the arms all differ. Each root is special. The first two values come from [Xu, Theorem 7.1](https://arxiv.org/pdf/2610.15145v1#page=13). All four are directly recomputed. Pair up the six odd and six even choices in any fixed bijection. In the skeleton proof keep the identity of each pair on its placeholder. The signed sum remains nonnegative and the correction in the recursion becomes 12x^15 in place of 2x^15.

## Uniform unlabelled trees

We give details to make the rate independent of numerical estimates of tree-counting constants. Write R(x) for the ordinary rooted-tree series, ρ for its radius, A for the signed skeleton series above, and

    D(x) = ∑_{j≥2} R(x^j)/j,    b(x) = x exp(D(x)).

The plane rooted tree series T(y)=(1−√(1−4y))/2 dominates R coefficientwise. Indeed a plane tree is an ordered list of subtrees under one root, so T=y/(1−T). For 0≤x≤0.37,

    xD′(x) ≤ x² / ((1−x)√(1−4x²)) < 1/3.

In this range all arguments x^j with j≥2 lie inside the radius of T. We have R(x)=b(x)exp(R(x)) wherever finite near zero. The auxiliary series C(z)=z exp(C(z)) has coefficients k^(k−1)/k! for k≥1 by Lagrange inversion (equivalently by the Prüfer code with one marked vertex). It converges at 1/e to 1, as follows by inverting u exp(−u) on [0,1]. Thus R=C(b), ρ is the unique solution of b(ρ)=1/e and R(ρ)=1. The crossing occurs by 1/e since b(x)≥x, and the series composition has nonnegative coefficients.

In fact ρ>1/3. For y≤1/9, T(y)≤(23/20)y, so D(1/3)≤23/240<log(3)−1. Put u=ρ^15 and t=ρ(1+8u), which is less than 0.37. Integration of the bound on xD′ gives

    e b(t) ≤ (1+8u)^(4/3) < 1+12u.

The last inequality holds on 0<u≤e^(−15) by cubing and expanding. Let A_N denote truncation through degree N. For N≤14,

    A_N(t) ≤ (1+8u)^14 (1−87811u) < 1,

since the omitted coefficient of degree 15 of R is 87,811. For N≥15 use the corrected recursion and the upper bound D on its terms j≥2. Nonnegativity of all coefficients under the exponential gives

    A_N(t) ≤ b(t) exp(A_{N−1}(t)) − 12 t^15 ≤ 1

by induction. Hence A(t)≤1. By the unrooting argument in the main proof the absolute signed count is at most (1+3/2+0.17/2)t^(−n), using R(t²)≤T(t²)<0.17.

Here is an elementary lower bound on the number of trees. Take independent positive integer steps with probability generating function e b(ρz). Their mean is 1+ρD′(ρ)<4/3. The probability of ever hitting n≥1 exceeds 2/3. Indeed the probability of jumping over n from some i<n is at most the sum over i of Pr(step>n−i), which is bounded by the mean minus one. Write S_k for the sum of k steps. The series composition now gives

    [x^n]R(x) ρ^n = ∑_{k=1}^n k^(k−1) exp(−k) Pr(S_k=n) / k!
                  ≥ (2/3) / (e n^(3/2)).

For the inequality use k! ≤ e√k(k/e)^k, obtained by the trapezoid lower sum for the integral of log x from 1 to k. Each unrooted tree accounts for at most n rooted types. Divide the signed count by twice the unrooted count to obtain

    εₙ ≤ 6 n^(5/2) (1+8/3^15)^(−n).

The first two numerical rows follow by binomial truncation and monotonicity past the thresholds.

## Uniform labelled trees

Choose a uniform labelled tree and mark a uniform root, which leaves every unrooted probability unchanged. If any of the twelve types occurs as a descendant subtree, select the one with the least root label. Switch it with its partner using the same labels, preserving that root label, by a fixed invertible correspondence between the vertices. There is no ambiguity because the shapes have no automorphisms. No other occurrence can be created or destroyed as all have equal size. This involution preserves the Grundy value and reverses the parity prediction, so εₙ is at most half the probability that none occurs.

For an estimate valid for every n, the exponential generating function F of rooted labelled trees avoiding those shapes satisfies

    F=x exp(F)−12x^15.

This follows by taking an unordered set of labelled child trees and excluding the twelve possible root shapes, each with 15! labellings. For t=(1+12e^(−15))/e, truncations through degree 14 are less than 1 by summation. Every subsequent truncation at t is at most et−12t^15≤1 by the same induction. Divide the resulting coefficient bound by twice the unrestricted coefficient n^(n−1)/n! to get

    εₙ ≤ (e/2) n^(3/2) (1+12e^(−15))^(−n).

For sharper pointwise estimates let X count occurrences. For 15k<n, set m=n−15k. Then

    E binom(X,k) = n! 12^k m^(m−1+k) / (m! k! n^(n−1)).

To count marked occurrences choose k disjoint unordered groups of 15 labels, choose their labelled shapes, take an arbitrary rooted tree on the m labels left, then choose one parent in that remaining tree for each group. Unmarked occurrences are allowed. This counts each selection exactly once. The alternating sum of these moments through even order 80 is an upper bound on Pr(X=0) by Bonferroni. The script encloses its terms by repeated squaring with 4096 bits after the binary point. Keeping the appropriate endpoints of the intervals preserves the upper bound.
