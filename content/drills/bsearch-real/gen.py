import random
from fractions import Fraction
def fmt(a, k): return '%d %d\n%s\n' % (len(a), k, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 5); a = [rng.randint(1, 9) for _ in range(n)]
    return fmt(a, rng.randint(1, 12))
def brute(text):
    t = list(map(int, text.split())); n, k = t[0], t[1]; a = t[2:2 + n]; best = Fraction(0)
    for v in a:                                # the border is always some a[i] / j, found exactly
        for j in range(1, k + 1):
            x = Fraction(v, j)
            if x > best and sum((w * x.denominator) // x.numerator for w in a) >= k: best = x
    return str(int(best * 1000 + Fraction(1, 2)))   # nearest integer, ties never occur in the tests
def tests():
    rng = random.Random(6); out = []
    out.append(fmt([9, 5, 12], 7))                         # the sample: exact border 3
    out.append(fmt([1], 1))                                # n = 1: x = 1 (lo ends just below 1)
    out.append(fmt([9], 2))                                # x = 4.5 exactly
    out.append(fmt([7, 7, 7], 3))
    out.append(fmt([1, 1, 1], 7))                          # tiny pieces
    out.append(fmt([10**6], 1))                            # x = 10^6
    out.append(fmt([10**6, 1], 3))
    out.append(fmt([2, 5, 11], 12))
    out.append(fmt([1], 5))                                # x = 0.2 exactly
    out.append(fmt([3, 6], 15))                            # x = 0.6
    for _ in range(3): out.append(small(rng))
    n = 50000
    out.append(fmt([rng.randint(1, 10**6) for _ in range(n)], 4 * 10**10))   # pieces above 2^31 in the count
    out.append(fmt([rng.randint(1, 10**6) for _ in range(n)], 1234567))
    out.append(fmt([10**6] * n, 7))
    return out
