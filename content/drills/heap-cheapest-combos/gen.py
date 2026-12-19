import random
def fmt(cases):
    s = '%d\n' % len(cases)
    for a, b, k in cases: s += '%d %d %d\n%s\n%s\n' % (len(a), len(b), k, ' '.join(map(str, a)), ' '.join(map(str, b)))
    return s
def rl(rng, n, hi): return [rng.randint(1, hi) for _ in range(n)]
def small(rng): return fmt([(rl(rng, rng.randint(1, 5), 6), rl(rng, rng.randint(1, 5), 6), rng.randint(1, 30)) for _ in range(rng.randint(1, 3))])
def brute(text):
    t = list(map(int, text.split())); p = 1; out = []
    for _ in range(t[0]):
        n, m, k = t[p:p + 3]; a = t[p + 3:p + 3 + n]; b = t[p + 3 + n:p + 3 + n + m]; p += 3 + n + m
        s = sorted(x + y for x in a for y in b); out.append(' '.join(map(str, s[:k])))
    return '\n'.join(out)
def tests():
    rng = random.Random(10); out = []
    out.append(fmt([([4, 1, 7], [5, 2], 5)]))                       # the sample
    out.append(fmt([([3], [4], 1)]))
    out.append(fmt([([3], [4], 5)]))                                # k bigger than n*m: print only what exists
    out.append(fmt([([2, 2, 2], [2, 2, 2], 9)]))                    # all equal
    out.append(fmt([([2 * 10**9, 2 * 10**9], [2 * 10**9, 2 * 10**9], 4)]))          # sums of 4e9
    out.append(fmt([([1, 100, 10000], [1], 3), ([5], [1, 2, 3, 4], 4), ([9, 8], [7, 6], 3)]))   # several cases, different shapes
    out.append(fmt([([1, 2], [1, 2], 4), ([1], [1], 1)]))           # a second case must start fresh
    for _ in range(5): out.append(small(rng))
    out.append(fmt([(rl(rng, 300, 2 * 10**9), rl(rng, 200, 2 * 10**9), 5000)]))
    out.append(fmt([(rl(rng, 40000, 2 * 10**9), rl(rng, 40000, 2 * 10**9), 50000)]))
    out.append(fmt([([5], rl(rng, 70000, 2 * 10**9), 40000), (rl(rng, 70000, 2 * 10**9), [7], 40000)]))   # one long row / column
    out.append(fmt([(rl(rng, 20000, 5), rl(rng, 20000, 5), 40000)]))                              # many equal sums
    return out
