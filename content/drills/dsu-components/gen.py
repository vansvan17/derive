import random
from collections import Counter
def fmt(n, ps): return '%d %d\n%s' % (n, len(ps), ''.join('%d %d\n' % e for e in ps))
def small(rng):
    n = rng.randint(1, 8)
    return fmt(n, [(rng.randint(1, n), rng.randint(1, n)) for _ in range(rng.randint(1, 10))])
def brute(text):
    t = list(map(int, text.split())); n, m = t[0], t[1]
    lab = list(range(n + 1)); out = []
    for i in range(m):
        u, v = t[2 + 2 * i], t[3 + 2 * i]
        a, b = lab[u], lab[v]
        lab = [a if x == b else x for x in lab]          # relabel the whole array
        c = Counter(lab[1:])
        out.append('%d %d' % (len(c), max(c.values())))
    return '\n'.join(out)
def tests():
    rng = random.Random(100); out = []
    out.append(fmt(5, [(1, 2), (3, 4), (2, 1), (4, 5)]))        # the sample
    out.append(fmt(1, [(1, 1)]))                                # one person
    out.append(fmt(2, [(1, 2), (1, 2), (2, 1)]))                # repeats do not change anything
    out.append(fmt(6, [(1, 2), (3, 4), (5, 6), (2, 3), (4, 5), (6, 1)]))   # last event inside one group
    out.append(fmt(4, [(i, i) for i in (1, 2, 3, 4)]))          # u = v
    out.append(fmt(7, [(1, 2), (3, 4), (1, 3), (5, 6), (7, 5), (6, 1)]))  # small merged into big and big into small
    for _ in range(4): out.append(small(rng))
    n = 50000
    out.append(fmt(n, [(i, i + 1) for i in range(1, n)] + [(1, 1)] * (n + 1)))   # chain, then deep finds
    out.append(fmt(2000, [(rng.randint(1, 2000), rng.randint(1, 2000)) for _ in range(3000)]))
    return out
