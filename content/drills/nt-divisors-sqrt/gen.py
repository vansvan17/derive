import random
def fmt(ns): return '%d\n%s\n' % (len(ns), '\n'.join(map(str, ns)))
def small(rng):
    return fmt([rng.randint(1, 300) for _ in range(rng.randint(1, 4))])
def brute(text):
    t = list(map(int, text.split())); out = []
    for n in t[1:1 + t[0]]:
        if n <= 5000: ds = [d for d in range(1, n + 1) if n % d == 0]    # every candidate
        else:                                                              # big n (only a few in the tests): factor, then combine
            f = {}; m = n; p = 2
            while p * p <= m:
                while m % p == 0: f[p] = f.get(p, 0) + 1; m //= p
                p += 1
            if m > 1: f[m] = f.get(m, 0) + 1
            ds = [1]
            for p, e in f.items(): ds = [d * p ** k for d in ds for k in range(e + 1)]
            ds.sort()
        out.append(str(len(ds))); out.append(' '.join(map(str, ds)))
    return '\n'.join(out)
def tests():
    rng = random.Random(6); out = []
    out.append(fmt([12, 1, 49]))                                            # the sample
    out.append(fmt([1]))
    out.append(fmt([2, 3, 4, 9, 16, 36]))                                   # small squares
    out.append(fmt([10**12]))                                               # a perfect square, 169 divisors
    out.append(fmt([999999999989, 999999000001, 10**12 - 1]))               # a prime, a square of a prime, something else
    out.append(fmt([963761198400, 735134400, 1000000007 * 999]))            # many divisors (6720 for the first)
    for _ in range(3): out.append(small(rng))
    out.append(fmt([rng.randint(1, 10**12) for _ in range(20)]))
    out.append(fmt([k * k for k in rng.sample(range(900000, 10**6 + 1), 10)] + [rng.randint(10**11, 10**12) for _ in range(10)]))
    return out
