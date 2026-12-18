# Counting winning moves in Node-Kayles on a growing path

**Abstract.** Attach a path to a fixed graph and let the path grow. The winner eventually repeats, even without assuming that all Grundy values are bounded. The number of winning moves may keep growing. On each residue class of a computable period the count eventually increases by a fixed amount at every step of that period. The proof records exactly those bits of information that can affect a specified target value.

## 1. The game and the theorem

Fix any finite simple graph with a distinguished vertex 0. Attach h new vertices in a path 0–v₁–…–vₕ. A player chooses a remaining vertex, deleting it and its neighbors. Last move wins.

* The winner is eventually periodic in h. More generally, for each fixed nonnegative integer b, equality of the Grundy value to b is eventually periodic. This covers the outcome alongside any fixed independent finite impartial normal-play game.
* The number of winning first moves is eventually an affine function on each residue class of a computable period. One can always select a winning opening, when one exists, in the fixed graph or a bounded distance from one of the two ends of the path. The bound may depend on the graph.
* The method also counts openings to any fixed target b. It needs no bound on the actual Grundy values.

[Songsuwan, §3](https://arxiv.org/pdf/2512.24221v2#page=11) gives the rooted-tree recurrence, a 122-entry check in Theorem 3.1 and a finite-state argument under boundedness in Theorem 3.2. We adapt these below. The question about an initial run of ones in a branching sequence, part of [Conjecture 3](https://arxiv.org/pdf/2512.24221v2#page=14), concerns full values for level-regular trees. See also [Schubr's work on period 34 in trees](https://research.luminaryoddities.org/all-research?edition=1&paper=ordered-gaps-and-period-34-in-node-kayles-on-rooted-trees). The new step here is to preserve each fixed value test even when larger values are replaced by one symbol. This also makes it possible to count the openings to the target. It leaves both boundedness of the whole sequence and the proposed universal period of 34 unresolved.

## 2. A corner of a grid

At a certain path length only one vertex out of 297 wins. Make the path 34 vertices longer and two vertices win. Each new group of 34 adds one more choice. In another infinite family, a single winning move remains the only choice forever.

Use the ordinary rectangular grid with three columns and four rows, adjacent along sides. Attach the path at a corner. The complete list of path lengths h at which the second player wins is

    0, 4, 8, 13, 18, 42, 47, 52, 76, 81, 86, 115, 149, 183, 217, 251.

For h≥252 set i=(h−252) mod 34. Use entry i, indexing from zero, in this table. Positive numbers j denote vⱼ. Nonpositive entries −u denote vertex u of the grid, numbered 0 to 11 in row-major order from the attachment corner.

    i =  0…16     0   0 −10   9  34  −7  13  −1  −1   2  −4  −9  −1  −1  12  −2   0
    i = 17…33   −10 −10  −2   0  −1  −1   9   7   3  −1  −1  41  11  −4  −4  −6 199

Four classes give stricter results. For every integer k≥0 the following lists of winning openings are exhaustive.

| Number of new vertices | All winning moves |
|---|---|
| 256+34k | v₃₄ only |
| 271+34k | grid vertex 2 only |
| 280+34k | v₄₁ only |
| 285+34k | vⱼ for j=199, 233, …, 199+34k |

At h=285, just one of the 297 vertices wins. At h=319 there are two. The recurrence below also gives every winning opening at smaller lengths and supports optimal play after the first move.

For a complete count beyond the transient, write h = 421 + 34m + i with m ≥ 0 and 0 ≤ i < 34. The number of winning openings is A[i] + m B[i]. Read the arrays below from index zero.

    A =  5 25 51 29  3  1 23 12  5  8 19 36 22  7 15 29 43
        25 61  6  1  2 41 31 13  6 24 42 22  1 22 70 37  4

    B =  1  2  4  2  0  0  1  0  0  0  1  2  1  0  1  2  3
         2  3  0  0  0  2  1  1  0  1  2  1  0  1  4  2  0

For instance h = 421 is the fifth member of the family starting at 285. The formula gives five moves, beginning at v₁₉₉ and ending at v₃₃₅.

## 3. Proof for arbitrary graphs

Write ⊕ for bitwise XOR. The Grundy value g of a finite impartial game is the least nonnegative integer absent among its option values (mex). A sum of independent games has value equal to the XOR of the values. Value zero is losing.

Let p(n) denote the value of a path with n vertices, p(−1)=p(0)=0. Compute p(n) as the mex of p(j−2)⊕p(n−j−1) over 1≤j≤n. The path result p(n+34)=p(n) for n≥52 and p(n)<16 is also checked directly. Compute through 176. In comparing a longer length H≥177 to H−34, a split at j has two raw indices of sum H−3. At least one is ≥86 and can be reduced by 34. Conversely in a split of the shorter path at least one index is ≥52 and can be increased by 34. These shifts preserve the option values by induction, including splits with the other index −1. The finite prefix and mex prove both assertions.

Keep all residual induced subgraphs X of the fixed graph obtained by moves retaining vertex 0, including any disconnected components. There are finitely many. Write t_X(h) for the value with the path attached. At h=0 use g(X). For h≥1 use mex on the following list, with N[i] the closed neighborhood in X and Y=X−N[i].

| Move | Option value |
|---|---|
| 0 | g(Y) ⊕ p(h−1) |
| A neighbor i of 0 in X | g(Y) ⊕ p(h) |
| Another i in X | t_Y(h) |
| v₁ | g(X−{0}) ⊕ p(h−2) |
| vⱼ for 2≤j≤h | t_X(j−2) ⊕ p(h−j−1) |

Each identity follows by separating components after deleting the selected vertex and its neighbors. At the same h process smaller X first. This also lets one calculate replies in any subsequent position by splitting off detached paths, or using g on a finite residual graph.

### Keep just the values that can matter

Choose a power of two K≥16 larger than the target b. Replace every entry t by min(t,K). An unknown value ≥K, XORed with any path value, stays ≥K. Moves to detached graphs can use their exact fixed values. Hence the set of options below K is determined exactly, and its mex capped at K equals min(t_X(h),K). This is the step that removes the boundedness assumption.

For h≥55 write r=j−2 in the last row. For each X retain

* the entries at r=h−54,…,h−1,
* for each residue modulo 34, the set of entries below K seen at indices 0≤r≤h−55 in that residue,
* the phase h mod 34.

For the older indices p(h−r−3) is periodic, so a set suffices. The newer entries are read individually through r=h−2. All isolated path terms in the first four rows are in their periodic regime. Shift the window one place and add its outgoing entry to the relevant set. This gives a deterministic transition on a finite set. Iterating to the first repeated state supplies an effective threshold and period. There is no claim of a small state space.

### How many openings win?

Take a common period P divisible by 34 and a common onset R for all clipped t_X. Each graph vertex and v₁ contributes an eventually periodic indicator for hitting b. For j≥2 split the indices into r<R, suffix s=h−r−3<52, and the middle with both r≥R and s≥52. For large h the two end regions are disjoint, have bounded length and contribute periodic counts. In the middle, for fixed h mod P, the successful r are a union of residue classes modulo P. Increasing h by P adds a complete block of P indices and preserves the previous indicators. On each phase the count therefore increases by a fixed nonnegative integer. A successful class in the middle has a representative in [R,R+P−1] once the interval is long enough. This proves the count and the bounded-distance claims.

## 4. Finite certificates of full values in three examples

The [checker](source/handle.py) uses K=32 and computes through H=520. If every clipped sequence agrees with its 34-shift throughout [R,R+121] wherever both indices are in that window, the agreement continues forever.

To see this, compare h≥R+122 to h−34 using induction first on h and then on graph size. Core and v₁ moves agree by induction and path periodicity. In a split r+s=h−3, either r≥R+34 or s≥86, as otherwise the sum is at most R+118. Reduce the corresponding index by 34. For the reverse inclusion the shorter split has r+s=h−37≥R+85, so r≥R or s≥52, and the appropriate index can be increased by 34. Thus all low options agree. None of the computed entries reaches 32. This proves full periodicity for these particular graphs.

| Graph, root | Residual graphs | Common R | Largest value across residuals | First index of final cycle on original graph | Least period |
|---|---:|---:|---:|---:|---:|
| Petersen, vertex 0 in the code | 17 | 311 | 15 | 119 | 34 |
| 3×3 grid, corner | 21 | 394 | 18 | 394 | 34 |
| 3×4 grid, corner | 64 | 373 | 24 | 335 | 34 |

The least period is checked against all divisors of 34 and the onset extended backwards as far as equality allows. For example, the final cycle on 3×4 starting at 335 is `6HDI48KGE8H194LBI44CLKKN1IHGOB2J9O`, with A=10 through O=24. There is no zero. The checker lists all earlier zeros and also cross-checks h=0 through 7 by direct unrestricted play on explicit graphs.

The recommended openings in Section 2 are checked from 252 through 520. After 373, every indicated move repeats its option value at a shift of 34, since the surviving grid state is periodic or the indicated fixed path cut has periodic suffix. For counts in every class, use h = 421 through 454 as representatives. When going to h+34 keep j≤h−53 unchanged and move the last 53 path choices out by 34. Those last prefixes are in the periodic part. The new 34 choices j=h−52,…,h−19 have a periodic prefix and fixed suffix lengths 85 down to 52. Their successful offsets repeat at each shift. The number of successful new choices is B[i], while A[i] counts the winning moves in the representative. The checker finds no new choice in the three singleton classes and exactly j=h+34−86 in the fourth. All old successful path positions there are ≤h−53, so they stay fixed. Induction proves the four lists.

Thus in the first example of Section 2 a winning move can be found from the table without solving a new game, and the count of all winning moves takes one division and one table lookup.

## 5. Extension to a path joining two graphs

Let A and B be arbitrary fixed rooted graphs joined by h new path vertices between the two roots. Suppose all root-preserving residuals of **one side**, say A, have bounded one-ended sequences. No assumption is needed at B. Then each fixed target test for the joined graph is eventually periodic, and the number of moves to that target is eventually affine per residue. In particular one may join any of the three example graphs above to any fixed rooted graph B. This relaxes the two-sided hypothesis in [Songsuwan, Theorem 3.3](https://arxiv.org/pdf/2512.24221v2#page=13) for outcome tests. It gives no specific universal period for them.

Choose K a power of two above the target, all values of the one-ended A residuals, every isolated fixed subgraph value on either side and 15. The one-ended A sequences are now periodic in full, and each B sequence clipped at K is periodic, both in the eventual sense. If the bound on A is not supplied one can double the cutoff and iterate its finite state to recurrence until no clipped entry hits the ceiling. The hypothesis guarantees termination.

For h large, a path move at vⱼ leaves value t_A(j−2) ⊕ t_B(h−j−1), using t_X(−1)=g(X−{root}). The first operand is below K, so membership at each value below K uses only the clipped second operand. The two end regions and periodic middle give eventual periodicity of existence and affine counts, exactly as above. A graph move deleting a root leaves a fixed subgraph and a one-ended sequence from the other side with h or h−1 vertices. These give periodic low tests too. A graph move retaining the root goes to a smaller pair of residuals with the same path. Keep disconnected pieces in the residuals, as before. Induction on the combined core size and clipped mex now give every low test on the joined graph and the asserted counts.

## 6. Reproduction and limits

From this article’s directory run

```sh
python3 -BS source/handle.py
```

The [program](source/handle.py) uses Python’s standard library. It builds the paths and the root-preserving residuals, verifies the finite windows, checks the recommended openings and prints both count arrays. The [transcript](source/verified.log) gives the losing lengths before each final cycle and the complete cycle for each example. The program also checks how the entire set of successful choices changes under each of the 34 representative shifts.

The finite-state proof in Section 3 supplies a general algorithm for each fixed value test. The example code takes the faster route of checking the 34-shift directly. A graph that fails its chosen cutoff or window needs a separate calculation. The theorem does not imply that this particular period works for every graph.
