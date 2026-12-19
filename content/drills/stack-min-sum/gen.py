import random
def fmt(cases):
    s = '%d\n' % len(cases)
    for a in cases: s += '%d\n%s\n' % (len(a), ' '.join(map(str, a)))
    return s
def small(rng):
    return fmt([[rng.randint(1, 4) for _ in range(rng.randint(1, 8))] for _ in range(rng.randint(1, 3))])
def brute(text):
    t = text.split(); p = 1; out = []
    for _ in range(int(t[0])):
        n = int(t[p]); a = list(map(int, t[p + 1:p + 1 + n])); p += 1 + n; tot = 0
        for i in range(n):
            m = a[i]
            for j in range(i, n):
                m = min(m, a[j]); tot += m
        out.append(str(tot % 1000000007))
    return '\n'.join(out)
def tests():
    rng = random.Random(8); out = []
    out.append(fmt([[3, 1, 2], [2, 2], [5]]))                     # the sample
    out.append(fmt([[1]]))
    out.append(fmt([[4, 4, 4, 4]]))                               # all equal: equal days must be counted once
    out.append(fmt([[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]]))           # leftovers at the end / first element has L = 0
    out.append(fmt([[2, 1, 2, 1, 2], [3, 3, 1, 3, 3], [1, 1, 2, 2]]))
    out.append(fmt([[7, 2, 7], [9], [1, 9, 1]]))                  # several cases: the state must be reset
    out.append(fmt([[rng.randint(1, 3) for _ in range(30)] for _ in range(3)]))
    out.append(fmt([[rng.randint(1, 10**9) for _ in range(300)] for _ in range(3)]))   # answer passes the modulus
    for _ in range(3): out.append(small(rng))
    out.append(fmt([[rng.randint(1, 10**9) for _ in range(1)] for _ in range(1000)]))
    n = 200000; a = [10**9] * n; a[n // 2] = 999999999
    out.append(fmt([a]))                                          # one day owns 10^10 runs: count * a[i] overflows
    out.append(fmt([[10**9] * 100]))
    return out
