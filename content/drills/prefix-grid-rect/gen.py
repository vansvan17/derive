import random
def fmt(g, qs):
    return '%d %d %d\n%s\n%s\n' % (len(g), len(g[0]), len(qs), '\n'.join(' '.join(map(str, r)) for r in g), '\n'.join('%d %d %d %d' % q for q in qs))
def rq(rng, n, m, k):
    out = []
    for _ in range(k):
        r1 = rng.randint(1, n); r2 = rng.randint(r1, n); c1 = rng.randint(1, m); c2 = rng.randint(c1, m); out.append((r1, c1, r2, c2))
    return out
def grid(rng, n, m, lo, hi): return [[rng.randint(lo, hi) for _ in range(m)] for _ in range(n)]
def small(rng):
    n = rng.randint(1, 5); m = rng.randint(1, 5)
    return fmt(grid(rng, n, m, -9, 9), rq(rng, n, m, rng.randint(1, 6)))
def brute(text):
    t = list(map(int, text.split())); n, m, q = t[0], t[1], t[2]; a = [t[3 + i * m:3 + (i + 1) * m] for i in range(n)]; res = []
    for k in range(q):
        r1, c1, r2, c2 = t[3 + n * m + 4 * k:7 + n * m + 4 * k]
        res.append(str(sum(a[i][j] for i in range(r1 - 1, r2) for j in range(c1 - 1, c2))))
    return '\n'.join(res)
def tests():
    rng = random.Random(4); out = []
    out.append(fmt([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], [(1, 1, 3, 4), (2, 2, 3, 3), (3, 4, 3, 4)]))   # the sample
    out.append(fmt([[-7]], [(1, 1, 1, 1)]))                                    # 1 x 1
    g = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    out.append(fmt(g, [(1, 1, 1, 1), (1, 1, 2, 2), (2, 2, 3, 3), (3, 3, 3, 3), (1, 1, 3, 3)]))   # touches row 0 / column 0 and the far corner
    out.append(fmt(g, [(2, 1, 3, 3), (1, 2, 3, 3), (2, 2, 2, 2), (2, 1, 2, 3), (1, 2, 3, 2)]))   # strips on one side only, single row/column
    out.append(fmt([[5] * 6 for _ in range(4)], [(2, 3, 3, 5), (1, 1, 4, 6), (4, 6, 4, 6)]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([[10**9] * 100 for _ in range(100)], [(1, 1, 100, 100), (2, 2, 100, 100), (50, 50, 51, 51)]))   # int overflow
    out.append(fmt(grid(rng, 1, 1000, -999, 999), rq(rng, 1, 1000, 500)))                                      # one row
    out.append(fmt(grid(rng, 1000, 1, -999, 999), rq(rng, 1000, 1, 500)))                                      # one column
    out.append(fmt(grid(rng, 1000, 1000, -9, 9), rq(rng, 1000, 1000, 50000)))
    return out
