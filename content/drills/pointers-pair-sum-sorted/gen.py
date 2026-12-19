import random
def fmt(a, S): return '%d %d\n%s\n' % (len(a), S, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(2, 8); a = sorted(rng.randint(0, 9) for _ in range(n))
    return fmt(a, rng.randint(0, 20))
def brute(text):
    t = text.split(); n, S = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); c = 0
    for i in range(n):
        for j in range(i + 1, n):
            if a[i] + a[j] <= S: c += 1
    return str(c)
def tests():
    rng = random.Random(20); n = 200000; out = []
    out.append(fmt([1, 2, 3, 4, 5, 6], 7))                           # the sample
    out.append(fmt([3, 4], 7))                                       # smallest, equal to S
    out.append(fmt([3, 4], 6))                                       # smallest, no pair: 0
    out.append(fmt([5, 5, 5, 5], 10))                                # all equal, all 6 pairs
    out.append(fmt([5, 5, 5, 5], 9))
    out.append(fmt([0, 0, 0], 0))                                    # zeros
    out.append(fmt([1, 1, 2, 2, 3, 3], 4))                           # duplicates
    out.append(fmt([2 * 10**9] * 5, 4 * 10**9))                      # pair sums pass int, all 10 pairs
    out.append(fmt([2 * 10**9] * 5, 4 * 10**9 - 1))                  # same, none fits
    for _ in range(3): out.append(small(rng))
    out.append(fmt(sorted(rng.randint(0, 2 * 10**9) for _ in range(50000)), 2 * 10**9))
    out.append(fmt([1] * n, 4 * 10**9))                              # 19999900000 pairs: long long
    out.append(fmt(sorted(rng.randint(0, 10**6) for _ in range(n)), 10**6))   # n^2 work is far too slow
    return out
