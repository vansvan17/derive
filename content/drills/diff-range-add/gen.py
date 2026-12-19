import random
def fmt(a, ops): return '%d %d\n%s\n%s\n' % (len(a), len(ops), ' '.join(map(str, a)), '\n'.join('%d %d %d' % o for o in ops))
def rops(rng, n, k, lo, hi):
    out = []
    for _ in range(k):
        l = rng.randint(1, n); r = rng.randint(l, n); out.append((l, r, rng.randint(lo, hi)))
    return out
def small(rng):
    n = rng.randint(1, 8); return fmt([rng.randint(-9, 9) for _ in range(n)], rops(rng, n, rng.randint(1, 6), -9, 9))
def brute(text):
    t = list(map(int, text.split())); n, q = t[0], t[1]; a = t[2:2 + n]
    for k in range(q):
        l, r, v = t[2 + n + 3 * k:5 + n + 3 * k]
        for i in range(l - 1, r): a[i] += v
    return ' '.join(map(str, a))
def tests():
    rng = random.Random(5); out = []
    out.append(fmt([1] * 5, [(1, 3, 5), (2, 5, -2), (3, 3, 10)]))     # the sample
    out.append(fmt([4], [(1, 1, 7)]))                                 # smallest n, r = n
    out.append(fmt([0, 0, 0, 0], [(1, 4, 3), (4, 4, 5)]))             # r = n touches d[n+1]
    out.append(fmt([5, 5, 5, 5, 5], [(2, 3, 1), (5, 5, 2)]))          # run must carry over after r + 1
    out.append(fmt([1, 2, 3], [(1, 3, 4), (1, 3, -4)]))               # cancels out
    out.append(fmt([7, 8, 9], [(3, 3, 1)]))                           # op at the end only
    for _ in range(4): out.append(small(rng))
    out.append(fmt([-10**9] * 2000, [(1, 2000, -10**9)] * 2000))      # int overflow
    out.append(fmt([rng.randint(-10**9, 10**9) for _ in range(300)], rops(rng, 300, 300, -10**9, 10**9)))
    n = 100000
    out.append(fmt([0] * n, [(rng.randint(1, 5), rng.randint(n - 5, n), rng.randint(-999, 999)) for _ in range(n)]))   # long ops: naive loops do 10^10 steps
    out.append(fmt([rng.randint(0, 99) for _ in range(50000)], rops(rng, 50000, 50000, -999, 999)))
    return out
