import random
def fmt(cases):
    s = '%d\n' % len(cases)
    for M, p in cases: s += '%d %d\n%s\n' % (len(p), M, ' '.join(map(str, p)))
    return s
def rcase(rng, nmax=6, vmax=20):
    n = rng.randint(1, nmax); p = [rng.randint(1, vmax) for _ in range(n)]
    return (rng.randint(n, n + sum(p)), p)
def small(rng): return fmt([rcase(rng) for _ in range(rng.randint(1, 4))])
def brute(text):
    t = list(map(int, text.split())); T = t[0]; q = 1; res = []
    for _ in range(T):
        n, M = t[q], t[q + 1]; p = t[q + 2:q + 2 + n]; q += 2 + n
        if max(p) <= 3000:                                 # try every speed from 1 up
            v = 1
            while sum((x + v - 1) // v for x in p) > M: v += 1
            res.append(str(v))
        else:                                              # huge pages: independent bisection in Python
            lo, hi = 1, max(p)
            while lo < hi:
                mid = (lo + hi) // 2
                if sum(-(-x // mid) for x in p) <= M: hi = mid
                else: lo = mid + 1
            res.append(str(lo))
    return '\n'.join(res)
def tests():
    rng = random.Random(10); out = []
    out.append(fmt([(8, [30, 11, 23, 4]), (3, [5, 7, 2])]))              # the sample
    out.append(fmt([(1, [1])]))                                          # n = 1, v = 1
    out.append(fmt([(1, [10]), (2, [10]), (5, [10]), (10, [10])]))       # v divides p: ceil must be exact
    out.append(fmt([(3, [4, 4, 4]), (4, [4, 4, 4]), (6, [4, 4, 4]), (12, [4, 4, 4])]))
    out.append(fmt([(10**15, [10**9, 10**9, 10**9])]))                   # huge M: v = 1, minutes 3 * 10^9
    out.append(fmt([(2, [10**9, 10**9])]))                               # v = 10^9
    out.append(fmt([(10**9 + 5, [10**9, 10**9, 10**9])]))                # minutes just above 2^31 at v = 1
    out.append(fmt([(3, [1, 1, 1]), (7, [7, 7, 7, 7, 7, 7, 7]), (3, [2, 9, 3])]))
    out.append(fmt([rcase(rng) for _ in range(6)]))                      # several cases: stale data shows up
    out.append(small(rng)); out.append(small(rng))
    n = 60000
    p = [rng.randint(1, 10**9) for _ in range(n)]
    out.append(fmt([(n * 40, p)]))
    out.append(fmt([(sum(p) - 5, p)]))                                   # v = 1 or 2: sum above 2^31 in the check
    out.append(fmt([(n, [10**9] * n)]))
    m = n // 20
    out.append(fmt([(rng.randint(m, m * 30), [rng.randint(1, 10**9) for _ in range(m)]) for _ in range(20)]))
    return out
