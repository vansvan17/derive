import random
from math import comb
P = 998244353
def fmt(plans):
    lines = [str(len(plans))]
    for p in plans:
        lines.append(str(len(p)))
        lines.extend('%d %d' % c for c in p)
    return '\n'.join(lines) + '\n'
def small(rng):
    return fmt([[(rng.randint(0, 12), rng.randint(0, 13)) for _ in range(rng.randint(1, 4))] for _ in range(rng.randint(1, 4))])
def brute(text):
    t = list(map(int, text.split())); pos = 1; out = []
    for _ in range(t[0]):
        g = t[pos]; pos += 1; v = 1
        for j in range(g):
            n, k = t[pos], t[pos + 1]; pos += 2
            v *= comb(n, k) if k <= n else 0                  # exact big integers
        out.append(str(v % P))
    return '\n'.join(out)
def tests():
    rng = random.Random(9); N = 10**6; out = []
    out.append(fmt([[(5, 2), (4, 1)], [(3, 5)], [(6, 6), (2, 0), (10, 3)]]))        # the sample
    out.append(fmt([[(0, 0)]]))                                                      # smallest plan
    out.append(fmt([[(0, 1)], [(0, 0)]]))
    out.append(fmt([[(3, 4), (5, 2), (7, 3), (1, 0)], [(2, 1), (2, 1)], [(5, 5)]]))  # zero first, more lines follow; then a plan after it
    out.append(fmt([[(10, 5)], [(10, 5)], [(1, 1)]]))                                # product must restart at 1
    out.append(fmt([[(N, N // 2), (N, 1), (N - 1, 7)], [(N, N), (N, 0)]]))           # n = N
    out.append(fmt([[(30, 15)] * 12, [(1000, 500)] * 3]))                            # a long product, wrap-around of the modulus
    for _ in range(3): out.append(small(rng))
    out.append(fmt([[(rng.randint(0, N), rng.randint(0, N)) for _ in range(rng.randint(1, 3))] for _ in range(30000)]))
    big = []                                                                        # 50000 plans: a table rebuilt per plan is far too slow
    for _ in range(50000): big.append([(rng.randint(0, 1000), rng.randint(0, 600)) for _ in range(2)])
    out.append(fmt(big))
    out.append(fmt([[(rng.randint(1000, N), rng.randint(0, 1000)) for _ in range(rng.randint(1, 5000))] for _ in range(10)]))
    return out
