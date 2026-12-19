import random, itertools
from fractions import Fraction
def fmt(cases):
    s = '%d\n' % len(cases)
    for c in cases: s += '%d\n%s' % (len(c), ''.join('%d %d\n' % x for x in c))
    return s
def small(rng):
    return fmt([[(rng.randint(1, 6), rng.randint(1, 6)) for _ in range(rng.randint(1, 6))] for _ in range(rng.randint(1, 3))])
def cost(c, order):
    clock = 0; tot = 0
    for i in order: clock += c[i][0]; tot += c[i][1] * clock
    return tot
def brute(text):
    t = list(map(int, text.split())); T = t[0]; p = 1; res = []
    for _ in range(T):
        n = t[p]; p += 1; c = [(t[p + 2 * i], t[p + 2 * i + 1]) for i in range(n)]; p += 2 * n
        order = sorted(range(n), key=lambda i: (Fraction(c[i][0], c[i][1]), i))
        if n <= 6: assert cost(c, order) == min(cost(c, q) for q in itertools.permutations(range(n)))
        res.append(' '.join(str(i + 1) for i in order)); res.append(str(cost(c, order) % (10**9 + 7)))
    return '\n'.join(res)
def tests():
    rng = random.Random(8); out = []
    out.append(fmt([[(4, 1), (2, 3), (6, 2)], [(5, 5), (1, 1)]]))   # the sample
    out.append(fmt([[(7, 3)]]))
    out.append(fmt([[(2, 2), (3, 3), (1, 1), (5, 5)]]))               # all ratio 1: index order
    out.append(fmt([[(2, 4), (1, 2), (3, 6)]]))                       # equal ratios 1/2, scattered
    out.append(fmt([[(3, 1), (1, 3)], [(1, 1)], [(10, 1), (1, 10), (5, 5)]]))
    # ratios so close that doubles cannot tell them apart: 10^9/(10^9-1) vs (10^9-1)/(10^9-2); the larger index has the smaller ratio
    out.append(fmt([[(10**9, 10**9 - 1), (10**9 - 1, 10**9 - 2)], [(10**9 - 1, 10**9 - 2), (10**9, 10**9 - 1)]]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([[(10**9, 10**9)] * 20000]))                       # big numbers: product 10^18, clock*w overflow
    out.append(fmt([[(rng.randint(1, 10**9), rng.randint(1, 10**9)) for _ in range(30000)]]))
    out.append(fmt([[(1, 1)] * 100000]))                              # all equal: <= crashes
    out.append(fmt([[(rng.randint(1, 4), rng.randint(1, 4)) for _ in range(1000)] for _ in range(30)]))   # many tests, many ties
    return out
