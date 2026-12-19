import random
def fmt(n, ops): return '%d %d\n%s' % (n, len(ops), ''.join(' '.join(map(str, o)) + '\n' for o in ops))
def small(rng):
    n = rng.randint(1, 8); ops = []
    for _ in range(rng.randint(1, 12)):
        ops.append((1, rng.randint(1, n), rng.randint(-9, 9)) if rng.random() < .5 else (2, rng.randint(1, n)))
    ops.append((2, rng.randint(1, n))); return fmt(n, ops)
def brute(text):
    t = text.split(); n, q = int(t[0]), int(t[1]); a = [0] * (n + 1); k = 2; out = []
    for _ in range(q):
        if t[k] == '1': a[int(t[k + 1])] += int(t[k + 2]); k += 3
        else: out.append(str(sum(a[1:int(t[k + 1]) + 1]))); k += 2
    return '\n'.join(out)
def big(rng, n, q, w):
    ops = []
    for _ in range(q):
        if rng.random() < w: ops.append((1, rng.randint(1, n), rng.randint(-10**9, 10**9)))
        else: ops.append((2, rng.randint(n // 2, n)))
    ops.append((2, n)); return fmt(n, ops)
def tests():
    rng = random.Random(101); out = []
    out.append(fmt(5, [(1, 3, 10), (1, 5, -4), (2, 4), (1, 1, 7), (2, 5)]))   # the sample
    out.append(fmt(1, [(2, 1), (1, 1, 5), (2, 1)]))                           # n = 1
    out.append(fmt(8, [(1, 8, 3), (2, 7), (2, 8)]))                           # last box: needs i <= n in add
    out.append(fmt(7, [(1, 7, 1), (1, 6, 1), (1, 4, 1), (2, 7), (2, 6), (2, 5), (2, 4)]))   # n not a power of two
    out.append(fmt(16, [(1, i, i) for i in range(1, 17)] + [(2, i) for i in range(1, 17)]))
    out.append(fmt(4, [(1, 1, -5), (1, 1, 5), (2, 4), (2, 1)]))               # answer 0 and negative
    out.append(fmt(3, [(1, 1, 10**9), (1, 2, 10**9), (1, 3, 10**9), (2, 3)] * 3))   # over int
    for _ in range(3): out.append(small(rng))
    out.append(big(rng, 1000, 800, .5))
    out.append(big(rng, 200000, 100000, .55))                                 # naive prefix sums are too slow
    return out
