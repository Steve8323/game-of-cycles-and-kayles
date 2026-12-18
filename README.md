# Games on trees and paths

The Game of Cycles parity rule fails with probability 1/2 + O(θ^n) on random unlabelled trees. Node-Kayles winning-move counts are eventually affine on residue classes as an attached path grows.

Steven Hou · December 18, 2026 · [Game Theory Suite](https://stevehou.com/work/game-theory/2026-12-18) · [All repositories](https://github.com/Steve8323/game-theory-suite) · [Research process](https://github.com/Steve8323/game-theory-suite/blob/main/method.md)

### [The Game of Cycles parity rule is a coin flip on large trees](cycles/paper.md)

On uniform random unlabelled n-vertex trees, predicting a second-player win exactly when the non-pendant edge count is even fails with probability 1/2 + O(θ^n), θ < 1.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/cycles) · [PDF](cycles/paper.pdf) · [Source](cycles/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd cycles && cd source && python3 -BS replay.py && python3 -BS bounds.py)
```

### [Counting the winning moves in Node-Kayles as a path grows](kayles/paper.md)

Attach an h-vertex path to any fixed finite graph. In Node-Kayles the number of winning first moves is eventually affine in h on each residue class of a computable period.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/kayles) · [PDF](kayles/paper.pdf) · [Source](kayles/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd kayles && python3 -BS source/handle.py)
```

## Status

These are AI-assisted research preprints with internal checks. Each paper identifies earlier work and states the scope of its contribution. Neither publication priority nor external peer review is claimed.

## Reproduction

Use Python 3.12 with assertions enabled. Some checks use a C11 or C++17 compiler with Clang or GCC extensions and Node.js 22 or later. Each paper gives its exact requirements. The commands given for each paper test the main certificates. Larger table rebuilds, optional solvers and independent comparisons are documented separately where applicable. Checks on sample inputs do not certify the infinite induction steps. Those require the proofs.

To check the files on macOS, run `shasum -a 256 -c SHA256SUMS` from this repository. On Linux use `sha256sum -c SHA256SUMS`.

## Reuse

See [LICENSE](LICENSE) for the MIT software license and CC BY 4.0 terms for the text and original data. Please cite the specific paper and revision you used.
