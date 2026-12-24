import random
from itertools import permutations
def fmt(cases):
    s = '%d\n' % len(cases)
    for a in cases: s += '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
    return s
def brute(text):
    t = list(map(int, text.split())); p = 1; out = []
    for _ in range(t[0]):
        n = t[p]; a = tuple(t[p + 1:p + 1 + n]); p += 1 + n
        big = [q for q in set(permutations(a)) if q < a]
        out.append(' '.join(map(str, max(big))) if big else '-1')
    return '\n'.join(out)
def small(rng):
    cs = []
    for _ in range(5):
        n = rng.randint(1, 7); cs.append([rng.randint(1, 3) for _ in range(n)])
    return fmt(cs)
def tests():
    rng = random.Random(11); out = []
    out.append(fmt([[1, 2, 3], [3, 2, 1], [5, 1, 1]]))               # the sample
    out.append(fmt([[7]]))                                            # n = 1
    out.append(fmt([[2, 2, 2]]))                                      # all equal: first
    out.append(fmt([[1, 1, 2, 2]]))                                   # repeats
    out.append(fmt([[5, 1, 1, 1]]))                                   # strict scans with repeats
    out.append(fmt([[2, 3, 1], [1, 3, 2], [3, 1, 2]]))
    out.append(fmt([[1, 2, 2, 3], [3, 2, 2, 1], [2, 1, 2, 2]]))
    out.append(fmt([[1, 2, 3, 4, 5, 6, 7, 8], [8, 7, 6, 5, 4, 3, 2, 1]]))
    out.append(fmt([[1, 3, 3, 3, 4, 4]]))                             # non-decreasing with repeats
    for _ in range(3): out.append(small(rng))
    n = 200000
    out.append(fmt([[rng.randint(1, 3) for _ in range(n)]]))          # many repeats
    out.append(fmt([list(range(n, 0, -1))]))                          # was the last arrangement
    out.append(fmt([list(range(1, n + 1))]))                          # the first arrangement
    out.append(fmt([[rng.randint(1, 2) for _ in range(2)] for _ in range(100000)]))  # 10^5 tiny cases
    return out
