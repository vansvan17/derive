import random
def fmt(a, qs): return '%d %d\n%s\n%s\n' % (len(a), len(qs), ' '.join(map(str, a)), '\n'.join('%d %d' % q for q in qs))
def rq(rng, n, k):
    out = []
    for _ in range(k):
        l = rng.randint(1, n); r = rng.randint(l, n); out.append((l, r))
    return out
def small(rng):
    n = rng.randint(1, 8); a = [rng.randint(-9, 9) for _ in range(n)]
    return fmt(a, rq(rng, n, rng.randint(1, 6)))
def brute(text):
    t = text.split(); n, q = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); res = []
    for k in range(q):
        l, r = int(t[2 + n + 2 * k]), int(t[3 + n + 2 * k]); res.append(str(sum(a[l - 1:r])))
    return '\n'.join(res)
def tests():
    rng = random.Random(2); n = 200000; out = []
    out.append(fmt([4, -2, 7, 1, 3], [(1, 5), (2, 3), (4, 4)]))   # the sample
    out.append(fmt([-5], [(1, 1)]))                               # smallest n
    out.append(fmt([3, 8, 1], [(1, 1), (1, 2), (1, 3)]))          # l = 1 needs p[0]
    out.append(fmt([6, 2, 9, 4], [(2, 2), (3, 3), (4, 4), (2, 4)]))   # l = r: p[r] - p[l] would give 0
    for _ in range(4): out.append(small(rng))
    out.append(fmt([10**9] * 5000, [(1, 5000), (1, 5000), (2, 5000)]))   # int overflow
    out.append(fmt([rng.randint(-10**9, 10**9) for _ in range(n)], rq(rng, n, 50000)))
    out.append(fmt([-10**9] * 20000, rq(rng, 20000, 1000) + [(1, 20000)]))
    return out
