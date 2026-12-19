import random
def fmt(a, m): return '%d %d\n%s\n' % (len(a), m, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 9); r = rng.choice([2, 4, 9])
    return fmt([rng.randint(-r, r) for _ in range(n)], rng.randint(0, 1))
def brute(text):
    t = text.split(); n, m = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n]))
    d = [1] * n
    for i in range(n):
        for j in range(i):
            if (a[j] < a[i]) if m == 0 else (a[j] <= a[i]): d[i] = max(d[i], d[j] + 1)
    return str(max(d))
def tests():
    rng = random.Random(3); out = []
    out.append(fmt([2, 2, 3, 3, 4, 1], 0))                       # the sample
    out.append(fmt([7], 0))                                      # n = 1
    out.append(fmt([5, 5, 5, 5], 0))                             # all equal, strict: 1
    out.append(fmt([5, 5, 5, 5], 1))                             # all equal, non-decreasing: 4
    out.append(fmt([4, 3, 2, 1], 1))                             # decreasing: 1
    out.append(fmt([1, 2, 3, 4, 5], 0))
    out.append(fmt([1, 3, 3, 2, 2, 5], 1))                       # needs upper_bound to see 1 3 3 5 or 1 2 2 5
    out.append(fmt([-10**9, 10**9, -10**9, 10**9], 1))
    for _ in range(4): out.append(small(rng))
    out.append(fmt([rng.randint(-10**9, 10**9) for _ in range(100000)], 0))
    out.append(fmt([rng.randint(1, 50) for _ in range(100000)], 1))          # many equal values
    out.append(fmt(list(range(100000)), 0))                      # answer n; a quadratic scan is too slow
    return out
