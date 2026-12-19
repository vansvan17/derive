import random
def fmt(a, X): return '%d %d\n%s\n%s\n' % (len(a), len(X), ' '.join(map(str, a)), ' '.join(map(str, X)))
def small(rng):
    n = rng.randint(1, 6); q = rng.randint(1, 6)
    return fmt([rng.randint(1, 8) for _ in range(n)], [rng.randint(0, 9) for _ in range(q)])
def brute(text):
    t = list(map(int, text.split())); n, q = t[0], t[1]; a = t[2:2 + n]; X = t[2 + n:2 + n + q]
    return ' '.join(str(sum(v for v in a if v <= x)) for x in X)
def tests():
    rng = random.Random(6); out = []
    out.append(fmt([4, 1, 9, 4, 6], [5, 0, 4, 100]))                # the sample
    out.append(fmt([5], [5]))                                       # a[i] == X must count
    out.append(fmt([5], [4]))
    out.append(fmt([3, 3, 3], [2, 3, 3]))                           # equal X twice, equal numbers
    out.append(fmt([10, 20, 30], [35, 15, 5, 25]))                  # queries in decreasing-ish order
    out.append(fmt([7, 2], [0, 0, 0]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([10**9] * 100000, [10**9] * 3 + [10**9 - 1]))    # sum 10^14: int overflows
    out.append(fmt([rng.randint(1, 10**9) for _ in range(10000)], [rng.randint(0, 10**9) for _ in range(10000)]))
    out.append(fmt([rng.randint(1, 100) for _ in range(100000)], [rng.randint(0, 100) for _ in range(100000)]))
    out.append(fmt([1] * 50000, [(i * 7919) % 3 for i in range(20000)]))
    return out
