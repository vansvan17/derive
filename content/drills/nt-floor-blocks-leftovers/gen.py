import random
def fmt(ns): return '%d\n%s\n' % (len(ns), '\n'.join(map(str, ns)))
def small(rng):
    return fmt([rng.randint(1, 80) for _ in range(rng.randint(1, 4))])
def brute(text):
    t = list(map(int, text.split())); out = []
    for n in t[1:1 + t[0]]:
        if n <= 3 * 10**6: v = sum(n % i for i in range(1, n + 1))   # every box size, one by one
        else:                                                         # huge n: the block walk with exact Python integers
            v = n * n; l = 1
            while l <= n:
                q = n // l; r = n // q; v -= q * (l + r) * (r - l + 1) // 2; l = r + 1
        out.append(str(v % (10**9 + 7)))
    return '\n'.join(out)
def tests():
    rng = random.Random(8); out = []
    out.append(fmt([1, 5, 10]))                                  # the sample
    out.append(fmt([1]))                                         # smallest n: answer 0
    out.append(fmt([2, 3, 4, 6, 7, 8]))
    out.append(fmt([1000, 4999, 5000, 10**5]))                   # still fits the slow solution, not the overflow-prone one at 1e12
    out.append(fmt([10**6 + 3, 10**9, 10**9 + 7, 10**9 + 8]))    # around the modulus
    for _ in range(3): out.append(small(rng))
    out.append(fmt([10**12]))                                    # the loop r = l is 10^12 steps; (l+r)*(r-l+1) overflows
    out.append(fmt([10**12 - 1, 999999999989, 123456789012]))
    out.append(fmt([rng.randint(10**11, 10**12) for _ in range(5)]))
    return out
