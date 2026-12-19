import random
def fmt(a, qs): return '%d %d\n%s\n%s\n' % (len(a), len(qs), ' '.join(map(str, a)), ' '.join(map(str, qs)))
def small(rng):
    n = rng.randint(1, 8); a = sorted(rng.randint(-5, 5) for _ in range(n))
    return fmt(a, [rng.randint(-7, 7) for _ in range(rng.randint(1, 6))])
def brute(text):
    t = list(map(int, text.split())); n, q = t[0], t[1]; a = t[2:2 + n]; res = []
    for x in t[2 + n:2 + n + q]:
        p = n + 1
        for i in range(n):
            if a[i] >= x: p = i + 1; break
        res.append(str(p))
    return '\n'.join(res)
def tests():
    rng = random.Random(2); out = []
    out.append(fmt([1, 3, 3, 5, 8], [3, 4, 9, 0]))                 # the sample
    out.append(fmt([7], [7]))                                      # n = 1, hit
    out.append(fmt([7], [8, 6]))                                   # n = 1: none / first
    out.append(fmt([2, 2, 2, 2], [2, 1, 3]))                       # all equal
    out.append(fmt([1, 2, 3, 4, 5, 6], [7, 100, 6, 1]))            # x above everything: n + 1
    out.append(fmt([-10**9, -5, 0, 10**9], [-10**9, 10**9, -4, 10**9 - 1]))
    for _ in range(4): out.append(small(rng))
    n = 50000
    a = sorted(rng.randint(-10**9, 10**9) for _ in range(n))
    out.append(fmt(a, [rng.choice(a) if rng.random() < 0.5 else rng.randint(-10**9, 10**9) for _ in range(n)]))
    a = sorted(rng.randint(0, 50) for _ in range(n))               # long runs of equal numbers
    out.append(fmt(a, [rng.randint(-2, 52) for _ in range(n)]))
    out.append(fmt([5] * n, [6] * n))                              # every answer is n + 1: a linear scan is n * q
    return out
