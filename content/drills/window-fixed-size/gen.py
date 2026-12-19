import random
def fmt(a, k): return '%d %d\n%s\n' % (len(a), k, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 8); a = [rng.randint(-9, 9) for _ in range(n)]
    return fmt(a, rng.randint(1, n))
def brute(text):
    t = text.split(); n, k = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n]))
    return str(max(sum(a[i:i + k]) for i in range(n - k + 1)))
def tests():
    rng = random.Random(11); n = 200000; out = []
    out.append(fmt([2, -1, 4, -2, 3, 5, -4, 1], 3))                  # the sample
    out.append(fmt([7], 1))                                          # smallest
    out.append(fmt([-5, -2, -9, -4], 2))                             # all negative: best must not start at 0
    out.append(fmt([-3, -1, -7], 3))                                 # k = n, negative
    out.append(fmt([4, 4, 4, 4, 4], 5))
    out.append(fmt([1, 5, 2, 8, 3, 9, 1, 6], 1))
    out.append(fmt([9, 1, 1, 1, 1, 1], 2))                           # best window is the first one
    out.append(fmt([1, 1, 1, 1, 1, 9], 2))                           # best window is the last one
    for _ in range(3): out.append(small(rng))
    out.append(fmt([10**9] * 60000, 3))                              # sums over int
    out.append(fmt([rng.randint(-10**9, 10**9) for _ in range(60000)], 30000))
    out.append(fmt([rng.randint(-5, 5) for _ in range(n)], n // 2))  # n * k work is far too slow
    return out
