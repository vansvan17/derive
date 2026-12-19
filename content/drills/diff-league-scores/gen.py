import random
def league(n, H, rounds): return '%d %d %d\n%s\n' % (n, len(rounds), H, '\n'.join('%d %d %d' % r for r in rounds))
def fmt(ls): return '%d\n%s' % (len(ls), ''.join(ls))
def rr(rng, n, k, lo, hi):
    out = []
    for _ in range(k):
        l = rng.randint(1, n); r = rng.randint(l, n); out.append((l, r, rng.randint(lo, hi)))
    return out
def small(rng):
    ls = []
    for _ in range(rng.randint(1, 4)):
        n = rng.randint(1, 7); ls.append(league(n, rng.randint(-5, 8), rr(rng, n, rng.randint(1, 4), -5, 5)))
    return fmt(ls)
def brute(text):
    t = list(map(int, text.split())); t0 = t[0]; pos = 1; res = []
    for _ in range(t0):
        n, q, H = t[pos:pos + 3]; pos += 3; sc = [0] * n
        for _ in range(q):
            l, r, v = t[pos:pos + 3]; pos += 3
            for i in range(l - 1, r): sc[i] += v
        b = max(sc); res.append('%d %d %d %d' % (sum(1 for x in sc if x > H), b, sc.index(b) + 1, sum(sc)))
    return '\n'.join(res)
def tests():
    rng = random.Random(11); out = []
    out.append(fmt([league(5, 3, [(1, 3, 4), (2, 5, -1), (4, 4, 6)]), league(2, 0, [(1, 2, 5)])]))   # the sample
    out.append(fmt([league(1, 0, [(1, 1, -3)])]))                                  # one player, negative score
    out.append(fmt([league(3, 0, [(1, 3, 5)]), league(3, 0, [(2, 2, 1)])]))        # r = n in the first: d[4] left over, no clearing at all
    out.append(fmt([league(3, 2, [(1, 3, 2)]), league(6, 2, [(5, 6, 1)])]))        # a bigger league after r = n: stale d[4] sits inside it
    out.append(fmt([league(4, 1, [(1, 2, 3)]), league(4, 1, [(3, 4, 1)]), league(4, 9, [(1, 1, 1)])]))   # stale d from earlier leagues
    out.append(fmt([league(5, 3, [(1, 1, 3), (3, 3, 3), (5, 5, 3)])]))              # ties: the smallest player, scores equal to H are not above
    out.append(fmt([league(4, -2, [(1, 4, -2)]), league(4, 7, [(1, 4, -2), (2, 3, 9)])]))   # all scores equal to H / below zero
    out.append(fmt([league(6, 0, [(1, 6, 1), (2, 5, -1), (3, 4, 1)])]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([league(2000, 10**11, [(1, 2000, 10**6)] * 2000)]))            # int overflow of scores and sum: 2 * 10^9 each
    ls = [league(rng.randint(1, 6), rng.randint(-3, 3), []) for _ in range(0)]
    ls = []
    for _ in range(300):
        n = rng.randint(1, 8); ls.append(league(n, rng.randint(-4, 6), rr(rng, n, rng.randint(1, 5), -4, 4)))
    out.append(fmt(ls))
    n = 1000000
    out.append(fmt([league(n, 0, rr(rng, n, 100000, -999, 999))]))
    out.append(fmt([league(10, 2, [(3, 10, 3)]) for _ in range(100000)]))   # 100000 leagues: clearing 10^6 cells each time is too slow
    return out
