import random
def fmt(n, k): return '%d %d\n' % (n, k)
def brute(text):
    import itertools
    n, k = map(int, text.split())
    return '\n'.join(' '.join(map(str, c)) for c in itertools.combinations(range(1, n + 1), k))
def tests():
    rng = random.Random(22); out = []
    out.append(fmt(4, 2))                                           # the sample
    out.append(fmt(1, 1))
    out.append(fmt(5, 5))                                           # k = n: one line
    out.append(fmt(5, 1))                                           # k = 1: n lines
    out.append(fmt(6, 5))
    out.append(fmt(6, 3))
    out.append(fmt(7, 4))
    out.append(fmt(2, 1))
    out.append(fmt(2, 2))
    out.append(fmt(8, 7))
    for _ in range(3):
        n = rng.randint(3, 10); out.append(fmt(n, rng.randint(1, n)))
    out.append(fmt(16, 8))                                          # 12870 lines
    out.append(fmt(16, 1))
    out.append(fmt(16, 16))
    return out
