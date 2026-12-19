import random
def fmt(a, b, k): return '%d %d %d\n%s\n%s\n' % (len(a), len(b), k, ' '.join(map(str, a)), ' '.join(map(str, b)))
def small(rng):
    n, m = rng.randint(1, 5), rng.randint(1, 5)
    a = [rng.randint(-6, 6) for _ in range(n)]; b = [rng.randint(-6, 6) for _ in range(m)]
    return fmt(a, b, rng.randint(1, n * m))
def brute(text):
    t = list(map(int, text.split())); n, m, k = t[0], t[1], t[2]; a = t[3:3 + n]; b = t[3 + n:3 + n + m]
    return str(sorted(x + y for x in a for y in b)[k - 1])      # list every pair
def tests():
    rng = random.Random(9); out = []
    B = 10**9
    out.append(fmt([5, 1, 3], [2, -2], 4))                        # the sample
    out.append(fmt([7], [-7], 1))                                 # one pair, sum 0
    out.append(fmt([-3, -2], [-1], 1))                            # all negative: lo = -4, hi = -3 style stalls
    out.append(fmt([-3, -2], [-1], 2))
    out.append(fmt([-5, -5, -5], [-1, -1], 6))                    # all equal, k = n * m
    out.append(fmt([4, 4, 4], [4, 4], 3))                         # ties: k-th inside a block of equal sums
    out.append(fmt([2, 9, 4], [3, 1, 6], 5))
    out.append(fmt([-B, B], [-B, B], 2))                          # sums reach +-2 * 10^9
    out.append(fmt([B, B, B], [B, B], 6))                         # 2 * 10^9 does not fit in an int
    out.append(fmt([-B, -B, -B], [-B, -B], 5))
    for _ in range(3): out.append(small(rng))
    n = 50000
    a = [rng.randint(-B, B) for _ in range(n)]; b = [rng.randint(-B, B) for _ in range(n)]
    out.append(fmt(a, b, n * n))                                  # k = 2.5 * 10^9: long long
    out.append(fmt(a, b, n * n // 2 + 7))
    out.append(fmt([rng.randint(-5, 5) for _ in range(n)], [rng.randint(-5, 5) for _ in range(n)], 1234567890))  # huge blocks of equal sums
    return out
