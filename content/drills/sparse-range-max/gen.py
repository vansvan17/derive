import random
def fmt(a, qs): return '%d %d\n%s\n%s' % (len(a), len(qs), ' '.join(map(str, a)), ''.join('%d %d\n' % e for e in qs))
def rq(rng, n):
    l = rng.randint(1, n); return (l, rng.randint(l, n))
def small(rng):
    n = rng.randint(1, 12); return fmt([rng.randint(-9, 30) for _ in range(n)], [rq(rng, n) for _ in range(rng.randint(1, 10))] + [(1, n)])
def brute(text):
    t = list(map(int, text.split())); n, q = t[0], t[1]; a = t[2:2 + n]
    return '\n'.join(str(max(a[t[2 + n + 2 * i] - 1:t[3 + n + 2 * i]])) for i in range(q))
def tests():
    rng = random.Random(105); out = []
    out.append(fmt([3, 9, 2, 7, 7, 1], [(1, 3), (3, 6), (4, 4), (1, 6)]))        # the sample
    out.append(fmt([5], [(1, 1)]))                                               # n = 1
    out.append(fmt([-4, -2], [(1, 2), (1, 1), (2, 2)]))                          # negatives
    out.append(fmt([1, 2, 3, 4, 5, 6, 7], [(i, 7) for i in range(1, 8)] + [(1, i) for i in range(1, 8)]))   # n = 7: ranges at both ends
    out.append(fmt([7, 6, 5, 4, 3, 2, 1, 0], [(1, 8), (2, 8), (1, 7), (2, 7), (3, 6)]))   # n = 8
    out.append(fmt([10**9, -10**9, 10**9], [(1, 3), (2, 2)]))
    out.append(fmt([1, 5, 2, 8, 3, 9, 4, 7, 6, 5, 1], [(l, r) for l in range(1, 12) for r in range(l, 12)]))  # all ranges
    for _ in range(4): out.append(small(rng))
    n = 200000
    out.append(fmt([rng.randint(-99, 99) for _ in range(n)], [(1, n), (1, n - 1), (2, n), (n, n), (1, 1)] + [(rng.randint(1, 50), rng.randint(n - 50, n)) for _ in range(100000)]))   # 18 levels; naive scans are too slow
    return out
