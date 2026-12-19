import random
def fmt(a, K): return '%d %d\n%s\n' % (len(a), K, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 9); return fmt([rng.randint(-3, 3) for _ in range(n)], rng.randint(-4, 4))
def brute(text):
    t = text.split(); n, K = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); c = 0
    for i in range(n):
        for j in range(i, n):
            if sum(a[i:j + 1]) == K: c += 1
    return str(c)
def tests():
    rng = random.Random(7); n = 200000; out = []
    out.append(fmt([1, 2, 1, -1, 3, 0], 3))                          # the sample
    out.append(fmt([5], 5))                                          # smallest n, the stretch is the prefix 0 case
    out.append(fmt([5], 4))
    out.append(fmt([3, 4, 5], 12))                                   # the whole array: needs prefix 0
    out.append(fmt([1, -1, 1, -1], 0))                               # K = 0, negatives
    out.append(fmt([0, 0, 0], 0))                                    # K = 0 with zeros: empty stretch must not count
    out.append(fmt([2, -2, 2, -2, 2], 2))
    out.append(fmt([-3, -2, 7, -2, -3], -5))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([0] * n, 0))                                      # answer n(n+1)/2 = 2 * 10^10, int overflow
    out.append(fmt([rng.choice([-1, 1]) for _ in range(n)], 0))
    out.append(fmt([rng.randint(-3, 3) for _ in range(n)], 2))
    out.append(fmt([rng.randint(-10**9, 10**9) for _ in range(30000)], 10**15))
    return out
