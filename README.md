# Games on trees and paths

A parity limit for the Game of Cycles on unlabelled trees and a periodicity theorem for Node-Kayles on graphs with a growing path.

Steven Hou · December 18, 2026 · [Game Theory Suite](https://stevehou.com/work/game-theory/2026-12-18) · [All repositories](https://github.com/Steve8323/game-theory-suite) · [Research process](https://github.com/Steve8323/game-theory-suite/blob/main/method.md)

### [When the parity rule fails in the Game of Cycles](cycles/paper.md)

At 20 vertices the parity rule fails less than once in a thousand. On uniformly sampled unlabelled trees its error converges exponentially to ½.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/cycles) · [PDF](cycles/paper.pdf) · [Source](cycles/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd cycles && cd source && python3 -BS replay.py && python3 -BS bounds.py)
```

### [Counting winning moves in Node-Kayles on a growing path](kayles/paper.md)

As the path grows, each fixed value test eventually repeats. The number of winning moves becomes affine on each residue class.

[Web paper](https://stevehou.com/work/game-theory/2026-12-18/kayles) · [PDF](kayles/paper.pdf) · [Source](kayles/source/)

From the repository root, run the following in a POSIX shell.

```sh
(cd kayles && python3 -BS source/handle.py)
```

These are AI-assisted research preprints with internal checks. The papers identify earlier work and state the scope of the contributions. Neither publication priority nor external peer review is claimed.

## Reproduction

Use Python 3.12 with assertions enabled. Some checks use a C11 or C++17 compiler with Clang or GCC extensions and Node.js 22 or later. Individual papers give the exact requirements. Commands above test the main certificates. Larger table rebuilds, optional solvers and independent comparisons are documented separately where applicable. Checks on sample inputs do not certify the infinite induction steps. Those require the proofs.

To check the files on macOS, run `shasum -a 256 -c SHA256SUMS` from this repository. On Linux use `sha256sum -c SHA256SUMS`.

## Reuse

See [LICENSE](LICENSE) for the MIT software license and CC BY 4.0 terms for the text and original data. Please cite the specific paper and revision you used.
