import random
def fmt(cases):
    s = '%d\n' % len(cases)
    for L, X in cases:
        s += '%d %d\n%s%s\n' % (len(L), len(X), ''.join('%d %d %d\n' % t for t in L), ' '.join(map(str, X)))
    return s
def small(rng):
    cs = []
    for _ in range(rng.randint(1, 3)):
        L = []
        for _ in range(rng.randint(1, 5)):
            l = rng.randint(-4, 6); L.append((l, l + rng.randint(0, 3), rng.randint(1, 9)))
        cs.append((L, [rng.randint(-5, 10) for _ in range(rng.randint(1, 6))]))
    return fmt(cs)
def brute(text):
    t = list(map(int, text.split())); T = t[0]; p = 1; res = []
    for _ in range(T):
        n, m = t[p], t[p + 1]; p += 2
        L = [tuple(t[p + 3 * i:p + 3 * i + 3]) for i in range(n)]; p += 3 * n
        X = t[p:p + m]; p += m
        for x in X:
            on = [v for l, r, v in L if l <= x <= r]
            res.append('%d %d' % (len(on), sum(on)))
    return '\n'.join(res)
def tests():
    rng = random.Random(10); out = []
    out.append(fmt([([(1, 4, 5), (3, 6, 2), (8, 8, 7)], [0, 3, 4, 8, 9]), ([(-5, -1, 10)], [-1, -5, -6, 0])]))   # the sample
    out.append(fmt([([(5, 5, 1)], [5])]))                              # lamp and walker on the same single point
    out.append(fmt([([(2, 4, 3)], [2, 4, 1, 5])]))                     # walker exactly at the first and the last point
    out.append(fmt([([(0, 3, 4), (3, 6, 5)], [3, 3, 6, 0])]))          # two lamps meet at 3: both are on
    out.append(fmt([([(-10**9, 10**9, 10**9)] * 3, [-10**9, 0, 10**9])]))   # extreme coordinates
    out.append(fmt([([(1, 2, 3)], [9, 8, 7]), ([(4, 4, 6)], [4, 4]), ([(0, 0, 1)], [1])]))   # tests must not leak into each other
    for _ in range(4): out.append(small(rng))
    n = 10000
    out.append(fmt([([(-10**9, 10**9, 10**9)] * n, [rng.randint(-10**9, 10**9) for _ in range(n)])]))   # sum 5*10^13: int overflows
    L = []
    for _ in range(20000):
        l = rng.randint(-10**9, 10**9); L.append((l, min(10**9, l + rng.randint(0, 2 * 10**8)), rng.randint(1, 10**9)))
    out.append(fmt([(L, [rng.randint(-10**9, 10**9) for _ in range(50000)])]))
    L = [(rng.randint(0, 20), rng.randint(0, 20), rng.randint(1, 5)) for _ in range(3000)]
    L = [(min(a, b), max(a, b), v) for a, b, v in L]
    out.append(fmt([(L, [rng.randint(-2, 22) for _ in range(3000)])]))   # a lot of ties at the same positions
    out.append(fmt([([(rng.randint(0, 3), rng.randint(3, 6), rng.randint(1, 3)) for _ in range(10)], [rng.randint(0, 6) for _ in range(10)]) for _ in range(30)]))
    return out
