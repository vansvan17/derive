import random
def fmt(rs):
    return '%d\n%s' % (len(rs), ''.join('%d %d\n' % r for r in rs))
def brute(text):
    t = list(map(int, text.split())); n = t[0]
    rs = [(t[1 + 2 * i], t[2 + 2 * i]) for i in range(n)]
    order = sorted(range(n), key=lambda i: (rs[i][0], i))   # index breaks ties = input order
    return '\n'.join('%d %d' % rs[i] for i in order)
def small(rng):
    n = rng.randint(1, 10); return fmt([(rng.randint(1, 4), rng.randint(1, 99)) for _ in range(n)])
def tests():
    rng = random.Random(9); out = []
    out.append(fmt([(3, 10), (1, 20), (3, 30), (2, 40), (1, 50)]))   # the sample
    out.append(fmt([(5, 1)]))                                         # n = 1
    out.append(fmt([(2, 9), (1, 8)]))
    out.append(fmt([(4, 1), (4, 2), (4, 3), (4, 4)]))                 # all keys equal: unchanged
    out.append(fmt([(1, 5), (2, 4), (3, 3), (4, 2), (5, 1)]))         # already sorted by key
    out.append(fmt([(5, 1), (4, 2), (3, 3), (2, 4), (1, 5)]))         # reversed
    out.append(fmt([(2, 1), (1, 2), (2, 3), (1, 4), (2, 5), (1, 6), (2, 7)]))  # ties across halves
    out.append(fmt([(1, 9), (1, 8), (1, 7), (2, 3), (2, 2), (2, 1)]))
    out.append(fmt([(7, 3), (7, 1), (7, 2)]))                         # values must not be sorted
    for _ in range(5): out.append(small(rng))
    n = 200000
    out.append(fmt([(rng.randint(1, 3), i + 1) for i in range(n)]))   # three keys, long runs of ties
    out.append(fmt([(rng.randint(1, 10**9), rng.randint(1, 10**9)) for _ in range(n)]))
    out.append(fmt([(10**9, i + 1) for i in range(n)]))               # all equal at the limit
    return out
