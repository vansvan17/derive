import random
def fmt(a, k): return '%d %d\n%s\n' % (len(a), k, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 6); a = [rng.randint(1, 15) for _ in range(n)]
    return fmt(a, rng.randint(1, sum(a) + 3))
def brute(text):
    t = list(map(int, text.split())); n, k = t[0], t[1]; a = t[2:2 + n]; best = 0
    if max(a) <= 2000:                                     # plain scan over every length
        for x in range(1, max(a) + 1):
            if sum(v // x for v in a) >= k: best = x
        return str(best)
    lo, hi = 0, max(a)                                     # huge values: independent bisection in Python
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if sum(v // mid for v in a) >= k: lo = mid
        else: hi = mid - 1
    return str(lo)
def tests():
    rng = random.Random(5); out = []
    out.append(fmt([9, 5, 12], 7))                         # the sample
    out.append(fmt([6], 1))                                # n = 1: x = the whole rope
    out.append(fmt([6], 7))                                # impossible: 0
    out.append(fmt([6], 6))                                # exactly pieces of 1
    out.append(fmt([3, 3, 3], 3))                          # all equal
    out.append(fmt([1, 1, 1], 4))                          # more pieces than total length: 0
    out.append(fmt([10**9] * 3, 3))                        # x = 10^9
    out.append(fmt([10**9, 10**9], 2 * 10**9))             # pieces of length 1: count above 2^31
    out.append(fmt([10**9] * 20, 20 * 10**9 - 1))          # impossible although sum is huge
    for _ in range(3): out.append(small(rng))
    n = 50000
    a = [rng.randint(1, 10**9) for _ in range(n)]
    out.append(fmt(a, 10**6))
    out.append(fmt([10**9] * n, 5 * 10**13))               # k = 5 * 10^13
    out.append(fmt([rng.randint(1, 10**9) for _ in range(n)], 10**14))  # impossible
    return out
