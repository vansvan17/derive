import random
def fmt(a, qs): return '%d %d\n%s\n%s' % (len(a), len(qs), ' '.join(map(str, a)), ''.join('%d %d %d\n' % e for e in qs))
def rq(rng, n, xm):
    l = rng.randint(1, n); return (l, rng.randint(l, n), rng.randint(0, xm))
def small(rng):
    n = rng.randint(1, 9); a = [rng.randint(1, 12) for _ in range(n)]
    return fmt(a, [rq(rng, n, 14) for _ in range(rng.randint(1, 9))])
def brute(text):
    t = list(map(int, text.split())); n, q = t[0], t[1]; a = t[2:2 + n]; out = []
    for j in range(q):
        l, r, x = t[2 + n + 3 * j: 5 + n + 3 * j]
        s = [v for v in a[l - 1:r] if v <= x]; out.append('%d %d' % (len(s), sum(s)))
    return '\n'.join(out)
def tests():
    rng = random.Random(107); out = []
    out.append(fmt([4, 9, 2, 9, 5], [(1, 5, 5), (2, 4, 100), (3, 3, 1)]))          # the sample
    out.append(fmt([7], [(1, 1, 7), (1, 1, 6), (1, 1, 0)]))                        # n = 1, income equal to x
    out.append(fmt([5, 5, 5, 5], [(1, 4, 5), (2, 3, 4), (1, 1, 5)]))               # ties; <= matters
    out.append(fmt([3, 1, 2], [(1, 3, 3), (1, 3, 2), (1, 3, 1), (1, 3, 0)]))       # x going down in input order
    out.append(fmt([6, 1, 7, 2, 8, 3], [(2, 5, 7), (1, 6, 100), (1, 6, 1), (3, 3, 7), (4, 6, 2), (1, 1, 6)]))   # l - 1 matters
    out.append(fmt([10**9] * 4, [(1, 4, 10**9), (2, 4, 10**9), (1, 4, 10**9 - 1)]))   # sums over int
    for _ in range(5): out.append(small(rng))
    n = q = 60000
    out.append(fmt([rng.randint(1, 10**5) for _ in range(n)], [(rng.randint(1, 50), rng.randint(n - 50, n), rng.randint(0, 10**5)) for _ in range(q)]))   # wide questions: slow scans fail
    out.append(fmt([10**9] * 3000, [(1, 3000, 10**9)] * 200))                      # totals ~3e12
    return out
