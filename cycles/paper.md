# When the parity rule fails in the Game of Cycles

**Abstract.** Let T be chosen uniformly from the isomorphism classes of unlabelled unrooted n-vertex trees. In the Game of Cycles, let m(T) count non-pendant edges and g(T) be the initial Sprague–Grundy value. The prediction “the second player wins exactly when m is even” fails with probability

    1/2 + O(θ^n)    for some 0 < θ < 1.

This answers [Muchen Xu, Question 11.5, p. 34](https://arxiv.org/pdf/2610.15145v1#page=34). The question uses the outcome convention of [Table 2, p. 13](https://arxiv.org/pdf/2610.15145v1#page=13). A failure means g=0 with m odd, or g≠0 with m even. Comparing the integers g and m mod 2 would be a different event.

The proof also shows that m mod 2 is asymptotically a fair bit independent of the **entire** Grundy value in total variation, with exponential error. This holds whether or not the attainable Grundy values are bounded. The implied rate can be very slow. Xu observed only 726 failures among 823,065 trees at n=20.

[Explicit finite bounds](source/RATES.md) give an error probability within 0.0004 of one half at every n≥100,000,000, as well as separate bounds for labelled trees. A [separate calculation](source/witness.cpp) checks the examples used to generate all six low bits.

## The puzzle at twenty vertices

At twenty vertices the observed error is less than one in a thousand. How can it end up at one in two? Look inside a large tree for a branch that can be replaced, vertex for vertex, by another branch. We want the replacement to change the parity and leave the value of the whole game alone. If the two choices always gave distinct trees we could simply pair the trees off. Identical branches complicate that argument. Counting *signed* choices lets us measure exactly how much cancellation survives the symmetries.

The use of replaceable limbs in unlabelled trees has a classical precedent in A. J. Schwenk, *Almost All Trees Are Cospectral* (1973). Here we need a signed count that controls the bias after identifying symmetric restorations.

## 1. Exchanging two branches

On trees the game is also called the Game of Arrows. Players alternate orienting a previously unoriented edge, without ever making all edges at a vertex point into it or all out. The last legal move wins. A pendant edge can never be used. At any non-leaf v adjacent to a leaf, this permanently unoriented edge makes the constraint at v vacuous. Such a vertex is called special.

Take two equal-size nonisomorphic rooted trees P and Q whose roots are special. A copy of either can be attached by one new edge at its root. Replacing P with Q in this context always translates

    Z(T) = (g(T), m(T) mod 2)

by the same bitwise XOR vector a = Z(P) ⊕ Z(Q). Indeed the new edge leaves the internal non-pendant count unchanged, and its own status and the status of all outside edges are identical for both choices. The game on the edges inside the branch is independent of the outside game including the attaching edge, since the only shared vertex is special. Independent games combine by XOR, as in [Xu's splitting and gluing results, §§3 and 5](https://arxiv.org/pdf/2610.15145v1#page=6). This translation also holds for replacing an entire rooted tree without attaching it to anything.

For the parity problem choose two trees on 15 vertices.

* P is a star rooted at its centre. It has (g,m)=(0,0).
* Q is Xu's spider S(1,3,7) with arms of 2, 4 and 8 edges from the centre, rooted one step from the centre on the shortest arm. Its root is adjacent to a leaf. It has (g,m)=(0,11) by [Xu, Theorem 7.1(b)](https://arxiv.org/pdf/2610.15145v1#page=13), also checked directly in replay.py.

Thus a=(0,1). Each exchange flips whether the parity prediction succeeds while leaving optimal play's outcome unchanged.

## 2. Counting with symmetries

We prove a general fact for any fixed such pair of size d. For any real function F of Z with |F|≤1 and F(z⊕a)=−F(z), the absolute mean of F on unrooted trees of order n is exponentially small, uniformly in F. This needs care because distinct placements of the two branch types can give isomorphic trees.

Start with unlabelled rooted trees. Replace every descendant subtree equal to P or Q as a rooted tree by a placeholder of weight d. Occurrences are disjoint as each has the same number of vertices. The resulting object is its skeleton. Every way of restoring the placeholders yields the same skeleton after erasure, since larger subtrees have size greater than d. Count restorations up to rooted isomorphism.

Give a restoration sign (−1)^(number of Q choices). For a skeleton S write N(S) for its number of restorations and c(S) for their signed sum. Over these restorations F(Z) is its value for all P times the sign. We claim c(S)≥0 for every skeleton.

A single placeholder has one positive and one negative restoration. For an ordinary root, fix a child skeleton with p positive and q negative restoration types. If this skeleton occurs k times among the children, the possible restorations form unordered multisets of k types. Their signed count is the coefficient of t^k in

    (1−t)^(−p) (1+t)^(−q) = (1−t)^(−(p−q)) (1−t²)^(−q).

By induction p≥q, so all coefficients are nonnegative. Different child skeletons contribute independently. This proves the claim, including repeated identical branches.

Let R(x) count all unlabelled rooted trees by order and let A(x) sum c(S) by total weight. Both series have nonnegative coefficients and A≤R coefficientwise. With j always positive, the exact recursions are

    R(x) = x exp(Σ_j R(x^j)/j),
    A(x) + 2x^d = x exp(Σ_odd j A(x^j)/j + Σ_even j R(x^j)/j).

For the second equation, multiply the signed multiset factors over all child skeletons, substituting t=x^weight. In their logarithms the coefficient at power j of t is (p−q)/j for odd j and (p+q)/j for even j. The ordinary-root construction counts P and Q themselves with positive sign, since their proper subtrees are smaller than d. In A the single placeholder instead contributes zero, explaining the correction. The unsigned multiset construction gives the first equation. In particular [x^d] (R−A)=2.

## 3. The exponential gap

Let ρ be the radius of R. It is positive since plane rooted trees, encoded by the up and down steps of a depth-first traversal, give an upper bound of 4^(n−1) at order n. For real 0<x<ρ the first equation gives x≤R(x)exp(−R(x))≤1/e, so ρ<1. Differentiating there gives (1−R)R' ≥ R/x > 0, hence R(x)<1. All sums over j≥2 converge locally beyond ρ, up to |x|<√ρ, by comparison to a geometric series. Consequently M=R(ρ) exists, is positive and at most 1, and the first equation holds at ρ by passage to the limit.

Write

    E(x) = Σ_odd j≥3 A(x^j)/j + Σ_even j≥2 R(x^j)/j.

The strict coefficient deficit at degree d gives A(ρ³)<R(ρ³). Therefore

    ρ exp(M+E(ρ)) < ρ exp(M+Σ_{j≥2} R(ρ^j)/j) = M.

By continuity choose t with ρ<t<√ρ and t exp(M+E(t))<M. For A_N the truncation through degree N, nonnegativity and the second recurrence give

    A_N(t) ≤ t exp(A_{N−1}(t)+E(t)) ≤ M

by induction from A_0=0. The first inequality uses the leading factor x, so only degrees through N−1 of A enter. This proves A(t)<∞ without assuming analytic continuation of A.

## 4. Removing the root

Write U_n for the unlabelled unrooted count, and r_n=[x^n]R. Each unrooted tree contributes one to the number of its vertex-rooted types plus edge-rooted types minus oriented-edge-rooted types. To see this, insert a node in each edge and use the centre of the original tree, either a vertex or an edge midpoint. Every noncentral vertex or midpoint marks the first incidence towards the centre. Conversely each incidence has exactly one endpoint farther from the centre, and selecting an incidence is the same as orienting its edge by naming one endpoint. This correspondence respects all automorphisms, leaving just the central mark.

The same identity works with any weight F(Z) independent of the mark. For vertex roots the absolute signed sum is bounded by [x^n]A. For oriented edges, cut at the edge to get an ordered pair of rooted trees. The same exchange argument applies to either side, even when a whole side is P or Q. Thus the bound is [x^n]A². For an unordered pair, different skeletons contribute products and an identical pair contributes (c(S)²+N(S))/2 by the signed multiset calculation. The bound is [x^n] (A²+R(x²))/2. Hence the absolute unrooted sum is at most

    [x^n] (A + 3A²/2 + R(x²)/2) = O(t^(−n)).

For completeness, U_n grows at exponential rate 1/ρ. Joining two rooted trees of orders k and l under a new root gives r_{k+l+1}≥r_k r_l/2, as the two children are unordered. Thus r_{n−1}/2 is supermultiplicative for n≥2. Its nth root has a limit by the supermultiplicative lemma (or decompose n into blocks of fixed length with a remainder of size at least 2). The radius formula gives the limit 1/ρ. Finally r_n/n≤U_n≤r_n. Dividing the sum bound by U_n now gives O(θ^n) for any ρ/t<θ<1.

Apply this to F=+1 for a successful parity prediction and −1 otherwise. The exchange of Section 1 reverses F, proving the claim.

## 5. What else follows

For any bounded test |h|≤1 take F(z)=(h(z)−h(z⊕a))/2. The bound uniform in h proves that the distribution of Z differs from its translate by a by exponentially little in total variation. Averaging it with its translate by (0,1) proves the independence assertion above.

Every attainable Grundy value b also supplies a translation (b,0). For nonzero b choose a witness tree, root it at a special vertex and compare it with the same-size star. This gives (b,ε), and if necessary compose with (0,1) by the triangle inequality. Thus averaging over any **fixed finite** subgroup of attainable values changes the law by exponentially little. In particular, using [Xu, Theorem 7.3](https://arxiv.org/pdf/2610.15145v1#page=15) that every value 0 through 63 occurs, the bottom six bits of g are asymptotically uniform jointly with m mod 2. In particular, the chance of a first-player win is at least 63/64 minus an exponentially small error.

More generally the attainable set G is an XOR group by gluing at special vertices. If finite, the joint law tends exponentially to uniform on that group times the parity bit. If infinite, any fixed Grundy value has vanishing probability, by averaging over arbitrarily large fixed finite subgroups. Therefore the first-player win probability always has a limit, equal to 1−1/|G| with 1/∞ understood as zero. This does not settle Xu's unboundedness conjecture. The half-limit holds in both cases.

## Replay and status

In `source/`, run `python3 -BS replay.py`. It computes both gadget values using only the edge-orientation rules, checks the two series through degree 60, and recovers the unrooted totals in Xu's Table 2 through n=20. The series checks are consistency tests. The asymptotic conclusion is analytic. The six-bit corollary uses Xu's reported finite witnesses, independently recomputed by [witness.cpp](source/witness.cpp) using Xu's path reduction. Build the checker in `source/` with `c++ -O2 -std=c++17 witness.cpp -o witness` and run `./witness`. Use `python3 -BS bounds.py` for the quantitative inequalities.
