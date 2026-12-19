import random
def fmt(a): return '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 9); return fmt([rng.randint(1, 5) for _ in range(n)])
def brute(text):
    t = text.split(); n = int(t[0]); a = list(map(int, t[1:1 + n])); r = []
    for i in range(n):
        j = next((j for j in range(i + 1, n) if a[j] > a[i]), -1); r.append(j + 1)
    return ' '.join(map(str, r))
def tests():
    rng = random.Random(3); n = 100000; out = []
    out.append(fmt([3, 1, 4, 4, 2, 5]))                 # the sample
    out.append(fmt([7]))                                # n = 1
    out.append(fmt([5, 5, 5, 5]))                       # all equal: all 0 (non-strict would chain them)
    out.append(fmt([1, 2, 3, 4, 5]))                    # each answer is the next one
    out.append(fmt([5, 4, 3, 2, 1]))                    # nothing is ever popped
    out.append(fmt([9, 8, 7, 6, 10]))                   # one big number pops many at once (needs while)
    out.append(fmt([2, 2, 3, 3, 3, 1, 1]))
    for _ in range(4): out.append(small(rng))
    out.append(fmt(list(range(1, n + 1))))
    out.append(fmt([10**9] * 3000))
    out.append(fmt(list(range(n, 0, -1))))
    out.append(fmt([rng.randint(1, 10**9) for _ in range(n)]))
    return out
