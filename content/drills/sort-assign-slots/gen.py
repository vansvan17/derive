import random, itertools
def fmt(cases):
    s = '%d\n' % len(cases)
    for g, b in cases: s += '%d\n%s\n%s\n' % (len(g), ' '.join(map(str, g)), ' '.join(map(str, b)))
    return s
def small(rng):
    cs = []
    for _ in range(rng.randint(1, 3)):
        n = rng.randint(1, 5); g = [rng.randint(1, 6) for _ in range(n)]
        b = [max(1, x + rng.randint(-1, 3)) for x in rng.sample(g, n)]      # often feasible
        cs.append((g, b))
    return fmt(cs)
def brute(text):
    t = list(map(int, text.split())); T = t[0]; p = 1; res = []
    for _ in range(T):
        n = t[p]; p += 1; g = t[p:p + n]; p += n; b = t[p:p + n]; p += n
        feasible = any(all(b[q[i]] >= g[i] for i in range(n)) for q in itertools.permutations(range(n)))   # any assignment at all?
        if not feasible: res.append('NO'); continue
        # the rule: rank of a group among groups = number of groups ahead of it (bigger, or equal and earlier)
        rg = [sum(1 for j in range(n) if (-g[j], j) < (-g[i], i)) for i in range(n)]
        rb = [sum(1 for j in range(n) if (-b[j], j) < (-b[i], i)) for i in range(n)]
        room = [rb.index(rg[i]) + 1 for i in range(n)]
        res.append('YES %d' % (sum(b) - sum(g))); res.append(' '.join(map(str, room)))
    return '\n'.join(res)
def tests():
    rng = random.Random(9); out = []
    out.append(fmt([([4, 2, 3], [3, 5, 4]), ([5, 1], [4, 9]), ([2, 2, 3], [2, 2, 2])]))   # the sample
    out.append(fmt([([3], [3])]))
    out.append(fmt([([3], [2])]))                                       # one group, too small room
    out.append(fmt([([5, 5, 5, 5], [5, 5, 5, 5])]))                     # all equal: identity
    out.append(fmt([([1, 2, 3], [3, 2, 1])]))                           # reversed
    out.append(fmt([([6, 6, 1], [6, 2, 6]), ([1, 1], [1, 1]), ([2, 7], [8, 1])]))   # mix of YES and NO, reset between tests
    for _ in range(4): out.append(small(rng))
    n = 20000
    out.append(fmt([([10**9] * n, [10**9] * n)]))                       # sum of empty beds 0; equal everywhere
    g = [rng.randint(1, 10**9 // 2) for _ in range(30000)]; b = [x + rng.randint(0, 10**9 // 2) for x in g]; rng.shuffle(b)
    out.append(fmt([(g, b)]))                                           # feasible, empty beds up to 10^9 each
    g = [rng.randint(1, 3) for _ in range(40000)]; b = sorted(g, reverse=True); b = [x + 1 for x in b]; rng.shuffle(b)
    out.append(fmt([(g, b)]))                                           # many ties on both sides
    g = [1] * 50000; b = [10**9] * 50000
    out.append(fmt([(g, b)]))                                           # empty beds sum about 5*10^13
    out.append(fmt([([rng.randint(1, 50) for _ in range(100)], [rng.randint(1, 50) for _ in range(100)]) for _ in range(30)]))   # 30 tests, mostly NO
    return out
