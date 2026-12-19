import random
def fmt(a, qs): return '%d %d\n%s\n%s' % (len(a), len(qs), ' '.join(map(str, a)), ''.join('%d %d\n' % p for p in qs))
def small(rng):
    n = rng.randint(1, 8); a = [rng.randint(-5, 5) for _ in range(n)]; qs = []
    for _ in range(rng.randint(1, 6)):
        L = rng.randint(-7, 7); qs.append((L, rng.randint(L, 7)))
    return fmt(a, qs)
def brute(text):
    t = list(map(int, text.split())); n, q = t[0], t[1]; a = t[2:2 + n]; res = []
    for i in range(q):
        L, R = t[2 + n + 2 * i], t[3 + n + 2 * i]
        res.append(str(sum(1 for v in a if L <= v <= R)))
    return '\n'.join(res)
def tests():
    rng = random.Random(3); out = []
    out.append(fmt([4, 1, 4, 9, 4, 2], [(4, 4), (2, 9), (5, 8)]))        # the sample
    out.append(fmt([5], [(5, 5), (6, 9), (0, 4), (-3, 8)]))              # n = 1
    out.append(fmt([3, 3, 3, 3], [(3, 3), (0, 3), (3, 9), (4, 4)]))      # all equal: copies of L and R both count
    out.append(fmt([9, 1, 8, 2, 7, 3], [(2, 8), (1, 9), (4, 6), (3, 3)]))  # distinct, L and R are present
    out.append(fmt([-10**9, 10**9, 0, 10**9, -10**9], [(-10**9, 10**9), (-10**9, -10**9), (10**9, 10**9)]))
    for _ in range(4): out.append(small(rng))
    n = 50000
    a = [rng.randint(-10**9, 10**9) for _ in range(n)]
    qs = []
    for _ in range(n):
        L = rng.choice(a) if rng.random() < 0.5 else rng.randint(-10**9, 10**9)
        R = rng.randint(L, 10**9); qs.append((L, R))
    out.append(fmt(a, qs))
    a = [rng.randint(0, 40) for _ in range(n)]                           # many copies of each value
    qs = []
    for _ in range(n):
        L = rng.randint(0, 40); qs.append((L, rng.randint(L, 40)))
    out.append(fmt(a, qs))
    out.append(fmt([1] * n, [(1, 1)] * n))                               # full scans would be n * q
    return out
