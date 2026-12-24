import random
from itertools import groupby
def fmt(a, r):
    return '%d %d\n%s\n' % (len(a), r, ' '.join(map(str, a)))
def brute(text):
    t = list(map(int, text.split())); n, r = t[0], t[1]; a = t[2:2 + n]
    b = [k for k, _ in groupby(a)]
    s = r % len(b)
    b = b[s:] + b[:s]
    return '%d\n%s' % (len(b), ' '.join(map(str, b)))
def small(rng):
    n = rng.randint(1, 10); return fmt([rng.randint(1, 3) for _ in range(n)], rng.randint(0, 25))
def tests():
    rng = random.Random(13); out = []
    out.append(fmt([4, 4, 1, 2, 2, 2, 3, 3, 1], 2))                   # the sample
    out.append(fmt([7], 5))                                           # n = 1, r > length
    out.append(fmt([3, 3, 3, 3], 0))                                  # one run: length 1
    out.append(fmt([3, 3, 3, 3], 10**9))
    out.append(fmt([1, 2, 3, 4, 5], 0))                               # no change
    out.append(fmt([1, 2, 3, 4, 5], 5))                               # r = length
    out.append(fmt([1, 2, 3, 4, 5], 7))                               # r > length
    out.append(fmt([1, 1, 2, 1, 1, 2], 1))                            # equal values that are not neighbours stay
    out.append(fmt([5, 5, 6], 2))                                     # length 2 after removal, r = length
    for _ in range(5): out.append(small(rng))
    n = 200000
    out.append(fmt([rng.randint(1, 2) for _ in range(n)], 10**9))
    out.append(fmt([i // 2 + 1 for i in range(n)], 99999))
    out.append(fmt([rng.randint(1, 10**9) for _ in range(n)], 123456789))
    out.append(fmt([1] * n, 10**9))
    return out
