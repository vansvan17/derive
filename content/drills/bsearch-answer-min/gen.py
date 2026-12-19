import random
def fmt(a, T): return '%d %d\n%s\n' % (len(a), T, ' '.join(map(str, a)))
def small(rng):
    n = rng.randint(1, 7); a = [rng.randint(1, 12) for _ in range(n)]
    return fmt(a, rng.randint(1, sum(a) + 3))
def brute(text):
    t = list(map(int, text.split())); n, T = t[0], t[1]; a = sorted(t[2:2 + n])
    if sum(a) < T: return '-1'
    if a[-1] <= 2000:                                      # plain scan over every cap
        for x in range(1, a[-1] + 1):
            if sum(min(v, x) for v in a) >= T: return str(x)
    pre = 0; prev = 0                                      # caps between two neighbouring a-values: taken = pre + (n - i) * x
    for i, v in enumerate(a):
        if pre + (n - i) * v >= T:
            need = T - pre; m = n - i
            return str(max(prev + 1, -(-need // m)))
        pre += v; prev = v
def tests():
    rng = random.Random(4); out = []
    B = 2 * 10**9
    out.append(fmt([3, 8, 2, 5], 10))                      # the sample
    out.append(fmt([5], 5))                                # n = 1
    out.append(fmt([5], 6))                                # impossible: -1
    out.append(fmt([4, 4, 4], 1))                          # T = 1: cap 1
    out.append(fmt([4, 9, 7], 20))                         # T equals the sum: cap = max
    out.append(fmt([B], B))                                # lo + hi overflows an int
    out.append(fmt([B, B], 3 * 10**9))                     # sum of taken is above 2^31
    out.append(fmt([B, B, 1], 4 * 10**9 + 1))              # exactly everything
    out.append(fmt([B, 1, 1], B - 5))
    for _ in range(3): out.append(small(rng))
    n = 50000
    a = [rng.randint(1, B) for _ in range(n)]
    out.append(fmt(a, sum(a) // 3))
    out.append(fmt([B] * n, 10**14))                       # needs the sum in long long
    out.append(fmt([rng.choice([1, B]) for _ in range(n)], 10**14 - 12345))
    return out
