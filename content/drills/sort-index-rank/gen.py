import random
def fmt(a): return '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 8); return fmt([rng.randint(1, 5) for _ in range(n)])
def brute(text):
    t = list(map(int, text.split())); n = t[0]; a = t[1:1 + n]
    # rank = number of positions that must come before me, plus one
    return ' '.join(str(1 + sum(1 for j in range(n) if (a[j], j) < (a[i], i))) for i in range(n))
def tests():
    rng = random.Random(3); out = []
    out.append(fmt([30, 10, 20, 10, 30, 5]))                       # the sample
    out.append(fmt([42]))
    out.append(fmt([7, 7, 7, 7]))                                  # all equal: ranks 1 2 3 4
    out.append(fmt([2, 3, 1]))                                     # a cycle: idx and rank differ
    out.append(fmt([3, 1, 2]))                                     # the other cycle
    out.append(fmt([5, 4, 3, 2, 1]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([rng.randint(1, 3) for _ in range(3000)]))      # many ties: unstable sort breaks
    out.append(fmt([rng.randint(1, 10**9) for _ in range(30000)]))
    out.append(fmt([rng.randint(1, 1000) for _ in range(200000)]))
    return out
