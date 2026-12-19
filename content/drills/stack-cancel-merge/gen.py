import random
def fmt(cases):
    s = '%d\n' % len(cases)
    for k, runs in cases:
        s += '%d %d\n' % (len(runs), k) + ''.join('%d %d\n' % r for r in runs)
    return s
def small(rng):
    cs = []
    for _ in range(rng.randint(1, 3)):
        k = rng.randint(2, 4)
        cs.append((k, [(rng.randint(1, 3), rng.randint(1, 7)) for _ in range(rng.randint(1, 7))]))
    return fmt(cs)
def brute(text):
    t = list(map(int, text.split())); p = 1; out = []
    for _ in range(t[0]):
        m, k = t[p], t[p + 1]; p += 2; row = []   # list of colours, one per tile
        for _ in range(m):
            c, L = t[p], t[p + 1]; p += 2
            for _ in range(L):
                row.append(c)
                if len(row) >= k and all(x == c for x in row[-k:]): del row[-k:]
        groups = []
        for c in row:
            if groups and groups[-1][0] == c: groups[-1][1] += 1
            else: groups.append([c, 1])
        out.append('%d\n%d' % (len(row), len(groups)) + ''.join('\n%d %d' % (c, n) for c, n in groups))
    return '\n'.join(out)
def tests():
    rng = random.Random(10); out = []
    out.append(fmt([(3, [(1, 2), (2, 2), (2, 1), (1, 1)]), (3, [(5, 7), (4, 2)])]))   # the sample
    out.append(fmt([(2, [(1, 1)])]))
    out.append(fmt([(2, [(7, 2)])]))                                # everything vanishes: 0 tiles, 0 groups
    out.append(fmt([(3, [(1, 3), (2, 6), (1, 4)])]))                # groups of exactly k never stay (count 0)
    out.append(fmt([(4, [(1, 3), (2, 3), (1, 1), (2, 2)])]))        # a new tile of a colour needs the merge after a vanish
    out.append(fmt([(3, [(1, 1), (2, 1), (3, 1), (3, 1), (2, 1), (1, 1)]), (2, [(9, 1), (9, 1)])]))   # chain of vanishes, then fresh state
    out.append(fmt([(5, [(1, 4), (1, 4), (1, 4)])]))                # same colour three times: 12 mod 5 = 2
    pad = [(rng.randint(2, 4), [(rng.randint(1, 3), rng.randint(1, 7)) for _ in range(6)]) for _ in range(30)]   # padding makes it too long for the slow brute
    out.append(fmt([(1000000000, [(5, 10**9 - 1), (5, 10**9 - 1), (7, 10**9)]), (2, [(1, 10**9)])] + pad))   # merge of two big groups
    for _ in range(3): out.append(small(rng))
    m = 40000
    out.append(fmt([(10**9, [(1 + i % 2, 10**9 - 1) for i in range(m)])]))     # total tiles about 4 * 10^13
    out.append(fmt([(10**9, [(1, 10**9 - 1)] * m)]))                 # one colour: merging near 2 * 10^9 before the modulo
    out.append(fmt([(3, [(rng.randint(1, 3), rng.randint(1, 10**9)) for _ in range(m)])]))
    out.append(fmt([(rng.randint(2, 5), [(rng.randint(1, 3), rng.randint(1, 20)) for _ in range(5)]) for _ in range(1000)]))
    return out
