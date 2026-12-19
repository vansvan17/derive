import random
def fmt(n, m, ops): return '%d %d %d\n%s\n' % (n, m, len(ops), '\n'.join('%d %d %d %d %d' % o for o in ops))
def rops(rng, n, m, k, lo, hi):
    out = []
    for _ in range(k):
        r1 = rng.randint(1, n); r2 = rng.randint(r1, n); c1 = rng.randint(1, m); c2 = rng.randint(c1, m); out.append((r1, c1, r2, c2, rng.randint(lo, hi)))
    return out
def small(rng):
    n = rng.randint(1, 5); m = rng.randint(1, 5); return fmt(n, m, rops(rng, n, m, rng.randint(1, 5), -9, 9))
def brute(text):
    t = list(map(int, text.split())); n, m, q = t[:3]; g = [[0] * m for _ in range(n)]
    for k in range(q):
        r1, c1, r2, c2, v = t[3 + 5 * k:8 + 5 * k]
        for i in range(r1 - 1, r2):
            for j in range(c1 - 1, c2): g[i][j] += v
    return '\n'.join(' '.join(map(str, r)) for r in g)
def tests():
    rng = random.Random(6); out = []
    out.append(fmt(3, 4, [(1, 1, 2, 3, 5), (2, 2, 3, 4, -1)]))        # the sample
    out.append(fmt(1, 1, [(1, 1, 1, 1, 9)]))                          # smallest grid
    out.append(fmt(3, 3, [(2, 2, 2, 2, 4)]))                          # one cell in the middle: all four corners matter
    out.append(fmt(3, 3, [(1, 1, 3, 3, 2), (3, 3, 3, 3, 5)]))         # touches row n + 1 and column m + 1
    out.append(fmt(4, 5, [(2, 1, 3, 5, 7)]))                          # full-width strip: only the row corners
    out.append(fmt(4, 5, [(1, 2, 4, 3, 7), (1, 1, 1, 1, -7)]))        # full-height strip
    out.append(fmt(2, 6, [(1, 1, 1, 6, 3), (2, 2, 2, 4, -3)]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt(100, 100, [(1, 1, 100, 100, 10**9)] * 2000))       # int overflow
    out.append(fmt(300, 300, rops(rng, 300, 300, 5000, -9, 9)))
    out.append(fmt(1000, 1000, rops(rng, 1000, 1000, 8, 1, 1)))
    return out
