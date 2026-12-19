import random
def fmt(k, sets): return '%d %d\n%s' % (len(sets), k, ''.join('%d%s\n' % (len(s), ''.join(' %d' % x for x in s)) for s in sets))
def rset(rng, k, mx): return rng.sample(range(1, k + 1), rng.randint(0, min(k, mx)))
def small(rng):
    k = rng.randint(1, 5); return fmt(k, [rset(rng, k, 3) for _ in range(rng.randint(1, 7))])
def brute(text):
    t = list(map(int, text.split())); n, k = t[0], t[1]; p = 2; sets = []
    for _ in range(n):
        c = t[p]; sets.append(set(t[p + 1:p + 1 + c])); p += 1 + c
    return str(sum(1 for i in range(n) for j in range(i + 1, n) if not (sets[i] & sets[j])))
def tests():
    rng = random.Random(10); out = []
    out.append(fmt(4, [[1, 2], [3], [2, 4], [], [1]]))       # the sample
    out.append(fmt(1, [[1]]))
    out.append(fmt(1, [[]]))                                   # one empty set: no pair with another hiker
    out.append(fmt(1, [[], []]))                               # two empty sets: one pair
    out.append(fmt(3, [[1], [2], [3]]))
    out.append(fmt(3, [[1, 2, 3], [1], [2], [3], []]))
    out.append(fmt(20, [[20], [1], [20, 19], [19]]))           # item 20 is bit 19
    out.append(fmt(2, [[1], [1], [2], [2], [1, 2]]))
    for _ in range(4): out.append(small(rng))
    n = 100000
    out.append(fmt(20, [rset(rng, 20, 3) for _ in range(n)]))
    out.append(fmt(20, [[rng.randint(1, 20)] if rng.random() < .8 else [] for _ in range(200000)]))   # many pairs: about 2*10^10
    out.append(fmt(12, [[] for _ in range(1000)] + [rset(rng, 12, 6) for _ in range(5000)]))
    return out
