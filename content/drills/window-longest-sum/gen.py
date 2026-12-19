import random
def fmt(a, S): return '%d %d\n%s\n' % (len(a), S, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 8); a = [rng.randint(1, 9) for _ in range(n)]
    return fmt(a, rng.randint(1, 25))
def brute(text):
    t = text.split(); n, S = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); best = 0
    for i in range(n):
        for j in range(i, n):
            if sum(a[i:j + 1]) <= S: best = max(best, j - i + 1)
    return str(best)
def tests():
    rng = random.Random(1); n = 200000; out = []
    out.append(fmt([2, 1, 5, 1, 3, 2], 7))                       # the sample
    out.append(fmt([5], 4))                                      # nothing fits: 0
    out.append(fmt([5], 5))
    out.append(fmt([9, 9, 9, 1, 1, 1, 1, 9], 4))
    out.append(fmt([3, 3, 3, 3], 100))                           # everything fits
    for _ in range(3): out.append(small(rng))
    out.append(fmt([10**9] * n, 10**15))                         # int overflow of the sum
    out.append(fmt([10**9] * 2000, 10**9 - 1))                   # every number too big: l passes r each time
    out.append(fmt([rng.randint(1, 10**9) for _ in range(20000)], 10**13))
    out.append(fmt([1] * n, 10**15))                             # whole array
    out.append(fmt([1] * (n - 1) + [10**9], n // 2))             # a slow reset of l would be n^2 / 4
    out.append(fmt([rng.choice([1, 1, 1, 10**9]) for _ in range(50000)], 50000))
    return out
