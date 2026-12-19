import random
def fmt(a, ops): return '%d %d\n%s\n%s' % (len(a), len(ops), ' '.join(map(str, a)), ''.join(' '.join(map(str, o)) + '\n' for o in ops))
def small(rng, lo=-9, hi=30):
    n = rng.randint(1, 9); a = [rng.randint(lo, hi) for _ in range(n)]; ops = []
    for _ in range(rng.randint(1, 12)):
        if rng.random() < .4: ops.append((1, rng.randint(1, n), rng.randint(lo, hi)))
        else:
            l = rng.randint(1, n); ops.append((2, l, rng.randint(l, n)))
    ops.append((2, 1, n)); return fmt(a, ops)
def brute(text):
    t = text.split(); n, q = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); k = 2 + n; out = []
    for _ in range(q):
        if t[k] == '1': a[int(t[k + 1]) - 1] = int(t[k + 2]); k += 3
        else: out.append(str(min(a[int(t[k + 1]) - 1:int(t[k + 2])]))); k += 3
    return '\n'.join(out)
def big(rng, n, q, lo, hi, wide=False):
    a = [rng.randint(lo, hi) for _ in range(n)]; ops = []
    for _ in range(q):
        if rng.random() < .4: ops.append((1, rng.randint(1, n), rng.randint(lo, hi)))
        elif wide: ops.append((2, rng.randint(1, 50), rng.randint(n - 50, n)))
        else:
            l = rng.randint(1, n); ops.append((2, l, rng.randint(l, n)))
    ops.append((2, 1, n)); return fmt(a, ops)
def tests():
    rng = random.Random(103); out = []
    out.append(fmt([4, 7, 2, 9, 5], [(2, 1, 5), (2, 3, 4), (1, 3, 8), (2, 3, 4), (2, 1, 3)]))   # the sample
    out.append(fmt([6], [(2, 1, 1), (1, 1, 2), (2, 1, 1)]))                  # n = 1
    out.append(fmt([5, 3, 8, 1, 9, 2, 7], [(2, i, i) for i in range(1, 8)] + [(2, 1, 7), (2, 5, 7)]))   # n = 7, single cells, last cell
    out.append(fmt([10**9] * 5, [(2, 1, 5), (2, 2, 3)]))                     # all at the top of the range
    out.append(fmt([3, 5, 4], [(2, 1, 3), (1, 1, 100), (2, 1, 3), (1, 1, 1), (2, 1, 3), (1, 1, 50), (2, 1, 3)]))   # a value that goes UP again
    out.append(fmt([-5, 4, -9, 3, 8, -1], [(2, 1, 6), (2, 4, 6), (1, 3, 10**9), (2, 1, 6), (2, 1, 3)]))
    out.append(fmt(list(range(1, 17)), [(2, 2, 16), (2, 9, 16), (2, 1, 8), (2, 3, 12), (1, 16, -3), (2, 9, 16)]))   # n = power of two
    for _ in range(3): out.append(small(rng))
    out.append(small(rng, 1, 40))                                            # positive only
    out.append(big(rng, 500, 600, 1, 10**9))                                 # positive only, bigger
    out.append(big(rng, 200000, 150000, -99, 99, True))                      # naive scans are too slow
    return out
