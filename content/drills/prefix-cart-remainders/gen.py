import random
def fmt(a, m): return '%d %d\n%s\n' % (len(a), m, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 9); m = rng.randint(1, 6); return fmt([rng.randint(-9, 9) for _ in range(n)], m)
def brute(text):
    t = text.split(); n, m = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); c = 0; best = 0
    for i in range(n):
        s = 0
        for j in range(i, n):
            s += a[j]
            if s % m == 0: c += 1; best = max(best, j - i + 1)
    return '%d %d' % (c, best)
def tests():
    rng = random.Random(9); n = 200000; out = []
    out.append(fmt([3, -1, 4, -6, 2, 5], 5))                      # the sample
    out.append(fmt([7], 7))                                       # smallest n, the stretch is the prefix 0 case
    out.append(fmt([7], 3))                                       # nothing: 0 0
    out.append(fmt([-4, -4, -4], 4))                              # negative numbers, remainders must be normalised
    out.append(fmt([-1, 3, 2, -3, -2], 3))                        # totals -1, 2, 4, 1, -1: -1 and 2 are the same remainder 2
    out.append(fmt([2, 1, 3, 3, 1, 2], 3))                        # the same remainder returns: first[] must keep the earliest
    out.append(fmt([4, 4, 4, 4, 4], 4))                           # every prefix has remainder 0
    out.append(fmt([1, 2, 3], 1))                                 # m = 1: everything is divisible
    out.append(fmt([5, 0, 0, 5], 10))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([rng.randint(-10**9, 10**9) for _ in range(3000)], 10**6))
    out.append(fmt([rng.randint(-10**9, 10**9) for _ in range(30000)], 7))
    out.append(fmt([0] * n, 1))                                   # answer n(n+1)/2 = 2 * 10^10, int overflow
    out.append(fmt([rng.randint(-5, 5) for _ in range(n)], 10**6))
    return out
