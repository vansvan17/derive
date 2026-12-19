import random
def fmt(v): return '%d\n%s' % (len(v), ''.join('%d %d\n' % t for t in v))
def small(rng):
    n = rng.randint(1, 8); return fmt([(rng.randint(1, 3), rng.randint(1, 3)) for _ in range(n)])
def brute(text):
    t = list(map(int, text.split())); n = t[0]
    v = [(t[1 + 2 * i], t[2 + 2 * i]) for i in range(n)]
    v.sort(key=lambda x: (-x[0], x[1]))
    return '\n'.join('%d %d' % x for x in v)
def tests():
    rng = random.Random(2); out = []
    out.append(fmt([(3, 10), (5, 7), (3, 4), (5, 7), (3, 10)]))   # the sample
    out.append(fmt([(7, 7)]))
    out.append(fmt([(4, 4)] * 6))                                    # everything equal
    out.append(fmt([(2, 9), (2, 1), (2, 5), (2, 1)]))               # equal p, q decides
    out.append(fmt([(1, 5), (9, 5), (4, 5), (9, 5)]))               # equal q, p decides
    for _ in range(3): out.append(small(rng))
    out.append(fmt([(5, 5)] * 100000))                               # all equal at the limit: <= crashes
    out.append(fmt([(rng.randint(1, 3), rng.randint(1, 3)) for _ in range(100000)]))   # many duplicates
    out.append(fmt([(rng.randint(1, 10**9), rng.randint(1, 10**9)) for _ in range(30000)]))
    out.append(fmt([(10**9, rng.randint(1, 10**9)) for _ in range(20000)]))           # same p, q decides
    return out
