import random
def fmt(cases):
    s = '%d\n' % len(cases)
    for a, k in cases: s += '%d %d\n%s\n' % (len(a), k, ' '.join(map(str, a)))
    return s
def brute(text):
    t = list(map(int, text.split())); p = 1; out = []
    for _ in range(t[0]):
        n, k = t[p], t[p + 1]; a = t[p + 2:p + 2 + n]; p += 2 + n
        out.append(str(sorted(a)[k - 1]))
    return '\n'.join(out)
def small(rng):
    cs = []
    for _ in range(5):
        n = rng.randint(1, 9); cs.append(([rng.randint(1, 5) for _ in range(n)], rng.randint(1, n)))
    return fmt(cs)
def tests():
    rng = random.Random(17); out = []
    out.append(fmt([([5, 2, 9, 2, 7], 3), ([4, 4, 4], 2), ([8, 1], 2)]))   # the sample
    out.append(fmt([([6], 1)]))                                       # n = 1
    out.append(fmt([([3, 1, 2], 1), ([3, 1, 2], 2), ([3, 1, 2], 3)])) # every k
    out.append(fmt([([2, 2, 2, 2, 2, 2], 4)]))                        # all equal
    out.append(fmt([([1, 2, 3, 4, 5, 6, 7], 7), ([7, 6, 5, 4, 3, 2, 1], 1)]))  # sorted, k at the ends
    out.append(fmt([([1, 1, 1, 9, 9, 9, 5, 5], 4), ([1, 1, 1, 9, 9, 9, 5, 5], 6)]))
    out.append(fmt([([9, 9, 1, 9, 9], 1), ([9, 9, 1, 9, 9], 2)]))     # the smallest is single
    out.append(fmt([([10**9, 1, 10**9, 1], 2), ([10**9, 1, 10**9, 1], 3)]))
    for _ in range(5): out.append(small(rng))
    n = 200000
    out.append(fmt([([5] * n, 100000)]))                              # all equal at the limit
    out.append(fmt([(list(range(1, n + 1)), 1)]))                     # sorted
    out.append(fmt([(list(range(n, 0, -1)), 77777)]))                 # reverse sorted
    out.append(fmt([([rng.randint(1, 10**9) for _ in range(n)], 123456)]))
    out.append(fmt([([rng.randint(1, 3) for _ in range(n)], 150000)]))  # three values
    return out
