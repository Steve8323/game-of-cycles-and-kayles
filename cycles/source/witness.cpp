// Three-leg Game of Arrows, M. Xu arXiv:2610.15145v1, Theorem 4.3,
// Proposition 6.1, Table 4.  Inputs count markable edges, excluding pendants.
// c++ -O2 -std=c++17 witness.cpp -o witness
// ./witness              verifies all witnesses, one at a time
// ./witness x y z        prints g(S(x,y,z)) as an integer
#include <cstdio>
#include <cstdlib>
#include <cstdint>

// A leg of original length L has codes 2*h + d, 0 <= h < L,
// when h edges remain attached and the first arrow points in direction
// d (0 inward, 1 outward). At h=0 that arrow meets the centre.
// Code 2*L denotes an untouched leg. Every move lowers exactly one code.
constexpr int LIMIT = 256;
constexpr int WIDTH = 2 * LIMIT + 1;
struct Cut {
    int drop;      // difference in the flat table index
    int heap;      // detached run's Grundy value
};
struct Leg {
    int length;
    int count[WIDTH];
    Cut cut[WIDTH][WIDTH];
};
static Leg legs[3];

// near and far are 0 inward, 1 outward, 2 free.
static int run(int h, int near, int far) {
    if (!h) return 0;
    if ((near == 2) != (far == 2)) return h;
    return (h & 1) ^ (near != far);
}

static void prepare(Leg& leg, int length, int stride) {
    leg.length = length;
    for (int code = 0; code <= 2 * length; ++code) {
        int h = code / 2, far = h == length ? 2 : code % 2;
        int& n = leg.count[code];
        n = 0;
        for (int j = 1; j <= h; ++j) {
            for (int d = 0; d <= 1; ++d) {
                if (j == h && far != 2 && d != far) continue;
                int next = 2 * (j - 1) + d;
                leg.cut[code][n++] = {(code - next) * stride, run(h - j, d, far)};
            }
        }
    }
}

static int compute(int x, int y, int z) {
    const int X = 2*x+1, Y = 2*y+1, Z = 2*z+1;
    const int size = X*Y*Z;
    if (size > 15000000) {
        std::fprintf(stderr, "Exceeds the fifteen-million-state replay limit.\n");
        std::exit(2);
    }
    prepare(legs[0], x, Y*Z);
    prepare(legs[1], y, Z);
    prepare(legs[2], z, 1);
    auto* g = new std::uint16_t[size];
    // There are at most 2*(x+y+z) options. Tag seen values by index+1.
    constexpr int bound = 6 * LIMIT;
    int seen[bound+1] = {};
    int index = 0;
    for (int a = 0; a < X; ++a)
    for (int b = 0; b < Y; ++b)
    for (int c = 0; c < Z; ++c, ++index) {
        int codes[] = {a,b,c};
        int status = 0, attached = 0;
        for (int code : codes) {
            if (code < 2) status |= 1 << code;
            else ++attached;
        }
        // N1-N3: both directions free the centre. With one leg and one
        // direction at the centre, the remaining edge must point oppositely.
        if (status == 3 || attached <= 1) {
            int nim = 0;
            int near = status == 3 ? 2 : (status == 1 ? 1 : 0);
            for (int i = 0; i < 3; ++i) {
                int h = codes[i]/2;
                if (h) nim ^= run(h, near, h == legs[i].length ? 2 : codes[i]%2);
            }
            g[index] = nim;
            continue;
        }
        for (int i = 0; i < 3; ++i) {
            const Leg& leg = legs[i];
            int code = codes[i];
            for (int k = 0; k < leg.count[code]; ++k) {
                Cut move = leg.cut[code][k];
                int option = move.heap ^ g[index - move.drop];
                if (option <= bound) seen[option] = index+1;
            }
        }
        int mex = 0;
        while (seen[mex] == index+1) ++mex;
        g[index] = mex;
    }
    int answer = g[size-1];
    delete[] g;
    return answer;
}

static int length(const char* s) {
    char* end = nullptr;
    long val = std::strtol(s, &end, 10);
    if (*end || val < 1 || val > LIMIT) {
        std::fprintf(stderr, "Lengths must be integers in [1, %d].\n", LIMIT);
        std::exit(2);
    }
    return int(val);
}

int main(int argc, char** argv) {
    if (argc == 4) {
        std::printf("%d\n", compute(length(argv[1]), length(argv[2]), length(argv[3])));
        return 0;
    }
    if (argc != 1) {
        std::fprintf(stderr, "Usage: %s [x y z]\n", argv[0]);
        return 2;
    }
    const int witnesses[][4] = {
        // Values through 24, plus 26-28, 30 and 32 from Xu Table 4.
        // Other nonzero entries are examples found with scan.cpp.
        {1,3,7,0}, {1,1,1,1}, {3,4,7,2}, {2,3,9,3}, {5,8,9,4},
        {2,5,21,5}, {5,9,10,6}, {9,14,16,7}, {7,12,19,8}, {9,14,17,9},
        {7,13,18,10}, {11,26,29,11}, {7,23,28,12}, {13,24,29,13},
        {7,29,34,14}, {21,24,39,15}, {13,44,51,16}, {15,27,36,17},
        {13,45,48,18}, {15,34,37,19}, {40,45,87,20}, {15,84,85,21},
        {25,48,59,22}, {21,58,77,23}, {12,25,31,24}, {43,162,181,25},
        {21,53,64,26}, {17,86,87,27}, {23,49,62,28}, {25,148,161,29},
        {39,101,116,30}, {44,167,201,31}, {17,90,95,32}, {26,121,135,33},
        {29,151,156,34}, {26,153,167,36}
    };
    for (const auto& w : witnesses) {
        int value = compute(w[0], w[1], w[2]);
        std::printf("%d %d %d %d\n", w[0], w[1], w[2], value);
        if (value != w[3]) {
            std::fprintf(stderr, "Expected %d.\n", w[3]);
            return 1;
        }
    }
    return 0;
}
