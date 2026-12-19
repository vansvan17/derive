import random
def fmt(cases):
    s = '%d\n' % len(cases)
    for k, a in cases: s += '%d %d\n%s\n' % (len(a), k, ' '.join(map(str, a)))
    return s
def rcase(rng, nmax=7, vmax=9):
    n = rng.randint(1, nmax); return (rng.randint(1, n), [rng.randint(1, vmax) for _ in range(n)])
def small(rng): return fmt([rcase(rng) for _ in range(rng.randint(1, 4))])
def brute(text):
    t = list(map(int, text.split())); T = t[0]; p = 1; res = []
    for _ in range(T):
        n, k = t[p], t[p + 1]; a = t[p + 2:p + 2 + n]; p += 2 + n; best = None
        for mask in range(1 << (n - 1)):               # every way to cut between neighbours
            if bin(mask).count('1') + 1 > k: continue
            cur = 0; worst = 0
            for i in range(n):
                cur += a[i]
                if i == n - 1 or (mask >> i) & 1: worst = max(worst, cur); cur = 0
            if best is None or worst < best: best = worst
        res.append(str(best))
    return '\n'.join(res)
def tests():
    rng = random.Random(8); out = []
    out.append(fmt([(2, [7, 2, 5, 10, 8]), (3, [4, 4, 4])]))             # the sample
    out.append(fmt([(1, [5])]))                                          # n = 1
    out.append(fmt([(1, [3, 1, 4, 1, 5]), (5, [3, 1, 4, 1, 5])]))        # k = 1: the sum; k = n: the maximum
    out.append(fmt([(3, [5, 1, 1])]))                                    # a box heavier than the limit: needs lo = max
    out.append(fmt([(2, [1, 1, 1, 1, 9]), (2, [9, 1, 1, 1, 1]), (3, [2, 2, 2, 2, 2, 2])]))
    out.append(fmt([(4, [10**9] * 3 + [1] * 2)]))
    out.append(fmt([(2, [10**9, 10**9, 10**9, 10**9])]))                 # sums above 2^31
    out.append(fmt([rcase(rng) for _ in range(6)]))                      # several cases: stale data shows up
    out.append(fmt([(2, [8, 1, 1]), (1, [2]), (3, [1, 1, 1, 1, 1, 1, 1, 1]), (1, [4, 4])]))
    out.append(small(rng)); out.append(small(rng))
    n = 60000
    out.append(fmt([(7, [rng.randint(1, 10**9) for _ in range(n)])]))
    out.append(fmt([(1, [10**9] * n)]))                                  # total 6 * 10^13
    m = n // 20
    out.append(fmt([(rng.randint(1, m), [rng.randint(1, 10**9) for _ in range(m)]) for _ in range(20)]))
    return out
