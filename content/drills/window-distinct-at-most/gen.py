import random
def fmt(a, k): return '%d %d\n%s\n' % (len(a), k, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 10); m = rng.randint(1, 5); a = [rng.randint(1, m) for _ in range(n)]
    return fmt(a, rng.randint(1, n))
def brute(text):
    t = text.split(); n, k = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n])); best = 0
    for i in range(n):
        for j in range(i, n):
            if len(set(a[i:j + 1])) <= k: best = max(best, j - i + 1)
    return str(best)
def tests():
    rng = random.Random(12); n = 200000; out = []
    out.append(fmt([1, 2, 1, 3, 3, 3, 2], 2))                        # the sample
    out.append(fmt([5], 1))
    out.append(fmt([4, 4, 4, 4], 1))                                 # everything equal
    out.append(fmt([1, 2, 3, 4, 5], 1))                              # answer 1
    out.append(fmt([1, 2, 3, 4, 5], 5))                              # k = n, whole array
    out.append(fmt([1, 1, 1, 2, 3, 3], 2))                           # removing a 1 must not lower diff
    out.append(fmt([1, 1, 1, 1, 2, 3, 4], 2))                        # needs several removals for one new value
    out.append(fmt([100000, 1, 100000, 1, 2, 100000], 2))            # biggest value in the table
    for _ in range(3): out.append(small(rng))
    out.append(fmt([rng.randint(1, 100000) for _ in range(n)], 50000))
    out.append(fmt([rng.randint(1, 3) for _ in range(n)], 2))
    out.append(fmt([(i % 1000) + 1 for i in range(n)], 700))
    return out
