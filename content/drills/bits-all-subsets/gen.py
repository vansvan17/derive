import random
def fmt(cap, items): return '%d %d\n%s' % (len(items), cap, ''.join('%d %d\n' % it for it in items))
def small(rng):
    n = rng.randint(1, 7)
    return fmt(rng.randint(1, 25), [(rng.randint(1, 9), rng.randint(1, 9)) for _ in range(n)])
def brute(text):
    t = list(map(int, text.split())); n, cap = t[0], t[1]; it = [(t[2 + 2 * i], t[3 + 2 * i]) for i in range(n)]; best = 0
    import itertools
    for r in range(n + 1):
        for c in itertools.combinations(it, r):
            if sum(x[0] for x in c) <= cap: best = max(best, sum(x[1] for x in c))
    return str(best)
def tests():
    rng = random.Random(6); out = []
    out.append(fmt(10, [(5, 6), (4, 5), (6, 9), (3, 4)]))      # the sample
    out.append(fmt(1, [(5, 100)]))                              # nothing fits: 0
    out.append(fmt(5, [(5, 100)]))                              # the single item, mask = full set
    out.append(fmt(100, [(1, 1), (2, 2), (3, 3)]))              # best is the full set
    out.append(fmt(3, [(2, 3), (2, 3), (1, 1)]))
    for _ in range(3): out.append(small(rng))
    out.append(fmt(10**9, [(10**9, 10**9)] * 20))               # one item only fits
    out.append(fmt(2 * 10**10, [(10**9, 10**9 - i) for i in range(20)]))   # sums of 2*10^10 overflow int; best = everything
    out.append(fmt(10**10, [(rng.randint(10**8, 10**9), rng.randint(10**8, 10**9)) for _ in range(20)]))
    out.append(fmt(10**18, [(rng.randint(1, 10**9), rng.randint(1, 10**9)) for _ in range(19)]))
    return out
