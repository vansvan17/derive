import random
def fmt(c, qs):
    return '%d %d\n%s\n%s' % (len(c), len(qs), ' '.join(map(str, c)), ''.join(' '.join(map(str, x)) + '\n' for x in qs))
def small(rng):
    n = rng.randint(1, 7); c = [rng.randint(1, 6) for _ in range(n)]; qs = []
    for _ in range(rng.randint(1, 7)):
        if rng.random() < 0.5:
            L = rng.randint(0, 7); qs.append((1, L, rng.randint(L, 8)))
        else: qs.append((2, rng.randint(0, sum(c) + 3)))
    return fmt(c, qs)
def brute(text):
    lines = text.strip().split('\n'); n, q = map(int, lines[0].split()); c = list(map(int, lines[1].split())); res = []
    for ln in lines[2:2 + q]:
        x = list(map(int, ln.split()))
        if x[0] == 1: res.append(str(sum(v for v in c if x[1] <= v <= x[2])))
        else:
            left = x[1]; k = 0
            for v in sorted(c):                                 # buy the cheapest while the money lasts
                if v <= left: left -= v; k += 1
                else: break
            res.append(str(k))
    return '\n'.join(res)
def tests():
    rng = random.Random(11); out = []
    B = 10**9
    out.append(fmt([4, 1, 3, 1, 5], [(1, 1, 3), (1, 6, 9), (2, 5), (2, 9)]))     # the sample
    out.append(fmt([7], [(1, 7, 7), (1, 8, 9), (1, 0, 6), (2, 6), (2, 7), (2, 0)]))   # n = 1, budget 0
    out.append(fmt([2, 2, 2, 2], [(1, 2, 2), (1, 0, 2), (1, 2, 5), (2, 4), (2, 5), (2, 8), (2, 100)]))   # equal prices
    out.append(fmt([5, 1, 4, 2, 3], [(2, 1), (2, 3), (2, 6), (2, 10), (2, 14), (2, 15)]))      # B equal to a prefix sum
    out.append(fmt([9, 3, 6], [(1, 3, 9), (1, 4, 8), (1, 7, 100), (1, 0, 2), (1, 0, 1000)]))   # input unsorted
    out.append(fmt([B, B, B], [(1, 0, B), (2, 3 * B), (2, 3 * B - 1), (2, 2 * B), (2, 10**14)]))  # sums above 2^31
    out.append(fmt([B, B, B], [(1, B, B), (1, 0, B - 1), (2, 0)]))
    for _ in range(4): out.append(small(rng))
    n = 40000
    c = [rng.randint(1, B) for _ in range(n)]; qs = []
    for _ in range(n):
        if rng.random() < 0.5:
            L = rng.choice(c) if rng.random() < 0.5 else rng.randint(0, B); R = rng.randint(L, B); qs.append((1, L, R))
        else: qs.append((2, rng.randint(0, sum(c))))
    out.append(fmt(c, qs))
    c = [rng.randint(1, 30) for _ in range(n)]; qs = []
    for _ in range(n):
        if rng.random() < 0.5:
            L = rng.randint(0, 30); qs.append((1, L, rng.randint(L, 32)))
        else: qs.append((2, rng.randint(0, sum(c) + 5)))
    out.append(fmt(c, qs))
    out.append(fmt([B] * n, [(2, 10**14), (1, 0, B)] * (n // 2)))
    return out
