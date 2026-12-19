import random
def case(a, w): return '%d %d\n%s\n' % (len(a), w, ' '.join(map(str, a)))
def fmt(cases): return '%d\n%s' % (len(cases), ''.join(case(a, w) for a, w in cases))
def small(rng):
    cs = []
    for _ in range(rng.randint(1, 4)):
        n = rng.randint(1, 8); cs.append(([rng.randint(-6, 6) for _ in range(n)], rng.randint(1, n)))
    return fmt(cs)
def brute(text):
    t = text.split(); p = 1; res = []
    for _ in range(int(t[0])):
        n, w = int(t[p]), int(t[p + 1]); a = list(map(int, t[p + 2:p + 2 + n])); p += 2 + n
        res.append(str(sum(max(a[i:i + w]) - min(a[i:i + w]) for i in range(n - w + 1))))
    return '\n'.join(res)
def tests():
    rng = random.Random(15); n = 200000; out = []
    out.append(fmt([([1, 3, -1, -3, 5], 3), ([2, 2, 2, 2], 2)]))     # the sample
    out.append(fmt([([4], 1)]))                                      # smallest
    out.append(fmt([([5, 4, 3, 2, 1], 5), ([1, 1, 1, 1, 1], 2)]))   # state left by the first case must not leak
    out.append(fmt([([9, 8, 7, 6, 5, 4], 6), ([1, 2, 3], 1), ([-5, 7, -5], 2)]))
    out.append(fmt([([1, 2, 3, 4, 5, 6], 2), ([6, 5, 4, 3, 2, 1], 3), ([3, 1, 3, 1, 3, 1], 4)]))
    out.append(fmt([([5, 5, 5, 5, 5, 5], 3)]))                       # equal readings
    out.append(fmt([([10, 1, 1, 1, 1, 1, 10], 3)]))                  # the max must leave the window
    out.append(fmt([([1, 9, 1, 9, 1, 9, 1, 9, 1], 4)]))
    out.append(fmt([([7, 3, 9, 1, 8], 1)]))                          # w = 1: spread 0
    for _ in range(4): out.append(small(rng))
    out.append(fmt([([10**9 if i % 2 else -10**9 for i in range(60000)], 5)]))     # sum over int
    out.append(fmt([([rng.randint(-10**9, 10**9) for _ in range(20000)], rng.randint(1, 20000)) for _ in range(5)]))
    out.append(fmt([([rng.randint(-100, 100) for _ in range(20)], rng.randint(1, 20)) for _ in range(10000)]))   # many cases
    out.append(fmt([([rng.randint(-9, 9) for _ in range(n)], n // 2)]))             # n * w is far too slow
    return out
