# The Game of Cycles parity rule is a coin flip on large trees

Choose T uniformly from the isomorphism classes of unlabelled unrooted n-vertex trees. Then the prediction "the second player wins exactly when m(T) is even" fails with probability

    1/2 + O(θ^n)    for some 0 < θ < 1.

Here m(T) counts the non-pendant edges and g(T) is the initial Sprague–Grundy value in the Game of Cycles. A failure means g=0 with m odd, or g≠0 with m even. Comparing the integers g and m mod 2 would be a different event.

This answers [Muchen Xu, Question 11.5, p. 34](https://arxiv.org/pdf/2610.15145v1#page=34), which uses the outcome convention of [Table 2, p. 13](https://arxiv.org/pdf/2610.15145v1#page=13).

## The puzzle at twenty vertices

Xu observed only 726 failures among 823,065 trees at n=20, less than one in a thousand. How can the error end up at one in two?

Look inside a large tree for a branch that can be replaced, vertex for vertex, by another branch. Suppose the replacement changes the parity of m and leaves the value of the whole game alone. Then each exchange turns a success into a failure or back.

If the two choices always gave distinct trees, we could pair the trees off. Identical branches spoil this, because swapping among them can give the same tree. Counting signed choices measures exactly how much cancellation survives the symmetries.

Replaceable limbs in unlabelled trees have a classical precedent in A. J. Schwenk, *Almost All Trees Are Cospectral* (1973). Here a signed count must control the bias after symmetric restorations are identified.

## Rules and the exchange

On trees the game is also called the Game of Arrows. Players alternate orienting a previously unoriented edge, never making all edges at a vertex point into it or all out of it. The last legal move wins.

A pendant edge can never be used. Call a non-leaf vertex adjacent to a leaf special. Its permanently unoriented pendant edge makes the constraint there vacuous.

Take two nonisomorphic rooted trees P and Q of equal size d whose roots are special. A copy of either can be attached to a context by one new edge at its root. Set

    Z(T) = (g(T), m(T) mod 2).

Replacing P with Q always translates Z by the same bitwise XOR vector a = Z(P) ⊕ Z(Q). Three facts give this.

- The new edge leaves the internal non-pendant count unchanged.
- Its own status and that of all outside edges are identical for both choices.
- The game inside the branch is independent of the outside game, including the attaching edge, since the only shared vertex is special.

Independent games combine by XOR, as in [Xu's splitting and gluing results, §§3 and 5](https://arxiv.org/pdf/2610.15145v1#page=6). The translation also holds when an entire rooted tree is replaced without being attached to anything.

For the parity problem, take two trees on 15 vertices.

| Branch | Shape | Root | g | m |
|---|---|---|---|---|
| P | star | centre | 0 | 0 |
| Q | Xu's spider S(1,3,7), arms of 2, 4 and 8 edges | one step from the centre on the shortest arm, adjacent to a leaf | 0 | 11 |

The values for Q come from [Xu, Theorem 7.1(b)](https://arxiv.org/pdf/2610.15145v1#page=13) and are checked directly in replay.py. Thus a=(0,1), so each exchange keeps the outcome of optimal play and flips whether the prediction succeeds.

## The general claim

Fix any such pair of size d. Let F be a real function of Z with |F|≤1 and F(z⊕a)=−F(z). We show that the absolute mean of F over unrooted trees of order n is O(θ^n), uniformly in F.

Taking F=+1 for a successful prediction and −1 otherwise, with the pair above, proves the main result.

## Signed counting with symmetries

Start with unlabelled rooted trees. Replace every descendant subtree equal to P or Q as a rooted tree by a placeholder of weight d. Occurrences are disjoint because they all have the same number of vertices. The result is the skeleton.

Every restoration of the placeholders has the same skeleton, since larger subtrees have size greater than d. Count restorations up to rooted isomorphism, and give each the sign (−1)^(number of Q choices).

For a skeleton S, let N(S) be its number of restorations and c(S) their signed sum. Over these restorations, F(Z) equals its value at the all-P restoration times the sign. So the sum of F over them has absolute value at most |c(S)|.

**Claim.** c(S)≥0 for every skeleton.

A single placeholder has one positive and one negative restoration. For an ordinary root, fix a child skeleton with p positive and q negative restoration types. If it occurs k times among the children, the restorations are unordered multisets of k types. Their signed count is the coefficient of t^k in

    (1−t)^(−p) (1+t)^(−q) = (1−t)^(−(p−q)) (1−t²)^(−q).

By induction p≥q, so all coefficients are nonnegative. Different child skeletons contribute independently, which proves the claim even with repeated identical branches.

### Two recursions

Let R(x) count unlabelled rooted trees by order, and let A(x) sum c(S) by total weight. Both have nonnegative coefficients, and A≤R coefficientwise. With j always positive,

    R(x) = x exp(Σ_j R(x^j)/j),
    A(x) + 2x^d = x exp(Σ_odd j A(x^j)/j + Σ_even j R(x^j)/j).

The unsigned multiset construction gives the first equation. For the second, multiply the signed multiset factors over all child skeletons, substituting t=x^weight. In their logarithms, the coefficient of t^j is (p−q)/j for odd j and (p+q)/j for even j.

The ordinary-root construction counts P and Q themselves with positive sign, since their proper subtrees are smaller than d. In A the single placeholder contributes zero instead, which explains the correction 2x^d. In particular `[x^d](R−A)=2`.

## The exponential gap

Let ρ be the radius of convergence of R. It is positive, because encoding plane rooted trees by the up and down steps of a depth-first traversal bounds the count at order n by 4^(n−1).

For real 0<x<ρ, the first equation gives x≤R(x)exp(−R(x))≤1/e, so ρ<1. Differentiating gives (1−R)R' ≥ R/x > 0, hence R(x)<1. All sums over j≥2 converge for |x|<√ρ by comparison with a geometric series. So M=R(ρ) exists, is positive and at most 1, and the first equation holds at ρ by passage to the limit.

Define

    E(x) = Σ_odd j≥3 A(x^j)/j + Σ_even j≥2 R(x^j)/j.

The strict deficit at degree d gives A(ρ³)<R(ρ³). Therefore

    ρ exp(M+E(ρ)) < ρ exp(M+Σ_{j≥2} R(ρ^j)/j) = M.

By continuity, choose t with ρ<t<√ρ and t exp(M+E(t))<M. Let A_N be the truncation of A through degree N. Nonnegativity and the second recursion give, by induction from A_0=0,

    A_N(t) ≤ t exp(A_{N−1}(t)+E(t)) ≤ M.

The first inequality uses the leading factor x, so only degrees through N−1 of A enter. Hence A(t)<∞, without assuming analytic continuation of A.

## Removing the root

Let U_n count unlabelled unrooted trees and r_n=[x^n]R. Each unrooted tree contributes exactly one to the number of its vertex-rooted types plus edge-rooted types minus oriented-edge-rooted types.

To see this, insert a node in each edge and take the centre of the original tree, a vertex or an edge midpoint. Every noncentral vertex or midpoint marks the first incidence towards the centre. Conversely, each incidence has exactly one endpoint farther from the centre, and selecting an incidence is the same as orienting its edge by naming one endpoint. The correspondence respects all automorphisms, leaving just the central mark.

The identity holds with any weight F(Z) independent of the mark. Bound the three signed sums in absolute value.

- **Vertex roots.** The bound is [x^n]A.
- **Oriented edges.** Cut at the edge to get an ordered pair of rooted trees. The exchange argument applies to either side, even when a whole side is P or Q. The bound is [x^n]A².
- **Unordered pairs.** Different skeletons contribute products, and an identical pair contributes (c(S)²+N(S))/2 by the signed multiset calculation. The bound is `[x^n](A²+R(x²))/2`.

Hence the absolute unrooted sum is at most

    [x^n] (A + 3A²/2 + R(x²)/2) = O(t^(−n)).

Now U_n grows at exponential rate 1/ρ. Joining rooted trees of orders k and l under a new root gives r_{k+l+1}≥r_k r_l/2, as the two children are unordered. Thus r_{n−1}/2 is supermultiplicative for n≥2. Its nth root has a limit by the supermultiplicative lemma, or by decomposing n into blocks of fixed length with a remainder of size at least 2. The radius formula gives the limit 1/ρ. Finally r_n/n≤U_n≤r_n.

Dividing the sum bound by U_n gives O(θ^n) for any ρ/t<θ<1. ∎

## Limits of the result

The implied rate can be very slow, as the count at n=20 shows. [Explicit finite bounds](source/RATES.md) put the error probability within 0.0004 of one half at every n≥100,000,000, and give separate bounds for labelled trees.

## Further consequences

**Independence.** For any test h with |h|≤1, take F(z)=(h(z)−h(z⊕a))/2. The bound is uniform in h, so the law of Z differs from its translate by a by exponentially little in total variation. Averaging the law with its translate by (0,1) shows that m mod 2 is asymptotically a fair bit independent of the entire Grundy value, in total variation with exponential error. This holds whether or not the attainable Grundy values are bounded.

**Translations by Grundy values.** Every attainable Grundy value b supplies a translation (b,0). For nonzero b, choose a witness tree, root it at a special vertex and compare it with the same-size star. This gives (b,ε), composed if necessary with (0,1) by the triangle inequality. So averaging over any fixed finite subgroup of attainable values changes the law by exponentially little.

**Six bits.** By [Xu, Theorem 7.3](https://arxiv.org/pdf/2610.15145v1#page=15), every value 0 through 63 occurs. So the bottom six bits of g are asymptotically uniform jointly with m mod 2, and the chance of a first-player win is at least 63/64 minus an exponentially small error.

**The limit.** The attainable set G is an XOR group, by gluing at special vertices.

- If G is finite, the joint law tends exponentially to uniform on G times the parity bit.
- If G is infinite, any fixed Grundy value has vanishing probability, by averaging over arbitrarily large fixed finite subgroups.

So the first-player win probability always has a limit, equal to 1−1/|G| with 1/∞ read as zero. This does not settle Xu's unboundedness conjecture.

## Checks and commands

In `source/`, run `python3 -BS replay.py`. It does three things.

- It computes both gadget values using only the edge-orientation rules.
- It checks the two series through degree 60.
- It recovers the unrooted totals in Xu's Table 2 through n=20.

The series checks are consistency tests. The asymptotic conclusion is analytic.

The six-bit corollary uses Xu's reported finite witnesses, independently recomputed by [witness.cpp](source/witness.cpp) using Xu's path reduction. Build the checker in `source/` with `c++ -O2 -std=c++17 witness.cpp -o witness` and run `./witness`.

Use `python3 -BS bounds.py` for the quantitative inequalities.
