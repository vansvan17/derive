import random
def fmt(L, T, hs): return '%d %d %d\n%s\n' % (len(hs), L, T, '\n'.join('%d %d %d' % h for h in hs))
def rh(rng, L, k, vmax):
    out = []
    for _ in range(k):
        l = rng.randint(1, L); r = rng.randint(l, L); out.append((l, r, rng.randint(1, vmax)))
    return out
def small(rng):
    L = rng.randint(1, 12); return fmt(L, rng.randint(1, 12), rh(rng, L, rng.randint(1, 5), 5))
def brute(text):
    t = list(map(int, text.split())); n, L, T = t[:3]; hs = [t[3 + 3 * k:6 + 3 * k] for k in range(n)]
    # cut the path at every coordinate where something starts or stops, then add up the sprinklers of each piece directly
    cuts = sorted(set([1, L + 1] + [h[0] for h in hs] + [h[1] + 1 for h in hs])); dry = 0; best = -1; cnt = 0
    for a, b in zip(cuts, cuts[1:]):
        lev = sum(v for l, r, v in hs if l <= a <= r); w = b - a
        if lev < T: dry += w
        if lev > best: best, cnt = lev, w
        elif lev == best: cnt += w
    return '%d %d %d' % (dry, best, cnt)
def tests():
    rng = random.Random(10); n = 200000; out = []
    out.append(fmt(10, 5, [(2, 5, 3), (4, 8, 4), (9, 9, 7)]))                 # the sample
    out.append(fmt(1, 1, [(1, 1, 5)]))                                        # one position
    out.append(fmt(10, 3, [(1, 10, 3)]))                                      # covers the whole path, level equals T: not dry
    out.append(fmt(10, 3, [(4, 6, 3)]))                                       # empty stretches on both sides
    out.append(fmt(10, 100, [(1, 3, 2), (4, 6, 2), (7, 10, 2)]))              # touching stretches: events at the same coordinate
    out.append(fmt(9, 5, [(1, 5, 2), (3, 9, 3), (3, 5, 1), (5, 5, 1)]))       # many events on the same coordinates
    out.append(fmt(12, 4, [(3, 4, 6), (9, 10, 6), (1, 12, 1)]))               # best level reached on two separate stretches
    out.append(fmt(10, 4, [(2, 3, 9), (5, 6, 9), (4, 4, 1)]))                 # a later, larger best must reset the count
    out.append(fmt(8, 2, [(1, 2, 1), (3, 3, 4), (4, 8, 2)]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt(10**9, 10**15, [(1, 10**9, 10**9)] * 3))                   # huge coordinates, no array possible
    out.append(fmt(10**9, 10**9, [(10**9, 10**9, 10**9), (1, 1, 10**9), (500000000, 500000001, 7)]))
    out.append(fmt(10**9, 10**13, [(1, 10**9, 10**9)] * 20000 + rh(rng, 10**9, 5000, 10**9)))   # levels beyond int
    out.append(fmt(10**9, 10**13, rh(rng, 10**9, 60000, 10**9)))
    out.append(fmt(1000000, 10, rh(rng, 10**6, 20000, 3)))
    return out
