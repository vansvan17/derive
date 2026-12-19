import random
def fmt(v): return '%d\n%s' % (len(v), ''.join('%d %d\n' % t for t in v))
def small(rng):
    n = rng.randint(1, 6); v = []
    for _ in range(n):
        l = rng.randint(0, 12); v.append((l, l + rng.randint(0, 4)))
    return fmt(v)
def brute(text):
    t = list(map(int, text.split())); n = t[0]
    v = [[t[1 + 2 * i], t[2 + 2 * i]] for i in range(n)]
    changed = True
    while changed:                       # glue any two that share a point until nothing changes
        changed = False
        for i in range(len(v)):
            for j in range(i + 1, len(v)):
                if max(v[i][0], v[j][0]) <= min(v[i][1], v[j][1]):
                    v[i] = [min(v[i][0], v[j][0]), max(v[i][1], v[j][1])]; del v[j]; changed = True; break
            if changed: break
    v.sort()
    return '%d\n' % len(v) + '\n'.join('%d %d' % tuple(x) for x in v)
def tests():
    rng = random.Random(4); out = []
    out.append(fmt([(6, 8), (1, 3), (3, 5), (2, 2), (10, 12)]))      # the sample
    out.append(fmt([(5, 5)]))
    out.append(fmt([(1, 3), (4, 5)]))                                # adjacent numbers, NOT glued
    out.append(fmt([(1, 3), (3, 5)]))                                # touching at one point: glued
    out.append(fmt([(1, 10), (2, 3), (4, 5), (12, 13)]))             # inside the block: end must stay 10
    out.append(fmt([(-5, -1), (-1, 4), (4, 4), (7, 9)]))             # negative numbers, chain of touches
    out.append(fmt([(7, 7)] * 5))                                    # all equal
    for _ in range(4): out.append(small(rng))
    out.append(fmt([(rng.randint(-10**9, 10**9),) * 2 for _ in range(20000)]))   # single points, almost no gluing
    v = []
    for _ in range(100000):
        l = rng.randint(-10**9, 10**9); v.append((l, min(10**9, l + rng.randint(0, 20000000))))
    out.append(fmt(v))
    out.append(fmt([(-10**9, 10**9)] + [(i, i + 1) for i in range(30000)]))     # one huge interval first
    return out
