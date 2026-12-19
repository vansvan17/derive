import random
from collections import Counter
def fmt(tests): return '%d\n%s' % (len(tests), ''.join('%d\n%s\n' % (len(a), ' '.join(map(str, a))) for a in tests))
def small(rng):
    return fmt([[rng.randint(1, rng.choice([3, 6])) for _ in range(rng.randint(1, 7))] for _ in range(rng.randint(1, 5))])
def brute(text):
    t = text.split(); k = int(t[0]); p = 1; res = []
    for _ in range(k):
        n = int(t[p]); a = t[p + 1:p + 1 + n]; p += 1 + n
        res.append(str(sum(1 for v in Counter(a).values() if v >= 2)))
    return '\n'.join(res)
def tests():
    rng = random.Random(1); out = []
    out.append(fmt([[1, 2, 1, 2, 2], [5, 6, 7], [1, 1, 1, 1]]))  # the sample
    out.append(fmt([[1000000]]))
    out.append(fmt([[1000000, 1000000]]))
    out.append(fmt([[7, 7], [7], [7]]))                          # stale: test 2 and 3 must not see test 1
    out.append(fmt([[3, 3, 3], [3, 3, 3], [3, 3, 3]]))
    out.append(fmt([[1, 2], [1, 2], [1], [2, 2]]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([[1, 1, 2, 2, 3], [3, 3, 4], [4, 4, 5, 5, 5, 6]] * 3))
    # many tiny tests: clearing 10^6 cells for each is far too slow
    out.append(fmt([[rng.randint(1, 9999) for _ in range(2)] for _ in range(100000)]))
    out.append(fmt([[rng.randint(1, 30) for _ in range(4)] for _ in range(40000)]))   # many repeats, stale data hurts
    out.append(fmt([[rng.randint(1, 10**6) for _ in range(200000)]]))                 # one big test
    return out
