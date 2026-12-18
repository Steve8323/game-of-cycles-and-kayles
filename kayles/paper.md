# Counting the winning moves in Node-Kayles as a path grows

Attach a path of h new vertices to any fixed finite graph and play Node-Kayles. On each residue class of h modulo a computable period, the number of winning first moves is eventually an affine function of h, with no bound assumed on the Grundy values.

## The game and the result

Fix a finite simple graph with a distinguished vertex 0 and attach h new vertices in a path 0–v₁–…–vₕ. A player chooses a remaining vertex and deletes it together with its neighbors. The last player to move wins.

Write ⊕ for bitwise XOR. The Grundy value g of a finite impartial game is the least nonnegative integer absent among its option values (mex). A sum of independent games has the XOR of their values. Value zero is losing for the player to move.

**Theorem.** Fix the graph and a nonnegative integer b. Then the following hold.

1. Whether the Grundy value equals b is eventually periodic in h. With b=0 this gives the winner. A general b gives the outcome alongside any fixed independent finite impartial normal-play game.
2. The number of first moves to a position of value b is eventually affine on each residue class of a computable period. With b=0 these are the winning first moves.
3. When such a move exists, one can be chosen in the fixed graph or within a bounded distance of one of the two ends of the path. The bound may depend on the graph and on b.

[Songsuwan, §3](https://arxiv.org/pdf/2512.24221v2#page=11) gives the rooted-tree recurrence, a 122-entry check in Theorem 3.1 and a finite-state argument under boundedness in Theorem 3.2. We adapt all three. The question about an initial run of ones in a branching sequence, part of [Conjecture 3](https://arxiv.org/pdf/2512.24221v2#page=14), concerns full values for level-regular trees. See also [Schubr's work on period 34 in trees](https://research.luminaryoddities.org/all-research?edition=1&paper=ordered-gaps-and-period-34-in-node-kayles-on-rooted-trees). The new step is to preserve each fixed value test when all values ≥K are replaced by one symbol, where K is a power of two that is at least 16 and exceeds b. This also allows counting the moves to the target. Boundedness of the whole sequence and the proposed universal period of 34 stay unresolved.

## A corner of a grid

Take the rectangular grid with three columns and four rows, adjacent along sides, and attach the path at a corner. Number the grid vertices 0 to 11 in row-major order from that corner.

At h=285 exactly one of the 297 vertices wins. At h=319 two win, and each further 34 path vertices add one more. In other families a single winning move stays the only one forever. For every integer k≥0 these lists are exhaustive.

| Number of new vertices | All winning moves |
|---|---|
| 256+34k | v₃₄ only |
| 271+34k | grid vertex 2 only |
| 280+34k | v₄₁ only |
| 285+34k | vⱼ for j=199, 233, …, 199+34k |

The second player wins at exactly these lengths h.

    0, 4, 8, 13, 18, 42, 47, 52, 76, 81, 86, 115, 149, 183, 217, 251.

For h≥252 set i=(h−252) mod 34 and read entry i, indexed from zero, for a winning move. A positive j denotes vⱼ. A nonpositive entry −u denotes grid vertex u.

    i =  0…16     0   0 −10   9  34  −7  13  −1  −1   2  −4  −9  −1  −1  12  −2   0
    i = 17…33   −10 −10  −2   0  −1  −1   9   7   3  −1  −1  41  11  −4  −4  −6 199

For the full count, write h = 421 + 34m + i with m ≥ 0 and 0 ≤ i < 34. The number of winning openings is A[i] + m B[i], with both arrays read from index zero.

    A =  5 25 51 29  3  1 23 12  5  8 19 36 22  7 15 29 43
        25 61  6  1  2 41 31 13  6 24 42 22  1 22 70 37  4

    B =  1  2  4  2  0  0  1  0  0  0  1  2  1  0  1  2  3
         2  3  0  0  0  2  1  1  0  1  2  1  0  1  4  2  0

For instance h = 421 is the fifth member of the family starting at 285, and the formula gives five moves, from v₁₉₉ to v₃₃₅. The recurrence below also gives every winning opening at smaller lengths and supports optimal play after the first move.

## A shorter graph and a free path

A move at vⱼ with j≥2 splits the position into a shorter copy of the same problem and a free path, while a move at v₁ removes the root and leaves a fixed graph and a free path. Free paths have values below 16 that repeat with period 34 from n=52 on. If the attached sequences were bounded, a finite window of past values would drive everything. The proof assumes no bound, and whether one always exists remains open here.

The remedy is to forget how large a large value is. Pick a power of two K above the target and above 15, and record every value ≥K as the single symbol K. XOR with a path value changes only the bits below 16, so a large value stays large and can never produce an option below K. The small options are therefore known exactly, and so is the mex up to K. The clipped sequence obeys a finite-state rule and must cycle. Counting then reduces to a bounded region at each end of the path and a periodic middle, which gains one full period of candidates each time h grows by the period.

## Proof

### Paths

Let p(n) be the value of a path with n vertices, with p(−1)=p(0)=0. Then p(n) is the mex of p(j−2)⊕p(n−j−1) over 1≤j≤n.

**Lemma.** p(n)<16 for all n, and p(n+34)=p(n) for n≥52.

Compute through n=176 and check both claims directly. For H≥177 compare H with H−34. A split of the longer path at j has raw indices summing to H−3, so at least one is ≥86 and can be reduced by 34. A split of the shorter path has at least one index ≥52, which can be increased by 34. By induction these shifts preserve the option values, including splits whose other index is −1. The two option sets coincide, so the mex agrees and stays below 16.

### The recurrence

Consider all residual induced subgraphs X of the fixed graph obtained by moves that retain vertex 0, keeping any disconnected components. There are finitely many. Let t_X(h) be the value of X with the path attached, so t_X(0)=g(X). For h≥1, t_X(h) is the mex of the following options, where N[i] is the closed neighborhood of i in X and Y=X−N[i].

| Move | Option value |
|---|---|
| 0 | g(Y) ⊕ p(h−1) |
| A neighbor i of 0 in X | g(Y) ⊕ p(h) |
| Another i in X | t_Y(h) |
| v₁ | g(X−{0}) ⊕ p(h−2) |
| vⱼ for 2≤j≤h | t_X(j−2) ⊕ p(h−j−1) |

Each line follows by separating components after deleting the chosen vertex and its neighbors. At a given h, process smaller X first. Replies in any later position are computed the same way, by splitting off detached paths or using g on a finite residual graph.

### Clipping

Choose a power of two K≥16 with K>b, and replace every entry t by min(t,K). An unknown value ≥K, XORed with a path value, stays ≥K. Moves to detached graphs use exact fixed values. Hence the set of options below K is determined exactly by the clipped data, and its mex capped at K equals min(t_X(h),K).

### A finite state

For h≥55 write r=j−2 in the last row, so the suffix is s=h−r−3. For each X retain three things.

* The clipped entries at r=h−54,…,h−1.
* For each residue modulo 34, the set of entries below K seen at indices 0≤r≤h−55 in that residue.
* The phase h mod 34.

For the older indices s≥52, so p(s) depends only on the phase and the residue of r, and a set of values suffices. The newer entries are read individually through r=h−2. All isolated path terms in the first four rows are in their periodic regime. The state thus determines every clipped t_X(h). To advance, shift the window one place and add the outgoing entry to its residue set only if it is below K. This is a deterministic transition on a finite set, and iterating to the first repeated state supplies an effective threshold and period. We claim no small state space.

Since b<K, the clipped sequence decides whether t_X(h)=b. That proves part 1.

### Counting

Take a common onset R and a common period P divisible by 34 for all clipped t_X. Each graph vertex, and v₁, contributes an eventually periodic indicator for hitting b. For j≥2, split the indices into three regions.

* The near end, r<R.
* The far end, s<52.
* The middle, with r≥R and s≥52.

For large h the two end regions are disjoint, have bounded length and contribute periodic counts. In the middle, min(t_X(r),K) and p(s) are periodic, which is all the test for b uses, so for fixed h mod P the successful r form a union of residue classes modulo P. Increasing h by P adds a complete block of P indices and preserves the earlier indicators. On each phase the count therefore increases by a fixed nonnegative integer, which proves part 2.

For part 3, a successful move outside the middle lies in the graph or within a bounded distance of a path end. A successful class in the middle has a representative in [R,R+P−1] once the interval is long enough. ∎

## Full periodicity in three examples

The [checker](source/handle.py) uses K=32 and computes through H=520. Its criterion is that if every clipped sequence agrees with its 34-shift throughout [R,R+121], wherever both indices lie in that window, the agreement continues forever.

To see this, compare h≥R+122 with h−34, by induction on h and then on graph size. Core and v₁ moves agree by induction and path periodicity. In a split r+s=h−3, either r≥R+34 or s≥86, since otherwise the sum is at most R+118. Reduce that index by 34. Conversely, the shorter split has r+s=h−37≥R+85, so r≥R or s≥52, and that index can be increased by 34. All low options agree. No computed entry reaches 32, so the three full sequences are eventually periodic.

| Graph, root | Residual graphs | Common R | Largest value across residuals | First index of final cycle on original graph | Least period |
|---|---:|---:|---:|---:|---:|
| Petersen, vertex 0 in the code | 17 | 311 | 15 | 119 | 34 |
| 3×3 grid, corner | 21 | 394 | 18 | 394 | 34 |
| 3×4 grid, corner | 64 | 373 | 24 | 335 | 34 |

The least period is checked against all divisors of 34, and the onset is extended backwards as far as equality allows. The final 3×4 cycle starting at 335 is `6HDI48KGE8H194LBI44CLKKN1IHGOB2J9O`, with A=10 through O=24. It contains no zero. The checker lists all earlier zeros and cross-checks h=0 through 7 by direct unrestricted play on explicit graphs.

### The grid tables

The recommended openings are checked from 252 through 520. After 373 every indicated move repeats its option value at a shift of 34, since the surviving grid state is periodic or the fixed path cut has a periodic suffix.

For the counts, use h = 421 through 454 as representatives. Passing to h+34, keep the choices j≤h−53 unchanged and move the last 53 path choices out by 34. Their prefixes are in the periodic part. The 34 new choices j=h−52,…,h−19 have a periodic prefix and fixed suffix lengths 85 down to 52, so their successful offsets repeat at each shift. B[i] is the number of successful new choices, and A[i] counts the winning moves in the representative.

The checker finds no new choice in the three singleton classes and exactly j=h+34−86 in the fourth. All old successful path positions there are ≤h−53, so they stay fixed. Induction proves the four lists.

## A path joining two graphs

Let A and B be arbitrary fixed rooted graphs joined by h new path vertices between the roots. Suppose all root-preserving residuals of one side, say A, have bounded one-ended sequences. Nothing is assumed about B. Then each fixed target test for the joined graph is eventually periodic, and the number of moves to that target is eventually affine per residue. In particular, any of the three example graphs can be joined to any fixed rooted graph B. This relaxes the two-sided hypothesis in [Songsuwan, Theorem 3.3](https://arxiv.org/pdf/2512.24221v2#page=13) for outcome tests. It gives no specific universal period for them.

Choose K a power of two above the target, all values of the one-ended A residuals, every isolated fixed subgraph value on either side, and 15. The one-ended A sequences are then eventually periodic in full, and each B sequence clipped at K is eventually periodic. If the bound on A is not supplied, double the cutoff and iterate the finite state to recurrence until no clipped entry hits the ceiling. The hypothesis guarantees termination.

For large h, a move at vⱼ leaves value t_A(j−2) ⊕ t_B(h−j−1), using t_X(−1)=g(X−{root}). The first operand is below K, so membership at each value below K uses only the clipped second operand. Two end regions and a periodic middle give periodic existence and affine counts as before. A graph move deleting a root leaves a fixed subgraph and a one-ended sequence from the other side with h or h−1 vertices, which gives periodic low tests. A graph move retaining the root leads to a smaller pair of residuals on the same path, with disconnected pieces kept. Induction on the combined core size, with the clipped mex, gives every low test and the counts.

## Reproduction and limits

From this article's directory run

```sh
python3 -BS source/handle.py
```

The [program](source/handle.py) uses only Python's standard library. It builds the paths and the root-preserving residuals, verifies the finite windows, checks the recommended openings and prints both count arrays. It also checks how the entire set of successful choices changes under each of the 34 representative shifts. The [transcript](source/verified.log) gives the losing lengths before each final cycle and the complete cycle for each example.

The finite-state proof supplies a general algorithm for each fixed value test. The example code takes the faster route of checking the 34-shift directly. A graph that fails its chosen cutoff or window needs a separate calculation. The theorem does not imply that period 34 works for every graph.
