import random
from math import comb
P = 10**9 + 7
def fmt(qs): return '%d\n%s\n' % (len(qs), '\n'.join('%d %d' % q for q in qs))
def small(rng):
    return fmt([(rng.randint(0, 30), rng.randint(0, 32)) for _ in range(rng.randint(1, 6))])
def brute(text):
    t = list(map(int, text.split())); out = []
    for i in range(t[0]):
        n, r = t[1 + 2 * i:3 + 2 * i]
        out.append(str(comb(n, r) % P if r <= n else 0))     # exact big integers, small n only
    return '\n'.join(out)
def tests():
    rng = random.Random(4); N = 10**6; out = []
    out.append(fmt([(5, 2), (5, 0), (3, 5), (10, 10)]))                      # the sample
    out.append(fmt([(0, 0), (0, 1), (1, 0), (1, 1), (1, 2), (2, 1)]))        # smallest values
    out.append(fmt([(N, N), (N, 0), (N, 1), (N, N - 1), (N, N // 2)]))       # n = N: table size N+1
    out.append(fmt([(5, 6), (0, 10**6), (10**6 - 1, 10**6), (7, 1000)]))     # r > n
    out.append(fmt([(60, 30), (100, 50), (1000, 500), (N - 1, 3)]))          # the product of three factors overflows without a mod
    for _ in range(4): out.append(small(rng))
    out.append(fmt([(rng.randint(0, 300), rng.randint(0, 300)) for _ in range(2000)]))
    out.append(fmt([(n, rng.randint(0, n + 5)) for n in (rng.randint(0, N) for _ in range(100000))]))
    out.append(fmt([(N, rng.randint(0, N)) for _ in range(50000)]))
    return out
