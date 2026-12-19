import random
def fmt(a, qs): return '%d %d\n%s\n%s\n' % (len(a), len(qs), ' '.join(map(str, a)), '\n'.join('%d %d' % q for q in qs))
def rq(rng, n, k):
    out = []
    for _ in range(k):
        l = rng.randint(1, n); r = rng.randint(l, n); out.append((l, r))
    return out
def small(rng):
    n = rng.randint(1, 8); a = [rng.randint(0, 4) for _ in range(n)]
    return fmt(a, rq(rng, n, rng.randint(1, 6)))
def brute(text):
    t = text.split(); n, q = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); res = []
    for k in range(q):
        l, r = int(t[2 + n + 2 * k]), int(t[3 + n + 2 * k]); u = d = s = 0
        for i in range(l + 1, r + 1):          # 1-based days; the day before i must be inside [l, r]
            if a[i - 1] > a[i - 2]: u += 1; s += a[i - 1]
            if a[i - 1] < a[i - 2]: d += 1
        res.append('%d %d %d' % (u, d, s))
    return '\n'.join(res)
def tests():
    rng = random.Random(8); n = 200000; out = []
    out.append(fmt([4, 6, 6, 3, 5, 9, 2], [(1, 7), (3, 6), (5, 5)]))       # the sample
    out.append(fmt([7], [(1, 1)]))                                         # smallest n
    out.append(fmt([5, 5, 5, 5], [(1, 4), (2, 3), (1, 1)]))                # equal levels: no rises, no drops
    out.append(fmt([1, 9, 1, 9, 1, 9], [(2, 2), (1, 2), (2, 3), (1, 1), (3, 6)]))   # l = r, flag of day l must not leak in
    out.append(fmt([3, 8], [(1, 2), (2, 2), (1, 1)]))                      # two days only
    out.append(fmt([0, 5, 2, 2, 7, 0, 4], [(1, 7), (4, 7), (4, 4), (2, 5), (6, 7)]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([1 if i % 2 == 0 else 10**9 for i in range(20000)], [(1, 20000), (2, 20000), (1, 19999)] + rq(rng, 20000, 300)))   # int overflow
    out.append(fmt([rng.randint(0, 99) for _ in range(n)], rq(rng, n, 50000)))
    out.append(fmt(list(range(1, 1001)) * 20, rq(rng, 20000, 5000)))      # long runs of rises and one big drop every 1000 days
    return out
