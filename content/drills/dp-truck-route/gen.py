import random, itertools
def fmt(plans):
    s = '%d\n' % len(plans)
    for e, k in plans: s += '%d %d\n%s\n' % (len(e), k, '\n'.join(' '.join(map(str, r)) for r in e))
    return s
def rplan(rng, n, k, lo, hi): return ([[rng.randint(lo, hi) for _ in range(3)] for _ in range(n)], k)
def small(rng):
    return fmt([rplan(rng, rng.randint(1, 7), rng.randint(0, 4), -9, 9) for _ in range(rng.randint(1, 3))])
def brute(text):
    t = list(map(int, text.split())); T = t[0]; p = 1; res = []
    for _ in range(T):
        n, k = t[p], t[p + 1]; p += 2
        e = [t[p + 3 * i:p + 3 * i + 3] for i in range(n)]; p += 3 * n
        best = None
        for s in itertools.product(range(3), repeat=n):
            if any(s[i] == s[i + 1] for i in range(n - 1)) or s.count(0) > k: continue
            v = sum(e[i][c] for i, c in enumerate(s))
            if best is None or v > best: best = v
        res.append(str(best))
    return '\n'.join(res)
def tests():
    rng = random.Random(8); out = []
    out.append(fmt([([[5, 1, -2], [5, 4, 3], [5, 1, 9]], 1), ([[-5, -1, -7], [-4, -3, -2]], 0)]))   # the sample
    out.append(fmt([([[-3, -4, -5]], 0)]))                        # n = 1, all negative: answer -4 (NEG init of 0 would say 0)
    out.append(fmt([([[7, 1, 1]], 0)]))                           # harbour forbidden
    out.append(fmt([([[7, 1, 1]], 5)]))                           # k bigger than n
    out.append(fmt([([[9, 0, 0], [9, 0, 0], [9, 0, 0], [9, 0, 0]], 4)]))   # harbour is best but cannot repeat
    out.append(fmt([([[-1, -1, -1]] * 5, 2)]))                    # ties, all negative
    out.append(fmt([([[10**9, -10**9, -10**9]] * 6, 3)]))         # exactly k harbour days is the optimum
    out.append(fmt([([[10**9, -10**9, -10**9]] * 7, 3)]))         # k + 1 harbour days would fit and pay more
    out.append(fmt([rplan(rng, 6, 0, -9, 9), rplan(rng, 1, 3, -9, 9), rplan(rng, 7, 2, -9, 9)]))   # reset between plans
    for _ in range(4): out.append(small(rng))
    out.append(fmt([rplan(rng, 3000, 100, -10**9, 10**9)]))       # big: 3 * 10^12 magnitude
    out.append(fmt([([[10**9, 10**9, 10**9]] * 3000, 100)]))
    out.append(fmt([([[-10**9, -10**9, -10**9]] * 3000, 100)]))
    return out
