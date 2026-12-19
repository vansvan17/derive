import random
def fmt(k, a): return '%d %d\n%s\n' % (len(a), k, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 10); return fmt(rng.randint(1, n), [rng.randint(-5, 5) for _ in range(n)])
def brute(text):
    t = text.split(); n, k = int(t[0]), int(t[1]); a = list(map(int, t[2:2 + n]))
    return ' '.join(str(max(a[i - k + 1:i + 1])) for i in range(k - 1, n))
def tests():
    rng = random.Random(6); n = 100000; out = []
    out.append(fmt(3, [1, 3, -1, -3, 5, 3, 6, 7]))        # the sample
    out.append(fmt(1, [4]))
    out.append(fmt(1, [3, 1, 2]))                         # k = 1: every number alone
    out.append(fmt(5, [2, 9, 4, 7, 1]))                   # k = n: one window
    out.append(fmt(3, [9, 8, 7, 6, 5, 4]))                # decreasing: the max leaves every step (stale front)
    out.append(fmt(2, [5, 1, 1, 1, 1]))                   # the max leaves exactly when i - k = its position
    out.append(fmt(3, [4, 4, 4, 4, 4]))                   # equal numbers
    out.append(fmt(4, [1, 2, 3, 4, 5, 6]))                # increasing
    out.append(fmt(3, [-5, -2, -7, -1, -9, -9]))          # negatives
    for _ in range(3): out.append(small(rng))
    out.append(fmt(1000, [rng.randint(-10**9, 10**9) for _ in range(n)]))
    out.append(fmt(30000, list(range(60000, 0, -1))))
    out.append(fmt(7, [rng.choice([10**9, -10**9, 0]) for _ in range(30000)]))
    return out
