"""Replay the finite ingredients of README.md with python3 -BS replay.py."""


def grundy(n, edges):
    """Direct legal-play recursion. Every incident edge must be oriented
    for a vertex to be a sink or source. Leaf edges are always unplayable.
    """
    neighbors = [[] for _ in range(n)]
    for a, b in edges:
        neighbors[a].append(b)
        neighbors[b].append(a)
    assert sum(map(len, neighbors)) == 2 * (n - 1)
    internal = [(a, b) for a, b in edges if min(len(neighbors[a]), len(neighbors[b])) > 1]
    incident = [0] * n
    for i, (a, b) in enumerate(internal):
        incident[a] |= 1 << i
        incident[b] |= 1 << i
    # Extra unplayable bit encodes any pendant edge at a vertex.
    m = len(internal)
    for v in range(n):
        if any(len(neighbors[w]) == 1 for w in neighbors[v]):
            incident[v] |= 1 << m
    moves = []
    for i, (a, b) in enumerate(internal):
        for tail, head, digit in [(a, b, 1), (b, a, 2)]:
            moves.append((1 << i, tail, head, digit * 3**i))
    incoming = [0] * n
    outgoing = [0] * n
    cache = bytearray([255]) * (3**m)

    def value(used, index):
        if cache[index] != 255:
            return cache[index]
        options = 0
        for bit, tail, head, inc in moves:
            if used & bit:
                continue
            if outgoing[tail] | bit == incident[tail] or incoming[head] | bit == incident[head]:
                continue
            outgoing[tail] |= bit
            incoming[head] |= bit
            options |= 1 << value(used | bit, index + inc)
            outgoing[tail] ^= bit
            incoming[head] ^= bit
        g = 0
        while options & (1 << g):
            g += 1
        cache[index] = g
        return g

    return m, value(0, 0)


def check_gadgets():
    edges = []
    for first, end in zip((1, 3, 7), (2, 6, 14)):
        edges.append((0, first))
        edges.extend((i, i + 1) for i in range(first, end))
    # Root the spider at vertex 1 and the star at vertex 0.
    star = [(0, i) for i in range(1, 15)]
    assert (1, 2) in edges and (0, 1) in star
    assert grundy(15, edges) == (11, 0)
    assert grundy(15, star) == (0, 0)
    print("15-vertex gadgets (markable edges, Grundy): spider (11, 0), star (0, 0)")


def check_series(N):
    # R = x exp(sum_j R(x^j)/j)
    # B = A + 2x^15 = x exp(sum_odd A(x^j)/j + sum_even R(x^j)/j)
    # Apply the logarithmic derivative to R/x and B/x.
    R, A, B, CR, CB = ([0] * (N + 1) for _ in range(5))
    for n in range(1, N + 1):
        if n == 1:
            R[n] = B[n] = 1
        else:
            for seq, coeff in ((R, CR), (B, CB)):
                q, r = divmod(sum(coeff[k] * seq[n-k] for k in range(1, n)), n - 1)
                assert r == 0
                seq[n] = q
        A[n] = B[n] - 2 * (n == 15)
        assert 0 <= A[n] <= R[n]
        for j in range(1, N // n + 1):
            CR[j*n] += n * R[n]
            CB[j*n] += n * (A[n] if j % 2 else R[n])
    assert R[15] - A[15] == 2 and R[16] - A[16] == 2
    unrooted = []
    for n in range(1, 21):
        sq = sum(R[k] * R[n-k] for k in range(1, n))
        diag = 0 if n % 2 else R[n//2]
        assert (sq - diag) % 2 == 0
        unrooted.append(R[n] - (sq - diag) // 2)
    assert sum(unrooted[1:11]) == 435
    assert unrooted[11:] == [551, 1301, 3159, 7741, 19320, 48629, 123867, 317955, 823065]
    print("Unrooted counts agree with Xu Table 2 through n=20.")
    print("Signed and ordinary rooted coefficients checked through", N)
    print("R[15], A[15] =", R[15], A[15])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to keep assertions enabled.")
    check_gadgets()
    check_series(60)
